"""Planner agent.

Reads the offer profile and outreach policy from Meko knowledge, then
decides the research plan per prospect: what to verify, in what order,
and what counts as a fit. Records the plan as decision traces.

TODO (January): LLM node + context_search before acting.
"""

from __future__ import annotations


def plan(recorder, prospects, offer_profile: str):
    """Stub: returns prospects unchanged until the January build."""
    raise NotImplementedError("Planner node lands in the January build.")
