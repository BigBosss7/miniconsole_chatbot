
from __future__ import annotations
from dataclasses import dataclass
from pathlib import Path
from .memory import Memory
from .intents import handle_intent, IntentResult

@dataclass
class BotConfig:
    memory_path: Path
    trace: bool = False

class MiniBot:
    """Orquesta memoria + router de intents."""
    def __init__(self, config: BotConfig) -> None:
        self.memory = Memory(config.memory_path)
        self.trace = config.trace

    def respond(self, user_text: str) -> IntentResult:
        return handle_intent(user_text, self.memory, trace=self.trace)
