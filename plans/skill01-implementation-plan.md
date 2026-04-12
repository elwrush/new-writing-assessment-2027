# Skill 01: Handwriting OCR Pipeline — Implementation Plan

## Overview
Transform the Vite/JS project into a Python-based handwriting OCR pipeline that extracts student IDs and handwritten text from image folders using Qwen2.5-VL-32B via OpenRouter API.

## Current State
- Vite/JS project (`index.html`, `src/main.js`)
- Knowledge base JSON files (IELTS, FIRST-for-schools, KEY-for-schools, PET-for-schools)
- Python OCR pipeline defined in `knowledge-base/instructions-for-skill01.md`

## Target Architecture

```mermaid
flowchart TD
    subgraph Input
        A[Image Folder<br/>./images]
    end
    
    subgraph Processing
        B[resize_and_encode<br/>Max 1024px, JPEG]
        C[call_qwen API<br/>Qwen2.5-VL-32B]
        D[process_image<br/>Extract ID + Text]
    end
    
    subgraph Parallel
        E[ThreadPoolExecutor<br/>5 workers]
    end
    
    subgraph Output
        F[output.json<br/>Sorted results]
        G[Error/Fallback<br/>Filename as ID]
    end
    
    A --> B --> C --> D --> E
    E --> F
    D -->|low confidence| G
```

## Implementation Plan

### 1. Project Structure
```
WRITING-ASSESSMENT/
├── images/              # Input image folder
├── output/              # Generated output
├── src/
│   ├── __init__.py
│   ├── ocr_pipeline.py  # Core OCR logic
│   ├── api_client.py    # OpenRouter API calls
│   ├── image_utils.py   # Image processing utilities
│   └── main.py          # CLI entry point
├── tests/
│   └── test_ocr_pipeline.py
├── requirements.txt
├── pyproject.toml
└── README.md
```

### 2. Core Components

| Component | Responsibility |
|-----------|----------------|
| `image_utils.py` | Resize images to max 1024px, convert to base64 JPEG |
| `api_client.py` | Call OpenRouter API with Qwen2.5-VL-32B model |
| `ocr_pipeline.py` | Orchestrate processing, parallel execution, error handling |
| `main.py` | CLI interface with argument parsing |

### 3. CLI Interface
```bash
python -m src.main --input ./images --output ./output.json --api-key <KEY> --workers 5
```

| Argument | Default | Description |
|----------|---------|-------------|
| `--input` | `./images` | Path to image folder |
| `--output` | `./output.json` | Output JSON path |
| `--api-key` | (required) | OpenRouter API key |
| `--workers` | `5` | Parallel workers |
| `--max-width` | `1024` | Max image width |
| `--verbose` | `False` | Enable debug logging |

### 4. Output Format
```json
[
  {
    "student_id": "12345",
    "student_text": "Full transcription...",
    "id_confidence": "high",
    "source_file": "image01.jpg",
    "error": null
  }
]
```

### 5. Fallback Behavior
- `id_confidence: "low"` → use filename as student ID
- Any exception → return error in JSON, use filename

## Todo List

- [ ] Create Python project structure (`src/`, `tests/`)
- [ ] Implement `image_utils.py` — resize and base64 encoding
- [ ] Implement `api_client.py` — OpenRouter API calls
- [ ] Implement `ocr_pipeline.py` — orchestration + parallel processing
- [ ] Implement `main.py` — CLI interface with argparse
- [ ] Create `requirements.txt` / `pyproject.toml`
- [ ] Write unit tests for core components
- [ ] Create `README.md` with usage instructions
