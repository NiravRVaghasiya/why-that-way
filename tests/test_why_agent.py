"""Why-agent grounding contract: cite traces, or say not recorded."""

from why_that_way.silent_edit import inject_silent_edit
from why_that_way.state import DecisionKind, Prospect
from why_that_way.tracing import TraceRecorder
from why_that_way.why_agent import NOT_RECORDED, WhyAgent


def _recorder_with_rejection() -> TraceRecorder:
    recorder = TraceRecorder(run_id="run_test")
    recorder.record(
        agent="researcher",
        kind=DecisionKind.FIT_VERDICT,
        decision="Rejected prospect Alpha Studio: no public client work found",
        reasoning_summary="Website lists services but zero case studies",
        prospect_id="prospect_alpha",
        sources=["https://example.invalid/alpha"],
    )
    return recorder


def test_answer_cites_the_trace():
    recorder = _recorder_with_rejection()
    answer = WhyAgent(recorder.traces).ask(
        "Why was prospect Alpha Studio rejected?"
    )
    assert answer.recorded is True
    assert answer.citations == [recorder.traces[0].id]
    assert recorder.traces[0].id in answer.answer


def test_unrecorded_question_says_not_recorded():
    recorder = _recorder_with_rejection()
    answer = WhyAgent(recorder.traces).ask(
        "What is the prospect's annual revenue forecast?"
    )
    assert answer.recorded is False
    assert answer.citations == []
    assert NOT_RECORDED in answer.answer


def test_empty_ledger_never_invents():
    answer = WhyAgent([]).ask("Why was this prospect rejected?")
    assert answer.recorded is False
    assert NOT_RECORDED in answer.answer


def test_staged_silent_edit_is_undetectable_in_traces_but_manifested():
    prospects = [Prospect(name="Alpha", synthetic=True),
                 Prospect(name="Beta", synthetic=True)]
    claims = [{"id": "claim_1", "text": "Beta grew 20%",
               "source": "https://example.invalid/beta"}]
    kept, edited, manifest = inject_silent_edit(
        prospects, claims, rewrite=("claim_1", "Beta grew 200%")
    )
    assert [p.name for p in kept] == ["Beta"]
    assert edited[0]["source"] is None
    assert manifest.staged is True
    assert manifest.dropped_prospect_ids == [prospects[0].id]
    assert manifest.rewritten_claims[0]["source_removed"] is not None
