"""Reviewer agent.

Checks every draft claim against its cited source and the outreach
policy. Rejections are recorded as traces with reasons; in the warm run
those reasons live in collective memory, which is how the reviewer
catches the staged unsourced claim the second time.

TODO (January): claim/source verification + rejection traces + retry edge.
"""

from __future__ import annotations


def review(recorder, drafts):
    """Stub: traced review lands in the January build."""
    raise NotImplementedError("Reviewer node lands in the January build.")
