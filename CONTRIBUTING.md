# Contributing

## Development setup

```bash
python -m pip install -e ".[dev]"
pytest -q
python -m pip install -e ".[lint]"
ruff check src tests
```

## Pull requests

- Keep changes small and focused.
- Add or update tests for scanner rules.
- Update `README.md` when CLI behavior changes.
- Do not use vendor trademarks in new project names, package names, or logos.

## Rule contribution

Add a `Rule` in `src/gpu_portability_kit/rules.py` and a test in `tests/test_scanner.py`.
