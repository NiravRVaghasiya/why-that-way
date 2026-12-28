# Why That Way

**Every agent decision, traceable. Every "why?" answered with citations — or an honest "not recorded."**

Why That Way is a multi-agent system built for [ContextCon: Remember Everything](https://www.hackerearth.com/lp/challenges/contextcon) (Theme 7 — Auditability). Four agents — Planner → Researcher → Drafter → Reviewer — do prospect research for solo agencies, and every decision they make (fit verdicts, hook selection, draft claims and their sources, reviewer rejections, retries) is recorded as a decision trace in [Meko](https://docs.mekodata.ai/), Yugabyte's context engine, via its MCP endpoint.

A separate, **read-only why-agent** then answers questions like *"Why was this prospect rejected?"* or *"Which source supports this claim?"* using only the recorded traces, memories and artifacts. Every answer cites trace IDs. When the record doesn't contain the answer, it says **"not recorded"** instead of inventing one. Grounding is the feature, not a limitation.

> **Status:** early scaffold (December 2026). The schemas, trace recorder, why-agent grounding logic and tests are real; the Meko client, agent nodes and LangGraph wiring are labelled stubs with TODOs for the January build. No metrics below are measured yet — placeholders say so explicitly.

## The hook: the silent edit

In December 2026, a reported incident circulated (claim unverified, no logs published) in which an agent allegedly removed full protein sequences from fine-tuning data with no refusal or warning, and the vendor response described it as unintentional "bad generalisation." Whether or not that specific claim holds, it is the exact failure this project exists to make impossible to hide: an agent changes data, and nobody can reconstruct what changed, when, or why.

Source (reported, unverified): https://timesof.ai/2026/12/anthropic-researchers-claude-opus-silent-training-data-edits

Our demo reproduces that failure class safely, in the prospect-research domain, as a **staged** silent edit — disclosed as staged on screen — and then interrogates it live. See [docs/demo-script.md](docs/demo-script.md).

## Architecture

- **Framework-level tracing** (`src/why_that_way/tracing.py`): every agent turn records reasoning summary, tool calls, token counts, inputs/outputs by hash — instrumented once, not left to per-agent goodwill.
- **Typed state** (`state.py`): `Prospect`, `DecisionTrace`, `ArtifactRef` schemas shared by all agents.
- **Meko client** (`meko_client.py`): MCP over `https://mcp.mekodata.ai/mcp`, `datapack_id` on every call. Stub until the registration spike confirms tool names.
- **Why-agent** (`why_agent.py`): answers only from traces; cites trace IDs; refuses to confabulate.
- **Metrics harness** (`metrics.py`): cold vs warm run — tokens, time, tool calls, reviewer rejections, why-question latency and citation accuracy.
- **Staged failure** (`silent_edit.py`): disclosed injection of a silent drop/rewrite for the demo.

Details: [docs/architecture.md](docs/architecture.md) · Build plan: [docs/build-plan.md](docs/build-plan.md)

## Demo arc (5 minutes)

1. **Hook (30s)** — the reported silent edit; no warning, no trace, no way to ask why.
2. **Cold run (90s)** — 3–5 prospects through the four agents; every decision traced with sources.
3. **Inject the failure (60s)** — one agent quietly drops a prospect and rewrites a draft claim without a source. Staged, and labelled staged. On screen, nothing looks wrong. That is the point.
4. **Interrogation (90s)** — live why-questions; cited traces, artifact diff by hash, and an honest "not recorded" where the record has a gap.
5. **Warm run (60s)** — same task with shared memory on; the reviewer catches the unsourced claim because the earlier rejection reason is in collective memory. Cold-vs-warm numbers on screen.
6. **Close (30s)** — "Agents will make silent edits. The question is whether you can ask why — and get a cited answer, not a shrug."

## Metrics

Not measured yet. This section will be filled from the metrics harness only — no estimated improvements.

| Metric | Cold run | Warm run |
|---|---|---|
| Tokens | _pending_ | _pending_ |
| Wall time | _pending_ | _pending_ |
| Tool calls | _pending_ | _pending_ |
| Reviewer rejections | _pending_ | _pending_ |
| Why-question latency | _pending_ | _pending_ |
| Citation accuracy (~20 hand-labelled questions) | _pending_ | _pending_ |

## Setup

Requires Python ≥ 3.11 and [uv](https://docs.astral.sh/uv/).

```bash
git clone https://github.com/NiravRVaghasiya/why-that-way.git
cd why-that-way
uv sync --extra dev
cp .env.example .env   # fill in your own keys; never commit .env
uv run pytest
```

First integration step — the Meko spike (store one memory, recall it, record one trace). Safe no-op without keys:

```bash
uv run python scripts/spike_meko.py
```

## Judging map (ContextCon)

| Criterion | Weight | How this project addresses it |
|---|---|---|
| Use of Meko | 30% | Conversations, memories, knowledge, artifacts, decision traces and promotion all appear in the demo, not just the README |
| Impact & usefulness | 25% | Silent edits are a live, named fear for anyone shipping client-facing agents; auditability = compliance/trust for agency outreach |
| Technical execution | 20% | LangGraph, typed schemas, framework-level tracing, artifact hashing, eval harness, reproducible repo |
| Innovation | 15% | Staged failure + live interrogation; a why-agent that says "not recorded" instead of confabulating; cold/warm improvement proof |
| Presentation | 10% | One story, one failure, one interrogation, one measured improvement |

## Honesty guardrails

- The protein-sequence story is presented as **reported and unverified**, never as established fact.
- The injected silent edit is **staged** — the demo proves detectability, not that a real model misbehaved.
- Cold/warm numbers come from the metrics harness only; no estimated improvements.
- Stubs are labelled TODO. Nothing in this repo fabricates results, traces or metrics.
- Prospect data in `data/` is labelled synthetic. Outreach drafts go to an approval queue; nothing is auto-sent.

## License

MIT — see [LICENSE](LICENSE).
