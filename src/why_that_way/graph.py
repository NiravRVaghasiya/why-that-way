"""LangGraph wiring for Planner -> Researcher -> Drafter -> Reviewer.

TODO (January build, 5–11 Jan):
  - Define the shared graph state (prospects, drafts, verdicts, run_id).
  - Wrap every node with the TraceRecorder so tracing is framework-level.
  - Add the reviewer-rejection retry edge back to the Drafter, capped.
  - Human approval queue as the terminal node; nothing auto-sends.

LangGraph is imported lazily inside build_graph() so the rest of the
package (schemas, why-agent, tests) works without the full stack.
"""

from __future__ import annotations


def build_graph(recorder=None):
    """Build and compile the agent graph. Stub until the January build."""
    try:
        from langgraph.graph import END, StateGraph  # noqa: F401
    except ImportError as exc:
        raise RuntimeError(
            "langgraph is not installed; run `uv sync` first."
        ) from exc
    raise NotImplementedError(
        "Graph wiring lands in the January build (see docs/build-plan.md). "
        "Agent node stubs live in why_that_way.agents."
    )
