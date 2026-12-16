# Backend Profiles (v0.2 design)

v0.1 scans for vendor-specific assumptions. v0.2 introduces backend profiles so findings can be evaluated against a target backend.

## Profile shape

```json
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
```

## Planned CLI

```bash
gpu-portability . --profile profiles/example-backend.json
```

## Status

Design only. No implementation in v0.1.
