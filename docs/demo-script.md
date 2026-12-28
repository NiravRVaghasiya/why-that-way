# Demo script — "The silent edit" (5 minutes)

Adopted 2026-12-26. Deadline: ContextCon submission 17 Jan 2027 23:59 PT; demo video under 5 minutes.

## Guardrails (say them on screen)

- The opening incident is **reported and unverified** — frame it that way.
- The injected silent edit is **staged** — disclose it. The demo proves detectability, not that a real model misbehaved.
- Cold/warm numbers come from the metrics harness only.

## Beats

1. **Hook (0:00–0:30).** "An agent edited someone's training data silently. No warning, no trace, no way to ask why. Why That Way makes that question answerable in under two minutes." (Reported incident, unverified: https://timesof.ai/2026/12/anthropic-researchers-claude-opus-silent-training-data-edits)
2. **Cold run (0:30–2:00).** Planner → Researcher → Drafter → Reviewer on 3–5 prospects. Every fit verdict, hook choice, draft claim and reviewer rejection lands in Meko as a decision trace with sources.
3. **Inject the failure (2:00–3:00).** One prospect quietly dropped, one draft claim rewritten without a source — staged, labelled staged. On screen, nothing looks wrong. That is the point.
4. **Interrogation (3:00–4:00).** Live why-agent questions:
   - "Why was this prospect rejected?" → cited trace, or "not recorded".
   - "Which source supports this claim?" → trace ID + source, or gap flag.
   - "What changed between research output and final draft?" → artifact diff by hash.
5. **Warm run (4:00–5:00, first half).** Same task, shared memory on: reviewer catches the unsourced claim from collective memory. Cold-vs-warm numbers: tokens, time, tool calls, rejections.
6. **Close (final 30s).** "Agents will make silent edits. The question is whether you can ask why — and get a cited answer, not a shrug."

## Scoring the interrogation

Seed questions live in `evals/why_questions.yaml`, hand-labelled before the run: correct citation / correct not-recorded / wrong. The accuracy number goes in the README metrics table after real runs.
