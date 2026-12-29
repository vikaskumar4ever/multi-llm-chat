from dataclasses import dataclass
from typing import Protocol


@dataclass(frozen=True)
class Message:
    role: str  # "user" ya "assistant"
    content: str


class ChatModel(Protocol):
    """Har AI provider ko bas yeh ek method dena hai."""

    def reply(self, history: list[Message]) -> str: ...
