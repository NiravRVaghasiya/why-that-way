"""Meko MCP client.

Meko is the context layer: one governed datapack per project holding
conversations, memories, knowledge, versioned artifacts and decision
traces, reached through a single MCP endpoint with `datapack_id` on
every call.

TODO (January spike, after HackerEarth/Meko registration):
  1. Confirm exact MCP tool names against https://docs.mekodata.ai/
     (context search, memory save/recall, artifact save, trace record,
     promotion to collective memory).
  2. Implement JSON-RPC transport over httpx with auth header.
  3. Map DecisionTrace / ArtifactRef payloads to the trace/artifact tools.
Until then every method raises NotImplementedError with a clear message,
and `configured` reports whether credentials exist at all. Nothing here
pretends a write succeeded.
"""

from __future__ import annotations

from .config import Settings
from .state import ArtifactRef, DecisionTrace

_TODO = (
    "Meko MCP transport not implemented yet — confirm tool names in the "
    "registration spike (scripts/spike_meko.py), then implement here."
)


class MekoClient:
    def __init__(self, settings: Settings | None = None) -> None:
        self.settings = settings or Settings.from_env()

    @property
    def configured(self) -> bool:
        return self.settings.meko_configured

    def _require(self) -> None:
        if not self.configured:
            raise RuntimeError(
                "Meko is not configured: set MEKO_API_KEY and "
                "MEKO_DATAPACK_ID (see .env.example)."
            )

    async def context_search(self, query: str) -> list[dict]:
        """Search datapack context before an agent acts. TODO: spike."""
        self._require()
        raise NotImplementedError(_TODO)

    async def save_memory(self, text: str, *, shared: bool = False) -> str:
        """Save a fact/decision memory; shared=True promotes to collective."""
        self._require()
        raise NotImplementedError(_TODO)

    async def record_trace(self, trace: DecisionTrace) -> str:
        """Persist one decision trace; returns the Meko trace id."""
        self._require()
        raise NotImplementedError(_TODO)

    async def save_artifact(self, ref: ArtifactRef, content: str) -> str:
        """Persist versioned artifact content addressed by its hash."""
        self._require()
        raise NotImplementedError(_TODO)
