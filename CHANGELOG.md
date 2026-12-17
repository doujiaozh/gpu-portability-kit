# Changelog

All notable changes to this project will be documented in this file.

The format is based on Keep a Changelog, and this project adheres to Semantic Versioning.

## [0.3.0] - 2026-12-17

### Added

- SARIF 2.1.0 output via `--format sarif`.
- Rules CUDA-007 for direct tensor.to CUDA transfers.
- Rules CUDA-008 for direct torch.device CUDA construction.
- SARIF and rule tests.

## [0.2.0] - 2026-12-16

### Added

- Minimal backend profile support.
- `--profile` CLI option.
- Profile evaluation in text and JSON output.
- Example profile at `profiles/example-backend.json`.
- Tests for profile loading and evaluation.

## [0.1.0] - 2026-12-16

### Added

- Static scanner for vendor-specific GPU assumptions.
- Rules CUDA-001 through CUDA-006.
- Text and JSON report output.
- `--fail-on` CI threshold.
- Basic tests and CI workflow.
