"""
OCR Pipeline for extracting student IDs and handwritten text from images.

Uses Qwen2.5-VL-32B via OpenRouter API for vision tasks.

Human-in-the-Loop Workflow:
1. Initial processing with low-confidence flagging
2. Review step for corrections (id_confidence != "high" or error != null)
3. Merge corrected data back into results
"""

import json
import logging
from pathlib import Path
from typing import Dict, Any, List, Optional
from concurrent.futures import ThreadPoolExecutor, as_completed

from .image_utils import resize_and_encode
from .api_client import call_qwen

SUPPORTED_EXTENSIONS = {".jpg", ".jpeg", ".png", ".webp", ".bmp", ".tiff"}

log = logging.getLogger(__name__)


def process_image(image_path: Path, api_key: str, max_width: int = 1024) -> Dict[str, Any]:
    """Process a single image to extract student ID and handwritten text.
    
    Args:
        image_path: Path to the image file.
        api_key: OpenRouter API key.
        max_width: Maximum image width for resizing.
        
    Returns:
        Dictionary with student_id, student_text, id_confidence, source_file, error.
    """
    log.info(f"Processing: {image_path.name}")
    try:
        image_b64 = resize_and_encode(image_path, max_width)
        result = call_qwen(image_b64, api_key)
        
        student_id = result.get("student_id")
        confidence = result.get("id_confidence", "low")
        student_text = result.get("student_text", "")
        
        # Flag for human review if confidence is low
        needs_review = not student_id or confidence in ("low", "medium")
        
        return {
            "student_id": student_id,
            "student_text": student_text,
            "id_confidence": confidence,
            "source_file": image_path.name,
            "error": None,
            "needs_review": needs_review
        }
    except Exception as e:
        log.error(f"Failed: {image_path.name} — {e}")
        return {
            "student_id": image_path.stem,
            "student_text": None,
            "id_confidence": None,
            "source_file": image_path.name,
            "error": str(e),
            "needs_review": True
        }


def process_images(
    input_path: Path,
    api_key: str,
    max_workers: int = 5,
    max_width: int = 1024
) -> List[Dict[str, Any]]:
    """Process all images in a folder using parallel workers.
    
    Args:
        input_path: Path to the folder containing images.
        api_key: OpenRouter API key.
        max_workers: Number of parallel workers.
        max_width: Maximum image width for resizing.
        
    Returns:
        List of result dictionaries sorted by student_id.
    """
    if not input_path.exists():
        log.error(f"Input folder not found: {input_path}")
        return []
    
    images = [
        f for f in input_path.iterdir()
        if f.is_file() and f.suffix.lower() in SUPPORTED_EXTENSIONS
    ]
    
    if not images:
        log.warning("No supported images found.")
        return []
    
    log.info(f"Found {len(images)} images — processing with {max_workers} workers...")
    
    results = []
    with ThreadPoolExecutor(max_workers=max_workers) as executor:
        futures = {
            executor.submit(process_image, img, api_key, max_width): img
            for img in images
        }
        for future in as_completed(futures):
            results.append(future.result())
    
    results.sort(key=lambda x: str(x["student_id"]))
    return results


def generate_review_report(results: List[Dict[str, Any]], output_path: Path) -> None:
    """Generate a review report for human verification.
    
    Args:
        results: List of processing results.
        output_path: Path to save the review report.
    """
    needs_review = [r for r in results if r.get("needs_review", False)]
    
    report = {
        "total": len(results),
        "needs_review_count": len(needs_review),
        "reviewed_count": len(results) - len(needs_review),
        "items_needing_review": needs_review
    }
    
    output_path.parent.mkdir(parents=True, exist_ok=True)
    with open(output_path, "w", encoding="utf-8") as f:
        json.dump(report, f, indent=2, ensure_ascii=False)
    
    log.info(f"Review report saved to {output_path}")
    log.info(f"  Items needing review: {len(needs_review)}")
    log.info(f"  Items verified: {len(results) - len(needs_review)}")


def load_review_corrections(corrections_path: Path) -> Dict[str, Dict[str, Any]]:
    """Load review corrections from a JSON file.
    
    The corrections file should have this structure:
    {
      "image01.jpg": {
        "student_id": "12345",
        "student_text": "corrected text",
        "id_confidence": "high"
      }
    }
    
    Args:
        corrections_path: Path to the corrections JSON file.
        
    Returns:
        Dictionary mapping filename to corrected values.
    """
    if not corrections_path.exists():
        log.warning(f"Corrections file not found: {corrections_path}")
        return {}
    
    with open(corrections_path, "r", encoding="utf-8") as f:
        corrections = json.load(f)
    
    log.info(f"Loaded {len(corrections)} corrections from {corrections_path}")
    return corrections


def apply_corrections(results: List[Dict[str, Any]], corrections: Dict[str, Dict[str, Any]]) -> List[Dict[str, Any]]:
    """Apply human corrections to processing results.
    
    Args:
        results: List of original processing results.
        corrections: Dictionary of corrections keyed by source_file.
        
    Returns:
        Updated results with corrections applied.
    """
    for result in results:
        source_file = result["source_file"]
        if source_file in corrections:
            corr = corrections[source_file]
            result["student_id"] = corr.get("student_id", result["student_id"])
            result["student_text"] = corr.get("student_text", result["student_text"])
            result["id_confidence"] = corr.get("id_confidence", "verified")
            result["needs_review"] = False
            result["corrected"] = True
            log.info(f"Applied correction to {source_file}")
    
    return results


def save_results(results: List[Dict[str, Any]], output_path: Path) -> None:
    """Save processing results to a JSON file.
    
    Args:
        results: List of result dictionaries.
        output_path: Path to the output JSON file.
    """
    output_path.parent.mkdir(parents=True, exist_ok=True)
    with open(output_path, "w", encoding="utf-8") as f:
        json.dump(results, f, indent=2, ensure_ascii=False)
    
    errors = [r for r in results if r.get("error")]
    low_conf = [r for r in results if r.get("id_confidence") == "low" and not r.get("error")]
    needs_review = [r for r in results if r.get("needs_review", False)]
    
    log.info(f"Done. {len(results)} results → {output_path}")
    log.info(f"  ✓ Successful:            {len(results) - len(errors)}")
    log.info(f"  ⚠ Needs review:          {len(needs_review)}")
    log.info(f"  ✗ Errors:                {len(errors)}")


def run_with_review(
    input_path: Path,
    api_key: str,
    output_path: Path,
    review_report_path: Optional[Path] = None,
    corrections_path: Optional[Path] = None,
    max_workers: int = 5,
    max_width: int = 1024
) -> List[Dict[str, Any]]:
    """Run the full human-in-the-loop OCR pipeline.
    
    Workflow:
    1. Process all images
    2. Generate review report for items needing verification
    3. Optionally apply corrections from human reviewer
    4. Save final results
    
    Args:
        input_path: Path to the folder containing images.
        api_key: OpenRouter API key.
        output_path: Path to save final results.
        review_report_path: Optional path to save review report.
        corrections_path: Optional path to load corrections from.
        max_workers: Number of parallel workers.
        max_width: Maximum image width for resizing.
        
    Returns:
        Final list of results after corrections (if any).
    """
    log.info("Starting OCR pipeline with human-in-the-loop...")
    
    # Step 1: Process images
    results = process_images(input_path, api_key, max_workers, max_width)
    
    if not results:
        log.error("No results to process.")
        return []
    
    # Step 2: Generate review report if requested
    if review_report_path:
        generate_review_report(results, review_report_path)
    
    # Step 3: Apply corrections if provided
    if corrections_path:
        corrections = load_review_corrections(corrections_path)
        results = apply_corrections(results, corrections)
    
    # Step 4: Save final results
    save_results(results, output_path)
    
    return results