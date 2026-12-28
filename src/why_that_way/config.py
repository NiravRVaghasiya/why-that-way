"""Runtime configuration, loaded from environment variables.

Secrets come from the environment (see .env.example) and are never stored
in the repo. Missing Meko credentials put the client in explicit stub mode
rather than failing silently.
"""

from __future__ import annotations

import os
from dataclasses import dataclass

DEFAULT_MEKO_MCP_URL = "https://mcp.mekodata.ai/mcp"


@dataclass(frozen=True)
class Settings:
    meko_mcp_url: str = DEFAULT_MEKO_MCP_URL
    meko_api_key: str | None = None
    meko_datapack_id: str | None = None
    llm_model: str | None = None

    @property
    def meko_configured(self) -> bool:
        """True only when both Meko credentials are present."""
        return bool(self.meko_api_key and self.meko_datapack_id)

    @classmethod
    def from_env(cls) -> "Settings":
        return cls(
            meko_mcp_url=os.environ.get("MEKO_MCP_URL", DEFAULT_MEKO_MCP_URL),
            meko_api_key=os.environ.get("MEKO_API_KEY") or None,
            meko_datapack_id=os.environ.get("MEKO_DATAPACK_ID") or None,
            llm_model=os.environ.get("LLM_MODEL") or None,
        )
