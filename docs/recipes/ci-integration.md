# Recipe: CI integration

Run the scanner in CI and fail on high-severity findings.

```yaml
- name: GPU portability scan
  run: |
    python -m pip install -e .
    gpu-portability . --format json --output gpu-portability-report.json --fail-on high
```

Upload the report as an artifact for review.

Notes:

- Start with `--fail-on high` to avoid blocking on medium findings.
- Use `--format json` when another tool consumes the report.
