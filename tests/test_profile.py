import json
from pathlib import Path

from gpu_portability_kit.profile import BackendProfile, evaluate_findings
from gpu_portability_kit.scanner import ScanResult, scan_text


def write_profile(tmp_path: Path) -> Path:
    path = tmp_path / "profile.json"
    path.write_text(
        json.dumps(
            {
                "name": "example-backend",
                "rules": {
                    "CUDA-001": "unsupported",
                    "CUDA-002": "warning",
                    "CUDA-003": "supported",
                },
            }
        ),
        encoding="utf-8",
    )
    return path


def test_load_profile(tmp_path):
    profile = BackendProfile.from_file(write_profile(tmp_path))
    assert profile.name == "example-backend"
    assert profile.rules["CUDA-001"] == "unsupported"


def test_evaluate_findings(tmp_path):
    findings = scan_text(
        "x = tensor.cuda()\n"
        "torch.cuda.is_available()\n"
        "device = 'cuda:0'\n"
        "nvidia-smi\n"
    )
    result = ScanResult(root=".", findings=findings, files_scanned=1)
    profile = BackendProfile.from_file(write_profile(tmp_path))
    evaluation = evaluate_findings(result, profile)

    assert evaluation["profile"] == "example-backend"
    assert evaluation["blocking_count"] == 1
    assert evaluation["warning_count"] == 1
    assert evaluation["allowed_count"] == 1
    assert evaluation["unclassified_count"] >= 1
