"""Schema and trace-recorder behaviour."""

from why_that_way.state import (
    ArtifactRef,
    DecisionKind,
    FitVerdict,
    Prospect,
    content_hash,
)
from why_that_way.tracing import TraceRecorder


def test_prospect_defaults_are_honest():
    prospect = Prospect(name="Example Agency")
    assert prospect.fit_verdict is FitVerdict.UNDECIDED
    assert prospect.synthetic is False
    assert prospect.id.startswith("prospect_")


def test_artifact_ref_hashes_content():
    ref = ArtifactRef.of(kind="draft", content="hello", created_by="drafter")
    assert ref.content_hash == content_hash("hello")
    changed = ArtifactRef.of(kind="draft", content="hello!", created_by="drafter")
    assert changed.content_hash != ref.content_hash


def test_recorder_keeps_ledger_and_filters():
    recorder = TraceRecorder(run_id="run_test")
    trace = recorder.record(
        agent="researcher",
        kind=DecisionKind.FIT_VERDICT,
        decision="Rejected prospect: no public client work",
        prospect_id="prospect_1",
        sources=["https://example.invalid/about"],
    )
    recorder.record(
        agent="drafter",
        kind=DecisionKind.HOOK_SELECTION,
        decision="Chose hook: recent rebrand",
        prospect_id="prospect_2",
    )
    assert recorder.by_id(trace.id) is trace
    assert [t.id for t in recorder.for_prospect("prospect_1")] == [trace.id]
    assert recorder.by_id("trace_missing") is None
