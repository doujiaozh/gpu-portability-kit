# gpu-portability-kit

A toolkit for scanning GPU workloads for vendor-specific assumptions and producing actionable portability reports.

> This project is not affiliated with or endorsed by NVIDIA Corporation. CUDA is a trademark of NVIDIA Corporation. The project name intentionally avoids vendor trademarks.

## Why

GPU code often contains hard-coded assumptions such as direct device calls, vendor-specific CLI invocations, and runtime API usage. These assumptions make migration to other backends expensive. This project starts with a static scanner and grows toward migration helpers, recipes, and teaching examples.

## Scope

- Scan a repository for vendor-specific GPU assumptions.
- Report findings as text or JSON.
- Provide migration suggestions.
- Evaluate findings against a backend profile.
- Run in CI with a configurable failure threshold.

## Install

    python -m pip install -e ".[dev]"

## Usage

    gpu-portability .
    gpu-portability . --format json
    gpu-portability . --fail-on high
    gpu-portability . --output report.json --format json
    gpu-portability . --profile profiles/example-backend.json

## Example output

    Scanned 12 file(s) under .
    Findings: 2
    src/model.py:14:9 [high] CUDA-001 Direct device call ties tensor/model to a specific GPU backend.
      excerpt: x = tensor.cuda()
      suggestion: Route through a device selection helper and provide a CPU/other-backend fallback.

## Roadmap

- v0.1: Static scanner + text/JSON report + CI
- v0.2: Backend profiles and profile evaluation
- v0.3: Recipes for common framework workflows
- v0.4: Mini inference and teaching examples
- v0.5: Plugin interface and CI integrations

## License

Apache-2.0
