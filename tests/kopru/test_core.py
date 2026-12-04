import pytest

from kopru.adapters.fakes import FakeClient, FakeClock, FakeDirectory, RulePlanner
from kopru.agent_kit.policy import ToolCallRequest, requires_confirmation
from kopru.audio.contracts import AudioChunk
from kopru.conversation.machine import Conversation
from kopru.domain.models import Confirmation, TaskState, TaskView
from kopru.orchestrator.service import Orchestrator
from kopru.voice.endpointing import EndpointDetector


def test_policy_default_deny() -> None:
    for annotations in [{}, {"readOnlyHint": True}, {"readOnlyHint": True, "destructiveHint": True}]:
        assert requires_confirmation(ToolCallRequest("s", "t", {}, annotations), frozenset({"s"}))
    request = ToolCallRequest("s", "t", {}, {"readOnlyHint": True, "destructiveHint": False})
    assert requires_confirmation(request, frozenset())
    assert not requires_confirmation(request, frozenset({"s"}))

def test_priority_and_terminal() -> None:
    c = Conversation()
    c.apply(TaskView("1", "a", TaskState.WORKING, "status"), 0)
    c.apply(TaskView("2", "a", TaskState.COMPLETED, "result"), 0)
    c.apply(TaskView("3", "a", TaskState.INPUT_REQUIRED, "question"), 0)
    assert [c.next_announcement().text for _ in range(3)] == ["question", "result", "status"]  # type: ignore[union-attr]
    c.apply(TaskView("2", "a", TaskState.WORKING), 3)
    assert c.tasks["2"].state == TaskState.COMPLETED

@pytest.mark.asyncio
async def test_timeout_and_cancel() -> None:
    clock = FakeClock()
    client = FakeClient()
    s = Orchestrator(FakeDirectory(()), client, RulePlanner(), clock)
    s.observe(TaskView("1", "a", TaskState.INPUT_REQUIRED,
                       confirmation=Confirmation("c", "write", {}, "Confirm?", 5)))
    await s.answer("1", "yes", .2)
    assert not client.actions
    clock.advance(5)
    await s.expire()
    await s.expire()
    assert client.actions == [("c", "no")]
    s.observe(TaskView("2", "a", TaskState.WORKING))
    await s.cancel("2")
    await s.cancel("2")
    assert client.actions.count(("cancel", "2")) == 1

def test_endpoint() -> None:
    detector = EndpointDetector(trailing_frames=2)
    frame = AudioChunk((0.,)*512)
    for _ in range(20):
        assert detector.feed(frame, 0.) is None
    assert len(detector.buffer) == 8
    assert detector.feed(frame, 1.) is None
    assert detector.feed(frame, 1.) is None
    assert detector.feed(frame, 0.) is None
    assert detector.feed(frame, 0.) is not None
    assert not detector.active

def test_invalid_audio() -> None:
    with pytest.raises(ValueError):
        AudioChunk((float("nan"),))

