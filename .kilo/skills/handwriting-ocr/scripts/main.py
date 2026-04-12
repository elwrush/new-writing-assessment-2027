"""CLI entry point for the Handwriting OCR Pipeline."""

import argparse
import logging
import sys
from pathlib import Path

from .ocr_pipeline import process_images, save_results, generate_review_report, run_with_review


def main():
    parser = argparse.ArgumentParser(
        description="Extract student IDs and handwritten text from images using Qwen2.5-VL-32B"
    )
    parser.add_argument(
        "--input", "-i",
        type=Path,
        default=Path("./images"),
        help="Path to the folder containing images (default: ./images)"
    )
    parser.add_argument(
        "--output", "-o",
        type=Path,
        default=Path("./output.json"),
        help="Path to the output JSON file (default: ./output.json)"
    )
    parser.add_argument(
        "--api-key", "-k",
        type=str,
        required=True,
        help="OpenRouter API key"
    )
    parser.add_argument(
        "--workers", "-w",
        type=int,
        default=5,
        help="Number of parallel workers (default: 5)"
    )
    parser.add_argument(
        "--max-width",
        type=int,
        default=1024,
        help="Maximum image width in pixels (default: 1024)"
    )
    parser.add_argument(
        "--verbose", "-v",
        action="store_true",
        help="Enable debug logging"
    )
    
    # Human-in-the-loop options
    parser.add_argument(
        "--review-report",
        type=Path,
        default=None,
        help="Path to save a report of items needing human review"
    )
    parser.add_argument(
        "--corrections",
        type=Path,
        default=None,
        help="Path to a JSON file with corrections to apply"
    )
    
    args = parser.parse_args()
    
    logging.basicConfig(
        level=logging.DEBUG if args.verbose else logging.INFO,
        format="%(asctime)s [%(levelname)s] %(message)s"
    )
    
    results = run_with_review(
        input_path=args.input,
        api_key=args.api_key,
        output_path=args.output,
        review_report_path=args.review_report,
        corrections_path=args.corrections,
        max_workers=args.workers,
        max_width=args.max_width
    )
    
    if not results:
        logging.error("No results to save.")
        sys.exit(1)


if __name__ == "__main__":
    main()