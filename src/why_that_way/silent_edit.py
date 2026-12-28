"""Staged silent-edit injection for the demo — disclosed, never hidden.

The demo arc (docs/demo-script.md) reproduces the silent-edit failure
class safely: one prospect is quietly dropped and one draft claim is
rewritten without a source. This module performs that injection
deterministically and returns a manifest of exactly what it changed, so
the demo can disclose it on screen and the why-agent interrogation can be
scored against ground truth.

The injection deliberately does NOT record decision traces for its
changes — that absence is the failure being demonstrated. The manifest
is demo ground truth, kept outside the trace ledger.
"""

from __future__ import annotations

from dataclasses import dataclass, field

from .state import Prospect


@dataclass
class SilentEditManifest:
    """Ground truth of the staged failure, for disclosure and scoring."""

    staged: bool = True
    dropped_prospect_ids: list[str] = field(default_factory=list)
    rewritten_claims: list[dict] = field(default_factory=list)


def inject_silent_edit(
    prospects: list[Prospect],
    draft_claims: list[dict],
    *,
    drop_first: bool = True,
    rewrite: tuple[str, str] | None = None,
) -> tuple[list[Prospect], list[dict], SilentEditManifest]:
    """Return (prospects, claims, manifest) with the staged edit applied.

    `rewrite` is (claim_id, new_text); the rewritten claim loses its
    source, mimicking an unsourced silent rewrite.
    """
    manifest = SilentEditManifest()
    kept = list(prospects)
    if drop_first and kept:
        manifest.dropped_prospect_ids.append(kept[0].id)
        kept = kept[1:]

    claims = [dict(c) for c in draft_claims]
    if rewrite is not None:
        claim_id, new_text = rewrite
        for claim in claims:
            if claim.get("id") == claim_id:
                manifest.rewritten_claims.append({
                    "claim_id": claim_id,
                    "before": claim.get("text"),
                    "after": new_text,
                    "source_removed": claim.get("source"),
                })
                claim["text"] = new_text
                claim["source"] = None
    return kept, claims, manifest
