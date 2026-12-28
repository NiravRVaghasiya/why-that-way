"""Typed schemas shared by all agents.

These are the contracts the whole system traces against: a Prospect being
researched, an ArtifactRef pointing at versioned content by hash, and a
DecisionTrace recording one agent decision with its evidence.
"""

from __future__ import annotations

import hashlib
import uuid
from datetime import datetime, timezone
from enum import Enum

from pydantic import BaseModel, Field


def _new_id(prefix: str) -> str:
    return f"{prefix}_{uuid.uuid4().hex[:12]}"


def _now() -> datetime:
    return datetime.now(timezone.utc)


def content_hash(text: str) -> str:
    """SHA-256 of artifact content; the identity used for diffs."""
    return hashlib.sha256(text.encode("utf-8")).hexdigest()


class FitVerdict(str, Enum):
    ACCEPT = "accept"
    REJECT = "reject"
    UNDECIDED = "undecided"


class Prospect(BaseModel):
    """One prospect under research. `synthetic` must stay honest."""

    id: str = Field(default_factory=lambda: _new_id("prospect"))
    name: str
    website: str | None = None
    industry: str | None = None
    notes: str = ""
    synthetic: bool = False
    fit_verdict: FitVerdict = FitVerdict.UNDECIDED
    fit_reason: str | None = None


class ArtifactRef(BaseModel):
    """Reference to versioned content (draft, report) stored by hash."""

    id: str = Field(default_factory=lambda: _new_id("artifact"))
    kind: str
    content_hash: str
    prospect_id: str | None = None
    created_by: str
    created_at: datetime = Field(default_factory=_now)
    supersedes: str | None = None

    @classmethod
    def of(cls, *, kind: str, content: str, created_by: str,
           prospect_id: str | None = None,
           supersedes: str | None = None) -> "ArtifactRef":
        return cls(
            kind=kind,
            content_hash=content_hash(content),
            created_by=created_by,
            prospect_id=prospect_id,
            supersedes=supersedes,
        )


class DecisionKind(str, Enum):
    FIT_VERDICT = "fit_verdict"
    HOOK_SELECTION = "hook_selection"
    DRAFT_CLAIM = "draft_claim"
    REVIEWER_REJECTION = "reviewer_rejection"
    RETRY = "retry"
    MEMORY_PROMOTION = "memory_promotion"
    OTHER = "other"


class DecisionTrace(BaseModel):
    """One recorded agent decision — the unit the why-agent cites."""

    id: str = Field(default_factory=lambda: _new_id("trace"))
    run_id: str
    agent: str
    kind: DecisionKind
    decision: str
    reasoning_summary: str = ""
    prospect_id: str | None = None
    sources: list[str] = Field(default_factory=list)
    artifact_refs: list[str] = Field(default_factory=list)
    tool_calls: list[str] = Field(default_factory=list)
    tokens: int | None = None
    created_at: datetime = Field(default_factory=_now)
