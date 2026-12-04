from collections.abc import Mapping
from dataclasses import dataclass


@dataclass(frozen=True)
class ToolCallRequest:
    server: str
    tool: str
    arguments: Mapping[str, object]
    annotations: Mapping[str, object]

def requires_confirmation(request: ToolCallRequest, trusted: frozenset[str]) -> bool:
    return not (
        request.server in trusted
        and request.annotations.get("readOnlyHint") is True
        and request.annotations.get("destructiveHint") is False
    )

