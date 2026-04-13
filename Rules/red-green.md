# Red/Green TDD — Global Rule

These rules apply to every project, every session, without exception.

## Non-Negotiable Workflow

1. At the start of every session, run `pytest -v` before touching any code
2. Write tests BEFORE implementation — always
3. Run `pytest` to confirm tests FAIL (red) before implementing
4. Implement the minimum code to make tests pass
5. Run `pytest` to confirm tests PASS (green)
6. Run `ruff check . && ruff format --check .` before any commit
7. Never commit failing tests or Ruff errors

## Absolute Prohibitions

- Never write implementation before the test exists
- Never skip confirming the red phase
- Never commit without a passing test suite