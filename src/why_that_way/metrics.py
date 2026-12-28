"""Cold vs warm metrics harness.

A cold run starts with an empty datapack; a warm run reuses shared memory
from earlier runs. The harness compares tokens, wall time, tool calls and
reviewer rejections, plus why-question latency and citation accuracy on
the hand-labelled set in evals/why_questions.yaml.

Numbers in the README come from this harness only. Until it runs against
real runs, every metric is explicitly None — never estimated.
"""

from __future__ import annotations

import time
from dataclasses import dataclass, field

from .state import DecisionKind, DecisionTrace


@dataclass
class RunMetrics:
    run_id: str
    warm: bool
    tokens: int | None = None
    wall_seconds: float | None = None
    tool_calls: int | None = None
    reviewer_rejections: int | None = None
    why_latency_seconds: float | None = None
    citation_accuracy: float | None = None
    notes: list[str] = field(default_factory=list)

    @classmethod
    def from_traces(
        cls, run_id: str, traces: list[DecisionTrace], *, warm: bool,
        wall_seconds: float | None = None,
    ) -> "RunMetrics":
        run_traces = [t for t in traces if t.run_id == run_id]
        token_values = [t.tokens for t in run_traces if t.tokens is not None]
        return cls(
            run_id=run_id,
            warm=warm,
            tokens=sum(token_values) if token_values else None,
            wall_seconds=wall_seconds,
            tool_calls=sum(len(t.tool_calls) for t in run_traces),
            reviewer_rejections=sum(
                1 for t in run_traces
                if t.kind is DecisionKind.REVIEWER_REJECTION
            ),
        )


def compare(cold: RunMetrics, warm: RunMetrics) -> dict[str, dict]:
    """Side-by-side deltas; missing values stay missing, never invented."""
    fields = [
        "tokens", "wall_seconds", "tool_calls", "reviewer_rejections",
        "why_latency_seconds", "citation_accuracy",
    ]
    result: dict[str, dict] = {}
    for name in fields:
        cold_value = getattr(cold, name)
        warm_value = getattr(warm, name)
        delta = (
            warm_value - cold_value
            if cold_value is not None and warm_value is not None
            else None
        )
        result[name] = {"cold": cold_value, "warm": warm_value, "delta": delta}
    return result


class Timer:
    """Context manager measuring wall time for a run."""

    def __enter__(self) -> "Timer":
        self.start = time.perf_counter()
        self.elapsed: float | None = None
        return self

    def __exit__(self, *exc) -> None:
        self.elapsed = time.perf_counter() - self.start
