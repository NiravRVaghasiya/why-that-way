"""The four prospect-research agents.

Each agent is a LangGraph node in the January build. Every node receives
the shared TraceRecorder and must record its decisions through it —
fit verdicts, hook selection, draft claims with sources, reviewer
rejections — so the why-agent can cite them later.
"""
