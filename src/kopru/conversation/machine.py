import heapq
from dataclasses import dataclass, field

from kopru.domain.models import ConversationState, Decision, TaskState, TaskView

TERMINAL = frozenset({TaskState.COMPLETED, TaskState.FAILED, TaskState.CANCELED, TaskState.REJECTED})

@dataclass(order=True, frozen=True)
class Announcement:
    priority: int
    sequence: int
    task_id: str = field(compare=False)
    text: str = field(compare=False)

@dataclass
class Conversation:
    state: ConversationState = ConversationState.IDLE
    tasks: dict[str, TaskView] = field(default_factory=dict)
    queue: list[Announcement] = field(default_factory=list)
    last_status: dict[str, float] = field(default_factory=dict)
    cancellation_requested: set[str] = field(default_factory=set)
    sequence: int = 0
    status_interval: float = 10.0

    def announce(self, task_id: str, text: str, priority: int) -> None:
        self.sequence += 1
        heapq.heappush(self.queue, Announcement(priority, self.sequence, task_id, text))

    def apply(self, task: TaskView, now: float) -> None:
        old = self.tasks.get(task.id)
        if old is not None and (old.state in TERMINAL or old == task):
            return
        self.tasks[task.id] = task
        if task.state != TaskState.WORKING:
            self.queue = [a for a in self.queue if a.task_id != task.id]
            heapq.heapify(self.queue)
        if task.state == TaskState.WORKING:
            self.state = ConversationState.DELEGATING
            if now - self.last_status.get(task.id, float("-inf")) >= self.status_interval:
                self.last_status[task.id] = now
                self.announce(task.id, task.message or "Working.", 2)
        elif task.state == TaskState.INPUT_REQUIRED:
            self.state = (ConversationState.AWAITING_CONFIRMATION if task.confirmation
                          else ConversationState.AWAITING_ANSWER)
            self.announce(task.id, task.confirmation.prompt if task.confirmation
                          else task.message, 0)
        elif task.state == TaskState.AUTH_REQUIRED:
            self.state = ConversationState.AWAITING_AUTH
            self.announce(task.id, "Authentication required in the companion view.", 0)
        elif task.state == TaskState.COMPLETED:
            self.state = ConversationState.DONE
            self.announce(task.id, task.message or "Completed.", 1)
        elif task.state == TaskState.CANCELED:
            self.state = ConversationState.CANCELLED
            self.announce(task.id, "Cancelled.", 1)
        else:
            self.state = ConversationState.FAILED
            self.announce(task.id, "Agent could not complete the task.", 1)

    def next_announcement(self) -> Announcement | None:
        return heapq.heappop(self.queue) if self.queue else None

    def request_cancel(self, task_id: str) -> bool:
        task = self.tasks.get(task_id)
        if task is None or task.state in TERMINAL or task_id in self.cancellation_requested:
            return False
        self.cancellation_requested.add(task_id)
        return True

    def expired(self, now: float) -> tuple[TaskView, ...]:
        return tuple(t for t in self.tasks.values()
                     if t.state == TaskState.INPUT_REQUIRED and t.confirmation is not None
                     and now >= t.confirmation.expires_at)

def parse_decision(text: str, confidence: float, language: str) -> Decision | None:
    if not .9 <= confidence <= 1:
        return None
    words = {
        "de": {"ja": Decision.YES, "nein": Decision.NO, "ändern": Decision.CHANGE},
        "en": {"yes": Decision.YES, "no": Decision.NO, "change": Decision.CHANGE},
        "tr": {"evet": Decision.YES, "hayır": Decision.NO, "değiştir": Decision.CHANGE},
    }
    return words.get(language, {}).get(text.strip().lower().rstrip(".!?"))

