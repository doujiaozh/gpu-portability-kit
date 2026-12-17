"""Backend profile loading and finding evaluation."""

from __future__ import annotations

import json
from dataclasses import dataclass
from pathlib import Path
from typing import Dict, List, Union

from .scanner import Finding, ScanResult


@dataclass
class BackendProfile:
    name: str
    rules: Dict[str, str]

    @classmethod
    def from_file(cls, path: Union[str, Path]) -> "BackendProfile":
        profile_path = Path(path)
        data = json.loads(profile_path.read_text(encoding="utf-8"))
        return cls(
            name=str(data.get("name", profile_path.stem)),
            rules=dict(data.get("rules", {})),
        )


def evaluate_findings(result: ScanResult, profile: BackendProfile) -> Dict[str, object]:
    blocking: List[Finding] = []
    warnings: List[Finding] = []
    allowed: List[Finding] = []
    unclassified: List[Finding] = []

    for finding in result.findings:
        status = profile.rules.get(finding.rule_id)
        if status == "unsupported":
            blocking.append(finding)
        elif status == "warning":
            warnings.append(finding)
        elif status == "supported":
            allowed.append(finding)
        else:
            unclassified.append(finding)

    return {
        "profile": profile.name,
        "blocking_count": len(blocking),
        "warning_count": len(warnings),
        "allowed_count": len(allowed),
        "unclassified_count": len(unclassified),
        "blocking": [f.rule_id for f in blocking],
        "warnings": [f.rule_id for f in warnings],
        "allowed": [f.rule_id for f in allowed],
        "unclassified": [f.rule_id for f in unclassified],
    }
