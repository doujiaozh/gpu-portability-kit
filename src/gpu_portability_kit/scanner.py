"""Repository scanner."""

from __future__ import annotations

from dataclasses import asdict, dataclass
from pathlib import Path
from typing import Iterable, List, Union

from .rules import RULES


DEFAULT_IGNORES = {
    ".git",
    ".venv",
    "venv",
    "__pycache__",
    "node_modules",
    "dist",
    "build",
    ".mypy_cache",
    ".pytest_cache",
}

TEXT_SUFFIXES = {
    ".py",
    ".pyi",
    ".md",
    ".txt",
    ".yaml",
    ".yml",
    ".toml",
    ".json",
    ".sh",
    ".cu",
    ".cuh",
    ".cpp",
    ".c",
    ".h",
    ".hpp",
    ".ipynb",
}


@dataclass
class Finding:
    rule_id: str
    severity: str
    path: str
    line: int
    column: int
    message: str
    suggestion: str
    excerpt: str


@dataclass
class ScanResult:
    root: str
    findings: List[Finding]
    files_scanned: int


def scan_text(text: str, path: str = "<memory>") -> List[Finding]:
    findings: List[Finding] = []
    for line_no, line in enumerate(text.splitlines(), start=1):
        for rule in RULES:
            for match in rule.pattern.finditer(line):
                findings.append(
                    Finding(
                        rule_id=rule.id,
                        severity=rule.severity,
                        path=path,
                        line=line_no,
                        column=match.start() + 1,
                        message=rule.message,
                        suggestion=rule.suggestion,
                        excerpt=line.strip()[:200],
                    )
                )
    return findings


def iter_files(root: Path) -> Iterable[Path]:
    if root.is_file():
        yield root
        return

    for path in root.rglob("*"):
        if any(part in DEFAULT_IGNORES for part in path.parts):
            continue
        if not path.is_file():
            continue
        if path.suffix.lower() in TEXT_SUFFIXES or path.name in {"Dockerfile", "Makefile"}:
            yield path


def scan_path(path: Union[str, Path]) -> ScanResult:
    root = Path(path)
    findings: List[Finding] = []
    files_scanned = 0

    for file_path in iter_files(root):
        try:
            text = file_path.read_text(encoding="utf-8", errors="ignore")
        except OSError:
            continue
        files_scanned += 1
        findings.extend(scan_text(text, str(file_path)))

    return ScanResult(root=str(root), findings=findings, files_scanned=files_scanned)


def to_dict(result: ScanResult) -> dict:
    return asdict(result)
