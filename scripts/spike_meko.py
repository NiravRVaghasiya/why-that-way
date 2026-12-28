#!/usr/bin/env python3
"""Meko spike: prove store / recall / trace before building on it.

Checklist (run after HackerEarth + Meko registration):
  1. Connect to the Meko MCP endpoint with datapack_id.
  2. Store one memory, recall it via context search.
  3. Record one decision trace, read it back.
  4. Save one artifact by hash, diff it against a modified version.
  5. Promote one learning to collective memory.

Safe no-op without credentials: prints what is missing and exits 0.
It never fabricates a successful spike.
"""

from __future__ import annotations

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))

from why_that_way.config import Settings  # noqa: E402
from why_that_way.meko_client import MekoClient  # noqa: E402

CHECKLIST = [
    "connect to Meko MCP endpoint with datapack_id",
    "store one memory and recall it via context search",
    "record one decision trace and read it back",
    "save one artifact by hash and diff a modified version",
    "promote one learning to collective memory",
]


def main() -> int:
    settings = Settings.from_env()
    client = MekoClient(settings)
    print(f"Meko MCP URL: {settings.meko_mcp_url}")
    if not client.configured:
        print("MEKO_API_KEY / MEKO_DATAPACK_ID not set — spike not run.")
        print("Register for ContextCon, create a datapack, fill .env, rerun.")
        print("\nSpike checklist:")
        for step in CHECKLIST:
            print(f"  [ ] {step}")
        return 0
    # TODO (January): implement the five steps against the real MCP tools
    # once tool names are confirmed from https://docs.mekodata.ai/.
    print("Credentials present, but MCP transport is still a stub.")
    print("Implement MekoClient methods, then wire the checklist here.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
