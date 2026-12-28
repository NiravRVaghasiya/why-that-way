"""Read-only why-agent.

Answers "why did the agent do that?" strictly from recorded decision
traces. Every answer cites trace IDs; when no trace supports an answer,
it returns an explicit not-recorded result instead of inventing one.

This scaffold implementation is deterministic keyword/entity matching over
the trace ledger — enough to test the grounding contract. TODO (January):
replace/augment matching with Meko context_search + an LLM constrained to
cite retrieved trace IDs, keeping the same not-recorded contract and the
same eval set (evals/why_questions.yaml).
"""

from __future__ import annotations

import re
from dataclasses import dataclass, field

from .state import DecisionTrace

NOT_RECORDED = "not recorded"

_STOPWORDS = {
    "why", "what", "which", "who", "when", "where", "how", "was", "were",
    "did", "does", "the", "this", "that", "and", "for", "with", "from",
    "between", "about", "into", "agent", "agents",
    "prospect", "prospects", "decision", "recorded", "run",
}


@dataclass
class WhyAnswer:
    question: str
    answer: str
    citations: list[str] = field(default_factory=list)
    recorded: bool = True


def _keywords(text: str) -> set[str]:
    words = re.findall(r"[a-z0-9]+", text.lower())
    return {w for w in words if len(w) > 2 and w not in _STOPWORDS}


class WhyAgent:
    """Read-only: holds traces, never writes. There is no write path."""

    def __init__(self, traces: list[DecisionTrace]) -> None:
        self._traces = list(traces)

    def ask(self, question: str) -> WhyAnswer:
        keys = _keywords(question)
        scored: list[tuple[int, DecisionTrace]] = []
        for trace in self._traces:
            haystack = " ".join([
                trace.agent,
                trace.kind.value.replace("_", " "),
                trace.decision,
                trace.reasoning_summary,
                trace.prospect_id or "",
                " ".join(trace.sources),
            ])
            overlap = len(keys & _keywords(haystack))
            if overlap:
                scored.append((overlap, trace))

        if not scored:
            return WhyAnswer(
                question=question,
                answer=(
                    f"{NOT_RECORDED}: no decision trace in this run "
                    "supports an answer to that question."
                ),
                citations=[],
                recorded=False,
            )

        scored.sort(key=lambda pair: pair[0], reverse=True)
        top = [trace for _, trace in scored[:3]]
        lines = []
        for trace in top:
            line = f"[{trace.id}] {trace.agent}: {trace.decision}"
            if trace.reasoning_summary:
                line += f" — {trace.reasoning_summary}"
            if trace.sources:
                line += f" (sources: {', '.join(trace.sources)})"
            lines.append(line)
        return WhyAnswer(
            question=question,
            answer="\n".join(lines),
            citations=[t.id for t in top],
            recorded=True,
        )
