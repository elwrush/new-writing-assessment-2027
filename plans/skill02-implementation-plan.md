# Red/Green TDD Skill Implementation Plan

## Overview

This plan outlines the implementation of the Red/Green TDD skill based on [instructions-for-skill02.md](../knowledge-base/instructions-for-skill02.md).

## Completed

- [x] `.kilo/skills/red-green-tdd/SKILL.md` - Created with full TDD instructions

## Pending (Requires Code Mode)

1. **Create `pyproject.toml`** - Ruff and pytest configuration
2. **Create `tests/` directory** - Demo test structure with `__init__.py`
3. **Create `tests/demo/`** - Sample module for demonstration
4. **Create `tests/demo/test_math.py`** - Example tests showing TDD workflow
5. **Create `src/demo/`** - Minimal implementation to pass tests
6. **Create `.kilo/rules/tdd.md`** - Global TDD enforcement rule
7. **Update `skills.json`** - Register the new skill

## Project Structure

```
WRITING-ASSESSMENT/
├── pyproject.toml                    # Ruff + pytest config
├── .kilo/
│   ├── skills.json                   # Updated with red-green-tdd
│   ├── rules/
│   │   └── tdd.md                    # Global TDD enforcement
│   └── skills/
│       ├── handwriting-ocr/          # Existing skill
│       └── red-green-tdd/           # NEW skill
│           └── SKILL.md
├── src/
│   └── demo/                         # Demo module
│       ├── __init__.py
│       └── math_utils.py             # add(a, b) function
└── tests/
    ├── __init__.py
    └── demo/
        ├── __init__.py
        └── test_math.py              # Tests for add function
```

## TDD Workflow Demo

The demo tests will show the red-green workflow:

1. `tests/demo/test_math.py` - Contains tests that FAIL initially (red)
2. `src/demo/math_utils.py` - Implementation added AFTER tests confirm red

This creates a working example of the TDD cycle that can be verified with:
```bash
pytest -v
```

## Skill Registration

The new skill will be registered in `skills.json` with:
- **id**: `red-green-tdd`
- **name**: Red/Green TDD
- **description**: Enforces test-first development with red/green cycle
- **skillFile**: `.kilo/skills/red-green-tdd/SKILL.md`