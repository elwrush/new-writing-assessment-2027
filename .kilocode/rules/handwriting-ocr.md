# handwriting-ocr.md

Rule

When asked to process, transcribe, or extract text from handwritten student
response sheet images, always use the `handwriting-ocr` skill.

## Non-Negotiable Workflow

1. Always use the `handwriting-ocr` skill — never improvise an alternative approach
2. Always confirm the user has set `OPENROUTER_API_KEY` before running
3. Always confirm the `INPUT_FOLDER` path exists before processing
4. Always resize images to max 1024px width before sending to Qwen
5. Always run with 5 parallel workers via ThreadPoolExecutor
6. Always save output to a JSON file — never just print to console

## ID Confidence Rules

- `high` or `medium` confidence → use extracted student ID
- `low` confidence or null → fall back to image filename stem, no exceptions
- Always include `id_confidence` and `source_file` in every output entry

## Never

- Never send full-resolution images to the API
- Never skip the resize step to save time
- Never omit the error field from output entries
- Never process images one by one when batch processing is possibleRule description here...

## Guidelines

- Guideline 1
- Guideline 2
