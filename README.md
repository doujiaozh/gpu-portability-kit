# gpu-portability-kit

A toolkit for scanning GPU workloads for vendor-specific assumptions and producing actionable portability reports.

> This project is not affiliated with or endorsed by NVIDIA Corporation. CUDA is a trademark of NVIDIA Corporation. The project name intentionally avoids vendor trademarks.

## Why

GPU code often contains hard-coded assumptions such as direct device calls, vendor-specific CLI invocations, and runtime API usage. These assumptions make migration to other backends expensive. This project starts with a static scanner and grows toward migration helpers, recipes, and teaching examples.

## Scope

- Scan a repository for vendor-specific GPU assumptions.
- Report findings as text, JSON, or SARIF 2.1.0.
- Provide migration suggestions.
- Evaluate findings against a backend profile.
- Run in CI with a configurable failure threshold.

## Rules

- CUDA-001: direct .cuda() call
- CUDA-002: torch.cuda usage
- CUDA-003: hard-coded device='cuda'
- CUDA-004: nvidia-smi invocation
- CUDA-005: CUDA runtime API calls
- CUDA-006: cuDNN backend configuration
- CUDA-007: tensor.to("cuda")
- CUDA-008: torch.device("cuda")

## Install

    python -m pip install -e ".[dev]"

## Usage

    gpu-portability .
    gpu-portability . --format json
    gpu-portability . --format sarif --output report.sarif
    gpu-portability . --fail-on high
    gpu-portability . --profile profiles/example-backend.json

## Roadmap

- v0.1: Static scanner + text/JSON report + CI
- v0.2: Backend profiles and profile evaluation
- v0.3: SARIF output and additional device-call rules
- v0.4: Recipes for common framework workflows
- v0.5: Mini inference and teaching examples

## License

Apache-2.0

## Z Universe

- [Z-OS](https://github.com/doujiaozh/Z-OS) — from-scratch x86_64 64-bit OS
- [Z-Lang](https://github.com/doujiaozh/Z-Lang) — self-hosting compiler
- [GhostGPU](https://github.com/doujiaozh/GhostGPU) — pure Verilog RTL GPU
- [RISC-V-Emu](https://github.com/doujiaozh/RISC-V-Emu) — RV32 interpreter + JIT emulator
- [gpu-portability-kit](https://github.com/doujiaozh/gpu-portability-kit) — GPU portability scanner with SARIF
- [win-disk-reclaim](https://github.com/doujiaozh/win-disk-reclaim) — whitelist disk scanner

