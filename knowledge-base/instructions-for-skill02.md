# Red/Green TDD with Ruff in Kilo Code (WebStorm)

A complete setup guide based on Simon Willison's Agentic Engineering Patterns:
- [Red/green TDD](https://simonwillison.net/guides/agentic-engineering-patterns/red-green-tdd/)
- [First run the tests](https://simonwillison.net/guides/agentic-engineering-patterns/first-run-the-tests/)

---

## The Philosophy

Simon Willison's pattern in two sentences:

> "Write the tests first. Confirm they fail (red). Then implement until they pass (green)."

The key insight for agentic coding: **if you skip confirming the red phase, you risk writing
tests that already pass — meaning they never actually exercise your new code.** Kilo Code
must be forced to run tests at every stage, not just at the end.

---

## Part 1: Project Setup

### 1.1 Install the tools

```bash
pip install ruff pytest
```

Ruff replaces flake8, black, isort, and pyupgrade in a single fast tool.

### 1.2 Create `pyproject.toml`

Place this in your project root. It configures both Ruff and pytest in one file:

```toml
[tool.ruff]
line-length    = 88
target-version = "py311"

[tool.ruff.lint]
select = [
    "E",   # pycodestyle errors
    "F",   # pyflakes
    "W",   # pycodestyle warnings
    "I",   # isort
    "N",   # pep8-naming
    "UP",  # pyupgrade
    "B",   # flake8-bugbear
    "PT",  # flake8-pytest-style
]
ignore = ["E501"]  # Line length handled by formatter

[tool.ruff.format]
quote-style = "double"
indent-style = "space"

[tool.pytest.ini_options]
testpaths     = ["tests"]
addopts       = "-v --tb=short"
```

### 1.3 Create the test directory

```bash
mkdir tests
touch tests/__init__.py
```

Your project structure should look like:

```
your-project/
├── pyproject.toml
├── src/
│   └── your_module/
│       └── __init__.py
└── tests/
    └── __init__.py
```

---

## Part 2: Kilo Code Configuration

This is where you enforce the red/green discipline on Kilo Code itself.

### 2.1 Create the TDD Skill

Create `.kilo/skills/red-green-tdd/SKILL.md`:

```markdown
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
```

### 2.2 Add TDD Rules to Your Coder Mode

In **Kilo Code Settings → Modes → Code (your coding mode)**, add to **Custom Instructions**:

```
Always follow red/green TDD using the red-green-tdd skill.
Before writing any implementation, write the test first and run pytest to
confirm it fails. Never skip the red phase. After implementation, run
pytest to confirm green, then run: ruff check . && ruff format --check .
```

### 2.3 Add a Global Rule (belt and braces)

Create `.kilo/rules/tdd.md` to enforce this at the project level regardless of mode:

```markdown
# TDD Rules

- Every new Python function or class must have corresponding pytest tests
- Tests must be written BEFORE implementation (test-first)
- Run `pytest` to confirm tests fail before implementing (red phase)
- Run `pytest` again after implementation to confirm passing (green phase)
- Run `ruff check .` after every change
- Never commit code with failing tests or Ruff errors
```

---

## Part 3: Starting Every Session

Simon Willison's "first run the tests" pattern — apply this every time:

When you open Kilo Code in WebStorm on an existing project, your **first message** should be:

> First run the tests

Or more explicitly:

> Run `pytest -v` and tell me what you find

This forces Kilo to:
1. Discover the test suite
2. Understand its current state
3. Enter a testing mindset before touching any code

---

## Part 4: Prompting Kilo Code

### For new functions
```
Build a Python function to [description]. Use red/green TDD.
```

### For bug fixes
```
Fix [bug description]. First run the tests to confirm current state,
then use red/green TDD to add a failing test that reproduces the bug,
then fix it.
```

### For new features
```
Add [feature]. First run the tests. Then use red/green TDD.
Write the test first, confirm it fails, then implement.
```

These short prompts carry enormous weight — every model understands
"red/green TDD" as a complete software engineering discipline.

---

## Part 5: Verifying It's Working

After setup, test the workflow by asking Kilo:

> Build a Python function called `add(a, b)` that returns the sum of two numbers.
> Use red/green TDD.

You should see Kilo:
1. Create `tests/test_math.py` with a failing test
2. Run `pytest` — **show you a red failure**
3. Create `src/math_utils.py` with the `add` function
4. Run `pytest` — **show you green passing**
5. Run `ruff check .` — clean

If Kilo skips step 2 or goes straight to implementation, your Custom Instructions
or skill description need tightening. Add more explicit language like:

> "You MUST run pytest after writing the test and BEFORE writing any implementation.
> Show me the failing test output."

---

## Quick Reference

| Command | When to run |
|---------|-------------|
| `pytest -v` | Session start + after every change |
| `pytest tests/test_file.py -v` | When working on a specific module |
| `ruff check .` | After every file change |
| `ruff check --fix .` | To auto-fix linting issues |
| `ruff format .` | To auto-format code |
| `ruff check . && ruff format --check . && pytest` | Before any commit |