# Handwriting OCR Pipeline

Extracts student IDs and handwritten text from image folders using Qwen2.5-VL-32B via OpenRouter API.

## Requirements

- Python 3.9+
- OpenRouter API key

## Installation

```bash
pip install -r requirements.txt
```

## Usage

### Basic Processing

```bash
python -m src.main --input ./images --output ./output.json --api-key YOUR_API_KEY
```

### Human-in-the-Loop Workflow

```bash
# Step 1: Process images and generate review report
python -m src.main -i ./images -o ./output.json -k YOUR_KEY --review-report ./review_report.json

# Step 2: Human reviews the items needing correction (in review_report.json)
# Create corrections file (corrections.json):
# {
#   "image01.jpg": { "student_id": "12345", "student_text": "corrected text" }
# }

# Step 3: Apply corrections and generate final output
python -m src.main -i ./images -o ./final_output.json -k YOUR_KEY --corrections ./corrections.json
```

## Arguments

| Argument | Default | Description |
|----------|---------|-------------|
| `--input`, `-i` | `./images` | Path to image folder |
| `--output`, `-o` | `./output.json` | Output JSON path |
| `--api-key`, `-k` | (required) | OpenRouter API key |
| `--workers`, `-w` | `5` | Parallel workers |
| `--max-width` | `1024` | Max image width (px) |
| `--verbose`, `-v` | `False` | Enable debug logging |
| `--review-report` | (none) | Path to save review report |
| `--corrections` | (none) | Path to corrections JSON |

## Output Format

```json
[
  {
    "student_id": "12345",
    "student_text": "Full transcription of handwritten content...",
    "id_confidence": "high",
    "source_file": "image01.jpg",
    "error": null,
    "needs_review": false
  }
]
```

## Human-in-the-Loop Workflow

1. **Initial Processing**: All images are processed with confidence scoring
2. **Review Report**: Generated with `--review-report` flag — lists items where:
   - `id_confidence` is "low" or "medium"
   - `error` is not null
   - `needs_review` is true
3. **Human Review**: Reviewer examines flagged items and creates corrections file
4. **Apply Corrections**: Pipeline merges corrections with `--corrections` flag
5. **Final Output**: Verified results with `id_confidence = "verified"`

### Review Report Structure

```json
{
  "total": 100,
  "needs_review_count": 15,
  "reviewed_count": 85,
  "items_needing_review": [
    {
      "student_id": null,
      "student_text": "...",
      "id_confidence": "low",
      "source_file": "image05.jpg",
      "error": null,
      "needs_review": true
    }
  ]
}
```

### Corrections File Structure

```json
{
  "image05.jpg": {
    "student_id": "67890",
    "student_text": "Human-verified transcription text...",
    "id_confidence": "verified"
  }
}
```

## Supported Image Formats

- JPEG (.jpg, .jpeg)
- PNG (.png)
- WebP (.webp)
- BMP (.bmp)
- TIFF (.tiff)

## Configuration

Set your OpenRouter API key via `--api-key` argument:

```bash
export OPENROUTER_API_KEY=sk-or-...
python -m src.main -i ./images -o ./output.json