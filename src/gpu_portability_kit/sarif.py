"""SARIF 2.1.0 report generation."""

from __future__ import annotations

from typing import Dict, List

from . import __version__
from .rules import RULES
from .scanner import ScanResult


SEVERITY_TO_LEVEL = {
    "high": "error",
    "medium": "warning",
    "low": "note",
}


def to_sarif(result: ScanResult) -> Dict[str, object]:
    rule_index: Dict[str, int] = {rule.id: idx for idx, rule in enumerate(RULES)}
    sarif_rules: List[Dict[str, object]] = []
    for rule in RULES:
        sarif_rules.append(
            {
                "id": rule.id,
                "shortDescription": {"text": rule.message},
                "help": {"text": rule.suggestion},
                "properties": {"severity": rule.severity},
            }
        )

    sarif_results: List[Dict[str, object]] = []
    for finding in result.findings:
        entry: Dict[str, object] = {
            "ruleId": finding.rule_id,
            "level": SEVERITY_TO_LEVEL.get(finding.severity, "warning"),
            "message": {"text": finding.message},
            "locations": [
                {
                    "physicalLocation": {
                        "artifactLocation": {"uri": finding.path},
                        "region": {
                            "startLine": finding.line,
                            "startColumn": finding.column,
                        },
                    }
                }
            ],
        }
        if finding.rule_id in rule_index:
            entry["ruleIndex"] = rule_index[finding.rule_id]
        sarif_results.append(entry)

    return {
        "$schema": "https://json.schemastore.org/sarif-2.1.0.json",
        "version": "2.1.0",
        "runs": [
            {
                "tool": {
                    "driver": {
                        "name": "gpu-portability-kit",
                        "version": __version__,
                        "rules": sarif_rules,
                    }
                },
                "results": sarif_results,
            }
        ],
    }
