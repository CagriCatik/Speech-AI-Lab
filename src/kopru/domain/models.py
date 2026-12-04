from dataclasses import dataclass, field
from enum import StrEnum


class TaskState(StrEnum):
    WORKING = "working"
    INPUT_REQUIRED = "input-required"
    AUTH_REQUIRED = "auth-required"
    COMPLETED = "completed"
    FAILED = "failed"
    CANCELED = "canceled"
    REJECTED = "rejected"

class Decision(StrEnum):
    YES = "yes"
    NO = "no"
    CHANGE = "change"

class ConversationState(StrEnum):
    IDLE = "idle"
    LISTENING = "listening"
    UNDERSTANDING = "understanding"
    DELEGATING = "delegating"
    SPEAKING = "speaking"
    AWAITING_ANSWER = "awaiting_answer"
    AWAITING_CONFIRMATION = "awaiting_confirmation"
    AWAITING_AUTH = "awaiting_auth"
    DONE = "done"
    FAILED = "failed"
    CANCELLED = "cancelled"

class ErrorCode(StrEnum):
    NO_SPEECH = "no_speech"
    RECOGNITION_ERROR = "recognition_error"
    NO_AGENT = "no_agent"
    AGENT_UNREACHABLE = "agent_unreachable"
    TASK_FAILED = "task_failed"
    TASK_REJECTED = "task_rejected"
    CONFIRMATION_TIMEOUT = "confirmation_timeout"
    SYNTHESIS_ERROR = "synthesis_error"
    CANCELLED = "cancelled"

@dataclass(frozen=True)
class Confirmation:
    id: str
    tool: str
    arguments: dict[str, object]
    prompt: str
    expires_at: float

@dataclass(frozen=True)
class Agent:
    name: str
    url: str
    skills: tuple[str, ...]

@dataclass(frozen=True)
class TaskView:
    id: str
    agent: str
    state: TaskState
    message: str = ""
    artifacts: tuple[str, ...] = ()
    confirmation: Confirmation | None = None

@dataclass(frozen=True)
class Turn:
    id: str
    speaker: str
    text: str
    state: ConversationState
    timestamp: float

@dataclass(frozen=True)
class Plan:
    agent: Agent
    skill: str
    message: str

@dataclass(frozen=True)
class DomainPack:
    name: str
    language: str
    agents: tuple[Agent, ...]
    trusted_servers: frozenset[str] = field(default_factory=frozenset)
    vocabulary: tuple[str, ...] = ()

