from kopru.conversation.machine import Conversation, parse_decision
from kopru.domain.models import Decision, TaskState, TaskView
from kopru.domain.ports import AgentClient, AgentDirectory, Clock, Planner


class Orchestrator:
    def __init__(self, directory: AgentDirectory, client: AgentClient,
                 planner: Planner, clock: Clock, language: str = "en") -> None:
        self.directory = directory
        self.client = client
        self.planner = planner
        self.clock = clock
        self.language = language
        self.conversation = Conversation()
        self.resolved: set[tuple[str, str]] = set()

    def observe(self, task: TaskView) -> None:
        self.conversation.apply(task, self.clock.now())

    async def submit(self, text: str) -> None:
        if not text.strip():
            self.conversation.announce("", "No speech recognized.", 0)
            return
        try:
            plan = await self.planner.route(text, await self.directory.discover())
            if plan is None:
                self.conversation.announce("", "Which agent or task do you mean?", 0)
                return
            self.observe(await self.client.send(plan))
        except (OSError, TimeoutError):
            self.conversation.announce("", "Agent unavailable.", 1)

    async def decide(self, task: TaskView, decision: Decision) -> None:
        confirmation = task.confirmation
        if confirmation is None or task.state != TaskState.INPUT_REQUIRED:
            return
        key = (task.id, confirmation.id)
        if key in self.resolved or self.conversation.tasks.get(task.id) != task:
            return
        if self.clock.now() >= confirmation.expires_at:
            decision = Decision.NO
        self.resolved.add(key)
        try:
            self.observe(await self.client.confirm(task, confirmation.id, decision))
        except (OSError, TimeoutError):
            self.conversation.announce(task.id, "Confirmation delivery uncertain.", 0)

    async def answer(self, task_id: str, text: str, confidence: float = 0.0) -> None:
        task = self.conversation.tasks[task_id]
        if task.state != TaskState.INPUT_REQUIRED:
            return
        if task.confirmation:
            if self.clock.now() >= task.confirmation.expires_at:
                await self.decide(task, Decision.NO)
                return
            decision = parse_decision(text, confidence, self.language)
            if decision is None:
                self.conversation.announce(task.id, "Please confirm explicitly.", 0)
            else:
                await self.decide(task, decision)
        else:
            self.observe(await self.client.reply(task, text))

    async def expire(self) -> None:
        for task in self.conversation.expired(self.clock.now()):
            await self.decide(task, Decision.NO)

    async def cancel(self, task_id: str) -> None:
        if self.conversation.request_cancel(task_id):
            self.observe(await self.client.cancel(self.conversation.tasks[task_id]))

