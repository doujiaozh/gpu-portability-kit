"""Detection rules for vendor-specific GPU assumptions."""

from __future__ import annotations

from dataclasses import dataclass
import re
from typing import List, Pattern


@dataclass(frozen=True)
class Rule:
    id: str
    pattern: Pattern[str]
    severity: str
    message: str
    suggestion: str


RULES: List[Rule] = [
    Rule(
        id="CUDA-001",
        pattern=re.compile(r"\.cuda\s*\("),
        severity="high",
        message="Direct device call ties tensor/model to a specific GPU backend.",
        suggestion=(
            "Route through a device selection helper and provide a CPU/other-backend fallback."
        ),
    ),
    Rule(
        id="CUDA-002",
        pattern=re.compile(r"\btorch\.cuda\b"),
        severity="high",
        message="Backend-specific GPU API usage may not be portable.",
        suggestion="Guard with backend capability checks or isolate behind an adapter.",
    ),
    Rule(
        id="CUDA-003",
        pattern=re.compile(r"""device\s*=\s*['"]cuda(?::\d+)?['"]"""),
        severity="high",
        message="Hard-coded CUDA device string.",
        suggestion="Use an environment/config-driven device string.",
    ),
    Rule(
        id="CUDA-004",
        pattern=re.compile(r"\bnvidia-smi\b"),
        severity="medium",
        message="Vendor-specific GPU CLI invocation.",
        suggestion="Replace with a backend-neutral device query or make it optional.",
    ),
    Rule(
        id="CUDA-005",
        pattern=re.compile(r"\bcudaMalloc\b|\bcudaMemcpy\b"),
        severity="high",
        message="CUDA runtime API call.",
        suggestion="Move behind a backend abstraction or document as unsupported.",
    ),
    Rule(
        id="CUDA-006",
        pattern=re.compile(r"\btorch\.backends\.cudnn\b"),
        severity="medium",
        message="cuDNN-specific configuration.",
        suggestion="Make optional and gate by backend.",
    ),
    Rule(
        id="CUDA-007",
        pattern=re.compile(r"""\.to\s*\(\s*['"]cuda(?::\d+)?['"]"""),
        severity="high",
        message="Direct tensor.to CUDA device transfer.",
        suggestion="Use a configurable device helper and allow CPU/other backends.",
    ),
    Rule(
        id="CUDA-008",
        pattern=re.compile(r"""torch\.device\s*\(\s*['"]cuda(?::\d+)?['"]"""),
        severity="high",
        message="Direct torch.device CUDA construction.",
        suggestion="Read the device string from configuration and validate supported backends.",
    ),
]
