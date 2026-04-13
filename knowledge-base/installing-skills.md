# Installing Skills in Kilo Code

This guide explains how to properly install and register skills in the WRITING-ASSESSMENT project.

## Directory Structure

Skills must be placed in the `.kilo/skills/` directory with this structure:

```
.kilo/
└── skills/
    └── {skill-name}/
        └── SKILL.md
```

## SKILL.md Format

The `SKILL.md` file uses YAML frontmatter followed by Markdown content.

### Required Frontmatter Fields

| Field | Description |
|-------|-------------|
| `name` | Must match the parent directory name exactly |
| `description` | Brief description of what the skill does |
| `license` | License type (e.g., MIT, Apache-2.0) |
| `metadata.version` | Semantic version string |
| `metadata.author` | Author or organization |

### Optional Fields

| Field | Description |
|-------|-------------|
| `trigger_phrases` | Array of phrases that activate this skill |

### Example Frontmatter

```yaml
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
```

## Critical Rule: Name Must Match Directory

The `name` field in the SKILL.md frontmatter **must match** the parent directory name:

```
✅ Correct:
skills/
└── handwriting-ocr/
    └── SKILL.md  # name: handwriting-ocr  ← MATCHES!

❌ Incorrect:
skills/
└── my-awesome-skill/
    └── SKILL.md  # name: handwriting-ocr  ← DOES NOT MATCH!
```

## Registering in skills.json

After creating the skill directory and SKILL.md, you must register it in `.kilo/skills.json`.

### Add Entry to skills.json

```json
{
  "name": "handwriting-ocr",
  "version": "1.0.0",
  "description": "Extracts student IDs and handwritten text from image folders using Qwen2.5-VL-32B via OpenRouter API",
  "trigger_phrases": ["ocr", "handwriting", "extract student id", "scan response sheets"],
  "path": ".kilo/skills/handwriting-ocr"
}
```

### Important: Path Format

- Use **relative paths** from the project root
- Prefix with `.kilo/` since skills live in `.kilo/skills/`
- Do NOT use absolute paths

## Step-by-Step Installation

1. **Create the skill directory**
   ```bash
   mkdir -p .kilo/skills/{skill-name}
   ```

2. **Create SKILL.md with correct frontmatter**
   - Start with `---` on line 1
   - Include all required fields
   - Ensure `name` matches the directory
   - End with `---`
   - Follow with Markdown content

3. **Add entry to skills.json**
   - Add a new object to the JSON array
   - Set `path` to `.kilo/skills/{skill-name}`

4. **Verify the skill loads**
   - Restart your Kilo Code session
   - Test with a trigger phrase

## Common Mistakes to Avoid

| Mistake | Why It's Wrong | How to Fix |
|---------|----------------|------------|
| Missing frontmatter | System cannot read skill metadata | Add YAML block starting with `---` |
| Name mismatch | Skill won't be recognized | Ensure `name` in frontmatter = directory name |
| Wrong path in skills.json | Skill cannot be located | Use `.kilo/skills/{name}` format |
| Frontmatter not at top | YAML won't parse correctly | `---` must be on line 1 |

## Example: Installing a New Skill

To install a "pdf-processing" skill:

```bash
mkdir -p .kilo/skills/pdf-processing
```

Create `.kilo/skills/pdf-processing/SKILL.md`:

```yaml
---
name: pdf-processing
description: Extract text and tables from PDF files, fill forms, merge documents
license: Apache-2.0
metadata:
  author: your-name
  version: 1.0.0
---

# PDF Processing Skill

Instructions and documentation...
```

Add to `.kilo/skills.json`:

```json
{
  "name": "pdf-processing",
  "version": "1.0.0",
  "description": "Extract text and tables from PDF files, fill forms, merge documents",
  "trigger_phrases": ["pdf", "extract text from pdf", "fill pdf forms"],
  "path": ".kilo/skills/pdf-processing"
}
```
