---
name: handwriting-ocr
description: Extracts student IDs and handwritten text from image folders using Qwen2.5-VL-32B via OpenRouter API
license: MIT
metadata:
  author: writing-assessment-team
  version: 1.0.0
trigger_phrases:
  - ocr
  - handwriting
  - extract student id
  - scan response sheets
---

# Handwriting OCR Pipeline

## Metadata

| Field | Value |
|-------|-------|
| Name | handwriting-ocr |
| Version | 1.0.0 |
| Description | Extracts student IDs and handwritten text from image folders using Qwen2.5-VL-32B via OpenRouter API |
| Trigger phrases | ocr, handwriting, extract student id, scan response sheets |

## Features

- Parallel processing of image folders (5 workers default)
- Automatic student ID extraction from header blocks
- Full handwritten text transcription
- Confidence scoring (high/medium/low)
- Human-in-the-loop review workflow
- Fallback to filename when ID extraction fails

## Usage

```bash
python -m src.main --input ./images --output ./output.json --api-key YOUR_API_KEY
```

### Arguments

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

## Human-in-the-Loop Workflow

1. **Process images**: `python -m src.main -i ./images -o ./output.json -k KEY --review-report ./review.json`
2. **Review flagged items** in `./review.json` where `needs_review: true`
3. **Create corrections file**:
   ```json
   {
     "image05.jpg": {
       "student_id": "67890",
       "student_text": "Human-verified text...",
       "id_confidence": "verified"
     }
   }
   ```
4. **Apply corrections**: `python -m src.main -i ./images -o ./final.json -k KEY --corrections ./corrections.json`

## Output Format

```json
[
  {
    "student_id": "12345",
    "student_text": "Full transcription...",
    "id_confidence": "high",
    "source_file": "image01.jpg",
    "error": null,
    "needs_review": false
  }
]
```

## Supported Image Formats

- JPEG (.jpg, .jpeg)
- PNG (.png)
- WebP (.webp)
- BMP (.bmp)
- TIFF (.tiff)