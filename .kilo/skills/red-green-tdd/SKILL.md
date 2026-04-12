---
name: red-green-tdd
description: >
  Use this skill whenever writing, modifying, or reviewing any Python code.
  Enforces red/green test-driven development: write failing tests first (red),
  confirm they fail by running pytest, then implement the code until tests pass
  (green). Also runs Ruff linting after every change. Never skip the red phase.
---

# Red/Green TDD Skill

## The Non-Negotiable Rule

**Every piece of code you write must follow this exact sequence. No exceptions.**

1. **Write the test first** — before any implementation code exists
2. **Run the tests — confirm RED** — the new test MUST fail
3. **Write the minimum implementation** to make the test pass
4. **Run the tests — confirm GREEN** — all tests must now pass
5. **Run Ruff** — lint and format the code
6. **Commit** — only commit when green and linted

If you skip step 2 (confirming red), stop and go back. A test that passes before
the implementation exists is a broken test.

## Commands to Run

### Run all tests
```bash
pytest
```

### Run tests with verbose output (preferred)
```bash
pytest -v
```

### Run a specific test file
```bash
pytest tests/test_your_module.py -v
```

### Run Ruff linter
```bash
ruff check .
```

### Run Ruff formatter
```bash
ruff format .
```

### Run Ruff linter with auto-fix
```bash
ruff check --fix .
```

### Run everything (lint + format check + tests)
```bash
ruff check . && ruff format --check . && pytest
```

## Session Start Protocol

At the start of every new Kilo Code session against an existing project, run:

```bash
pytest -v
```

This tells you:
- How many existing tests there are
- Whether the current codebase is passing
- What the test suite covers (read the test names)

Never make changes to a failing codebase without first understanding why it's failing.

## How to Write Tests (pytest style)

Tests live in `tests/`. File names must start with `test_`.

```python
# tests/test_example.py

def test_function_returns_expected_value():
    # Arrange
    input_data = "hello"

    # Act
    result = my_function(input_data)

    # Assert
    assert result == "HELLO"
```

Keep tests:
- **One assertion per test** where possible
- **Descriptively named** — the test name should read like a sentence
- **Independent** — no test should depend on another test's state

## Ruff Rules in This Project

The `pyproject.toml` enforces:

| Rule set | What it checks |
|----------|----------------|
| `E`, `W` | pycodestyle style errors and warnings |
| `F`      | pyflakes — unused imports, undefined names |
| `I`      | import sorting |
| `N`      | PEP8 naming conventions |
| `UP`     | outdated Python syntax that can be modernised |
| `B`      | common bugbear patterns (likely bugs) |
| `PT`     | pytest best practices |

Fix all Ruff errors before committing. Use `ruff check --fix .` for auto-fixable issues.

## What "Done" Means

A piece of code is only done when ALL of the following are true:

- [ ] Tests were written before implementation
- [ ] Tests failed before implementation (red confirmed)
- [ ] All tests pass after implementation (green confirmed)
- [ ] `ruff check .` returns no errors
- [ ] `ruff format --check .` returns no errors
- [ ] No existing tests were broken

## Anti-Patterns to Avoid

- ❌ Writing implementation first, tests second
- ❌ Skipping `pytest` after writing a test
- ❌ Writing a test and assuming it fails without running it
- ❌ Writing multiple features before testing any of them
- ❌ Ignoring Ruff errors and committing anyway
- ❌ Writing tests so broad they could never fail

## Quick Reference

| Command | When to run |
|---------|-------------|
| `pytest -v` | Session start + after every change |
| `pytest tests/test_file.py -v` | When working on a specific module |
| `ruff check .` | After every file change |
| `ruff check --fix .` | To auto-fix linting issues |
| `ruff format .` | To auto-format code |
| `ruff check . && ruff format --check . && pytest` | Before any commit |