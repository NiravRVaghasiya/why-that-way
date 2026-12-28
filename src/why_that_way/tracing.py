"""Framework-level trace recorder.

Trace completeness is instrumented here, once, instead of relying on each
agent remembering to log. Agents call `record(...)` (or the graph wrapper
does it for them); the recorder keeps an in-memory ledger for the run and,
when a Meko client is configured, mirrors each trace to the datapack.

The in-memory ledger is also what the why-agent reads in local/test mode,
so grounding behaviour is testable without network access.
"""

from __future__ import annotations

from .state import DecisionKind, DecisionTrace


class TraceRecorder:
    def __init__(self, run_id: str, meko_client=None) -> None:
        self.run_id = run_id
        self.meko_client = meko_client
        self.traces: list[DecisionTrace] = []

    def record(
        self,
        *,
        agent: str,
        kind: DecisionKind,
        decision: str,
        reasoning_summary: str = "",
        prospect_id: str | None = None,
        sources: list[str] | None = None,
        artifact_refs: list[str] | None = None,
        tool_calls: list[str] | None = None,
        tokens: int | None = None,
    ) -> DecisionTrace:
        trace = DecisionTrace(
            run_id=self.run_id,
            agent=agent,
            kind=kind,
            decision=decision,
            reasoning_summary=reasoning_summary,
            prospect_id=prospect_id,
            sources=sources or [],
            artifact_refs=artifact_refs or [],
            tool_calls=tool_calls or [],
            tokens=tokens,
        )
        self.traces.append(trace)
        # TODO (January): when meko_client is configured, await
        # meko_client.record_trace(trace) and store the returned id.
        # Local ledger remains the fallback so a Meko outage never
        # silently loses the record — it surfaces as a gap instead.
        return trace

    def for_prospect(self, prospect_id: str) -> list[DecisionTrace]:
        return [t for t in self.traces if t.prospect_id == prospect_id]

    def by_id(self, trace_id: str) -> DecisionTrace | None:
        for trace in self.traces:
            if trace.id == trace_id:
                return trace
        return None
