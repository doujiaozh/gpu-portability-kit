"""Command-line interface."""

from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path
from typing import List, Optional

from .profile import BackendProfile, evaluate_findings
from .sarif import to_sarif
from .scanner import ScanResult, scan_path, to_dict


def format_text(result: ScanResult, evaluation: Optional[dict] = None) -> str:
    lines = [
        "Scanned {} file(s) under {}".format(result.files_scanned, result.root),
        "Findings: {}".format(len(result.findings)),
    ]
    if evaluation is not None:
        lines.append(
            "Profile: {} (blocking={}, warnings={}, allowed={}, unclassified={})".format(
                evaluation["profile"],
                evaluation["blocking_count"],
                evaluation["warning_count"],
                evaluation["allowed_count"],
                evaluation["unclassified_count"],
            )
        )
    for finding in result.findings:
        lines.append(
            "{}:{}:{} [{}] {} {}".format(
                finding.path,
                finding.line,
                finding.column,
                finding.severity,
                finding.rule_id,
                finding.message,
            )
        )
        lines.append("  excerpt: {}".format(finding.excerpt))
        lines.append("  suggestion: {}".format(finding.suggestion))
    return "\n".join(lines)


def main(argv: Optional[List[str]] = None) -> int:
    parser = argparse.ArgumentParser(
        prog="gpu-portability",
        description="Scan a repository for vendor-specific GPU assumptions.",
    )
    parser.add_argument("path", nargs="?", default=".")
    parser.add_argument("--format", choices=["text", "json", "sarif"], default="text")
    parser.add_argument("--output", help="Write report to file")
    parser.add_argument("--profile", help="Path to backend profile JSON")
    parser.add_argument(
        "--fail-on",
        choices=["none", "medium", "high"],
        default="none",
        help="Exit non-zero if a finding at or above this severity exists.",
    )
    args = parser.parse_args(argv)

    result = scan_path(args.path)
    evaluation = None
    if args.profile:
        profile = BackendProfile.from_file(args.profile)
        evaluation = evaluate_findings(result, profile)

    if args.format == "sarif":
        payload = json.dumps(to_sarif(result), indent=2, ensure_ascii=False)
    elif args.format == "json":
        payload_dict = to_dict(result)
        if evaluation is not None:
            payload_dict["profile_evaluation"] = evaluation
        payload = json.dumps(payload_dict, indent=2, ensure_ascii=False)
    else:
        payload = format_text(result, evaluation)

    if args.output:
        Path(args.output).write_text(payload, encoding="utf-8")
    else:
        print(payload)

    if evaluation is not None and evaluation["blocking_count"] > 0:
        return 2

    if args.fail_on != "none":
        order = {"medium": 1, "high": 2}
        threshold = order[args.fail_on]
        if any(order.get(f.severity, 0) >= threshold for f in result.findings):
            return 2

    return 0


if __name__ == "__main__":
    sys.exit(main())
