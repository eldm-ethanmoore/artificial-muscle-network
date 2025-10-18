# Contributing to AMN

Thank you for considering contributing!

- Use Python 3.9+
- Zero external dependencies (stdlib only)
- Follow PEP 8 and add type hints
- Keep functions small and focused (<50 lines)
- Add/maintain docstrings with examples
- Include unit tests for new features (unittest)

## Development setup

```
python -m venv .venv
. .venv/Scripts/Activate.ps1  # Windows PowerShell
python -m pip install -e .
```

## Running tests

```
python -m unittest discover -s tests -p "test_*.py" -v
```

## Pull requests

- One feature/fix per PR
- Update docs/examples if behavior changes
- Ensure tests pass and coverage stays healthy