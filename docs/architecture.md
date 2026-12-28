# Architecture — Why That Way

## Principle

Trace completeness is a framework property, not per-agent goodwill. Every agent turn passes through one recorder; every artifact is addressed by content hash; the why-agent can only read. If a change bypasses tracing, the system says "not recorded" — the gap itself is the finding.

## Components

| Component | File | Role |
|---|---|---|
| Schemas | `src/why_that_way/state.py` | `Prospect`, `ArtifactRef`, `DecisionTrace` typed contracts |
| Trace recorder | `src/why_that_way/tracing.py` | Single ledger for all decisions; mirrors to Meko when configured |
| Meko client | `src/why_that_way/meko_client.py` | MCP transport to the datapack (stub until spike) |
| Agents | `src/why_that_way/agents/` | Planner, Researcher, Drafter, Reviewer nodes (stubs) |
| Graph | `src/why_that_way/graph.py` | LangGraph wiring, retry edge, approval queue (stub) |
| Why-agent | `src/why_that_way/why_agent.py` | Read-only cited answers / not-recorded |
| Metrics | `src/why_that_way/metrics.py` | Cold vs warm harness |
| Silent edit | `src/why_that_way/silent_edit.py` | Disclosed staged failure injection |

## Data flow

1. **Before acting**, each agent runs `context_search` on the datapack (offer profile, outreach policy, past approved drafts, prior learnings).
2. **While acting**, the recorder captures fit verdicts, hook selection (including rejected alternatives), draft claims with sources, reviewer rejections and retries — each as a `DecisionTrace` with tool calls and token counts.
3. **Artifacts** (research reports, drafts) are saved by SHA-256 hash with `supersedes` links, so "what changed between versions?" is a diff, not a guess.
4. **Learnings** (e.g. a reviewer rejection reason) start as private memories and are promoted to collective memory; the promotion itself is traced. That promotion is the governance story and the warm-run win.
5. **Approval queue** is terminal. Nothing is auto-sent to prospects.

## Meko usage (the 30% criterion)

- Conversations: agent turns saved per run.
- Memories: facts/decisions extracted per prospect; learnings promoted.
- Knowledge: offer profile, outreach policy, approved-draft examples.
- Artifacts: versioned drafts/reports by hash.
- Decision traces: every verdict, hook, claim, rejection, retry.
- Sharing: same datapack readable from another MCP client (e.g. Claude Code) to show cross-client context.

Endpoint: `https://mcp.mekodata.ai/mcp`, `datapack_id` on every call. Fallback if Cloud access stalls: local open-source meko binary (github.com/yugabyte/meko, Apache 2.0). Spike both, prefer Cloud.

## Grounding contract (why-agent)

- Answers cite trace IDs. No citation, no claim.
- Absent evidence → explicit "not recorded", scored as correct in evals.
- Read-only by construction: the why-agent holds traces, exposes no write path.

## Risks

- Meko Cloud access/credits latency → spike first, local binary fallback.
- Trace gaps → framework-level recorder; gaps surface as not-recorded.
- January schedule clash → scope freeze 11 Jan; cut agents/UI before trace quality or metrics.
