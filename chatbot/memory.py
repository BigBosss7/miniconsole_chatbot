
from __future__ import annotations
import json
from pathlib import Path
from typing import Any, Dict, List

DEFAULT_STATE = {
    "user_name": None,
    "todos": []
}

class Memory:
    """Persistencia simple en JSON."""
    def __init__(self, path: Path) -> None:
        self.path = path
        self.path.parent.mkdir(parents=True, exist_ok=True)
        if not self.path.exists():
            self._write(DEFAULT_STATE.copy())
        self.state = self._read()

    def _read(self) -> Dict[str, Any]:
        try:
            return json.loads(self.path.read_text(encoding="utf-8"))
        except Exception:
            return DEFAULT_STATE.copy()

    def _write(self, data: Dict[str, Any]) -> None:
        self.path.write_text(json.dumps(data, ensure_ascii=False, indent=2), encoding="utf-8")

    def save(self) -> None:
        self._write(self.state)

    @property
    def user_name(self):
        return self.state.get("user_name")

    @user_name.setter
    def user_name(self, value):
        self.state["user_name"] = value
        self.save()

    @property
    def todos(self) -> List[str]:
        return list(self.state.get("todos", []))

    def add_todo(self, item: str) -> None:
        if not item or not item.strip():
            return
        self.state.setdefault("todos", []).append(item.strip())
        self.save()

    def remove_todo(self, item_or_index: str) -> bool:
        todos = self.state.get("todos", [])
        if not todos:
            return False
        try:
            idx = int(item_or_index) - 1
            if 0 <= idx < len(todos):
                del todos[idx]
                self.save()
                return True
        except ValueError:
            pass
        for i, t in enumerate(todos):
            if item_or_index.lower() in t.lower():
                del todos[i]
                self.save()
                return True
        return False

    def reset(self) -> None:
        self.state = DEFAULT_STATE.copy()
        self.save()
