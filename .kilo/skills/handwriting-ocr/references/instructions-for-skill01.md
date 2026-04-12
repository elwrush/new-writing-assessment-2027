"""
Handwriting OCR Pipeline
Extracts student IDs and handwritten text from image folders
using Qwen2.5-VL-32B via OpenRouter API.
"""

import os
import re
import json
import base64
import logging
from pathlib import Path
from concurrent.futures import ThreadPoolExecutor, as_completed
from io import BytesIO

import requests
from PIL import Image

# ── Configuration ──────────────────────────────────────────────────────────────

OPENROUTER_API_KEY = "YOUR_OPENROUTER_API_KEY"  # ← Replace with your key
INPUT_FOLDER       = "./images"                  # ← Path to image folder
OUTPUT_FILE        = "./output.json"             # ← Output JSON path
MAX_WIDTH          = 1024                        # Max image width (px)
MAX_WORKERS        = 5                           # Parallel workers
SUPPORTED_EXTENSIONS = {".jpg", ".jpeg", ".png", ".webp", ".bmp", ".tiff"}

OPENROUTER_URL = "https://openrouter.ai/api/v1/chat/completions"
MODEL          = "qwen/qwen2.5-vl-32b-instruct"

PROMPT = """You are processing a handwritten student response sheet.

The page has a clearly labelled header block at the top containing a student ID
field (e.g. "ID: 12345").

Extract:
1. The student ID from the header block
2. All handwritten text on the page

Respond ONLY with this JSON object — no other text:
{
"student_id": "<extracted ID or null if illegible>",
"id_confidence": "<high|medium|low>",
"student_text": "<full transcription of handwritten content>"
}

If the ID is missing or illegible, set student_id to null and id_confidence to "low".
"""

# ── Logging ────────────────────────────────────────────────────────────────────

logging.basicConfig(
level=logging.INFO,
format="%(asctime)s [%(levelname)s] %(message)s"
)
log = logging.getLogger(__name__)

# ── Image Utilities ────────────────────────────────────────────────────────────

def resize_and_encode(image_path: Path) -> str:
with Image.open(image_path) as img:
img = img.convert("RGB")
w, h = img.size
if w > MAX_WIDTH:
img = img.resize((MAX_WIDTH, int(h * MAX_WIDTH / w)), Image.LANCZOS)
buf = BytesIO()
img.save(buf, format="JPEG", quality=85)
return base64.b64encode(buf.getvalue()).decode("utf-8")

# ── API Call ───────────────────────────────────────────────────────────────────

def call_qwen(image_b64: str) -> dict:
headers = {
"Authorization": f"Bearer {OPENROUTER_API_KEY}",
"Content-Type": "application/json",
}
payload = {
"model": MODEL,
"max_tokens": 2000,
"temperature": 0.1,
"messages": [{
"role": "user",
"content": [
{"type": "image_url",
"image_url": {"url": f"data:image/jpeg;base64,{image_b64}"}},
{"type": "text", "text": PROMPT}
]
}]
}
response = requests.post(OPENROUTER_URL, headers=headers,
json=payload, timeout=60)
response.raise_for_status()
content = response.json()["choices"][0]["message"]["content"]
content = re.sub(r"```json|```", "", content).strip()
return json.loads(content)

# ── Per-Image Processing ───────────────────────────────────────────────────────

def process_image(image_path: Path) -> dict:
log.info(f"Processing: {image_path.name}")
try:
image_b64 = resize_and_encode(image_path)
result    = call_qwen(image_b64)

        student_id = result.get("student_id")
        confidence = result.get("id_confidence", "low")
        student_text = result.get("student_text", "")

        if not student_id or confidence == "low":
            log.warning(f"Low confidence ID for {image_path.name} — using filename")
            student_id = image_path.stem

        return {
            "student_id":    student_id,
            "student_text":  student_text,
            "id_confidence": confidence,
            "source_file":   image_path.name,
            "error":         None
        }
    except Exception as e:
        log.error(f"Failed: {image_path.name} — {e}")
        return {
            "student_id":    image_path.stem,
            "student_text":  None,
            "id_confidence": None,
            "source_file":   image_path.name,
            "error":         str(e)
        }

# ── Main ───────────────────────────────────────────────────────────────────────

def main():
input_path = Path(INPUT_FOLDER)
if not input_path.exists():
log.error(f"Input folder not found: {INPUT_FOLDER}")
return

    images = [f for f in input_path.iterdir()
              if f.suffix.lower() in SUPPORTED_EXTENSIONS]

    if not images:
        log.warning("No supported images found.")
        return

    log.info(f"Found {len(images)} images — processing with {MAX_WORKERS} workers...")

    results = []
    with ThreadPoolExecutor(max_workers=MAX_WORKERS) as executor:
        futures = {executor.submit(process_image, img): img for img in images}
        for future in as_completed(futures):
            results.append(future.result())

    results.sort(key=lambda x: str(x["student_id"]))

    with open(OUTPUT_FILE, "w", encoding="utf-8") as f:
        json.dump(results, f, indent=2, ensure_ascii=False)

    errors   = [r for r in results if r["error"]]
    low_conf = [r for r in results if r["id_confidence"] == "low" and not r["error"]]

    log.info(f"Done. {len(results)} results → {OUTPUT_FILE}")
    log.info(f"  ✓ Successful:            {len(results) - len(errors)}")
    log.info(f"  ⚠ Filename fallbacks:    {len(low_conf)}")
    log.info(f"  ✗ Errors:               {len(errors)}")

if __name__ == "__main__":
main()