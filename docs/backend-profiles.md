# Backend Profiles

v0.2 introduces minimal backend profile support. A profile maps rule IDs to one of:

- `unsupported`: treated as blocking
- `warning`: reported as warning
- `supported`: allowed

## Profile shape

    {
      "name": "example-backend",
      "supports": {
        "device_strings": ["cpu", "example"],
        "runtime_apis": []
      },
      "rules": {
        "CUDA-001": "unsupported",
        "CUDA-002": "unsupported"
      }
    }

## CLI

    gpu-portability . --profile profiles/example-backend.json
    gpu-portability . --profile profiles/example-backend.json --format json

When `--profile` is provided:

- Findings are classified as blocking, warning, allowed, or unclassified.
- JSON output includes `profile_evaluation`.
- The command exits with code `2` if there are blocking findings.
