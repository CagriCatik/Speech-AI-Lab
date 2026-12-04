from dataclasses import dataclass, field

from kopru.domain.models import Agent, Decision, Plan, TaskState, TaskView


@dataclass
class FakeClock:
    time: float = 0.0

    def now(self) -> float:
        return self.time

    def advance(self, seconds: float) -> None:
        if seconds < 0:
            raise ValueError("Clock cannot go backwards")
        self.time += seconds

@dataclass
class FakeDirectory:
    agents: tuple[Agent, ...]

    async def discover(self) -> tuple[Agent, ...]:
        return self.agents

class RulePlanner:
    async def route(self, text: str, agents: tuple[Agent, ...]) -> Plan | None:
        matches = [(a, s) for a in agents for s in a.skills if s.lower() in text.lower()]
        if len(matches) != 1:
            return None
        a, s = matches[0]
        return Plan(a, s, text)

    async def summarize(self, text: str, language: str) -> str:
        return text[:300]

@dataclass
class FakeClient:
    actions: list[tuple[str, str]] = field(default_factory=list)
    count: int = 0

    async def send(self, plan: Plan) -> TaskView:
        self.count += 1
        task_id = str(self.count)
        self.actions.append(("send", task_id))
        return TaskView(task_id, plan.agent.name, TaskState.COMPLETED, "Demo: " + plan.message)

    async def reply(self, task: TaskView, text: str) -> TaskView:
        self.actions.append(("reply", text))
        return TaskView(task.id, task.agent, TaskState.COMPLETED, text)

    async def confirm(self, task: TaskView, confirmation_id: str, decision: Decision) -> TaskView:
        self.actions.append((confirmation_id, decision.value))
        return TaskView(task.id, task.agent, TaskState.COMPLETED, decision.value)

    async def cancel(self, task: TaskView) -> TaskView:
        self.actions.append(("cancel", task.id))
        return TaskView(task.id, task.agent, TaskState.CANCELED)

