import json

from gpu_portability_kit.sarif import to_sarif
from gpu_portability_kit.scanner import ScanResult, scan_text


def test_sarif_structure():
    findings = scan_text('x = tensor.cuda()\ny = tensor.to("cuda")\n')
    result = ScanResult(root=".", findings=findings, files_scanned=1)
    sarif = to_sarif(result)

    assert sarif["version"] == "2.1.0"
    assert sarif["$schema"].endswith("sarif-2.1.0.json")

    run = sarif["runs"][0]
    driver = run["tool"]["driver"]
    assert driver["name"] == "gpu-portability-kit"

    results = run["results"]
    rule_ids = [item["ruleId"] for item in results]
    assert "CUDA-001" in rule_ids
    assert "CUDA-007" in rule_ids

    first = results[0]
    assert first["level"] in {"error", "warning", "note"}
    loc = first["locations"][0]["physicalLocation"]
    assert "uri" in loc["artifactLocation"]
    assert loc["region"]["startLine"] >= 1

    dumped = json.dumps(sarif)
    assert "CUDA-001" in dumped
