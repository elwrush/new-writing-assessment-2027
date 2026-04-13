# TDD Rules

- Every new Python function or class must have corresponding pytest tests
- Tests must be written BEFORE implementation (test-first)
- Run `pytest` to confirm tests fail before implementing (red phase)
- Run `pytest` again after implementation to confirm passing (green phase)
- Run `ruff check .` after every change
- Never commit code with failing tests or Ruff errors