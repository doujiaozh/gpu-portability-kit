"""Command-line interface."""

from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path
from typing import List, Optional

from .scanner import ScanResult, scan_path, to_dict


def format_text(result: ScanResult) -> str:
    lines = [
        "Scanned {} file(s) under {}".format(result.files_scanned, result.root),
        "Findings: {}".format(len(result.findings)),
    ]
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
    parser.add_argument("--format", choices=["text", "json"], default="text")
    parser.add_argument("--output", help="Write report to file")
    parser.add_argument(
        "--fail-on",
        choices=["none", "medium", "high"],
        default="none",
        help="Exit non-zero if a finding at or above this severity exists.",
    )
    args = parser.parse_args(argv)

    result = scan_path(args.path)

    if args.format == "json":
        payload = json.dumps(to_dict(result), indent=2, ensure_ascii=False)
    else:
        payload = format_text(result)

    if args.output:
        Path(args.output).write_text(payload, encoding="utf-8")
    else:
        print(payload)

    if args.fail_on != "none":
        order = {"medium": 1, "high": 2}
        threshold = order[args.fail_on]
        if any(order.get(f.severity, 0) >= threshold for f in result.findings):
            return 2

    return 0


if __name__ == "__main__":
    sys.exit(main())
