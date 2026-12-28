"""Drafter agent.

Writes outreach drafts into the approval queue — nothing is auto-sent.
Chooses a hook per prospect (traced, with the rejected alternatives) and
attaches a source to every factual claim in the draft. Unsourced claims
are exactly what the reviewer, and the demo's staged silent edit, target.

TODO (January): draft generation + hook-selection and claim traces.
"""

from __future__ import annotations


def draft(recorder, prospects, research):
    """Stub: traced drafting lands in the January build."""
    raise NotImplementedError("Drafter node lands in the January build.")
