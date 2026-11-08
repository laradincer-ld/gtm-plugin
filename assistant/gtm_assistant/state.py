"""Small persistent state: the open session per chat, files waiting for a prompt, spend per day."""

from __future__ import annotations

import json
import os
from datetime import date
from pathlib import Path


class State:
    def __init__(self, path: Path):
        self.path = path
        self.data: dict = {"sessions": {}, "session_costs": {}, "pending_files": {}, "spend": {}}
        if path.is_file():
            loaded = json.loads(path.read_text(encoding="utf-8"))
            for key in self.data:
                self.data[key].update(loaded.get(key, {}))

    def _save(self) -> None:
        self.path.parent.mkdir(parents=True, exist_ok=True)
        tmp = self.path.with_suffix(".tmp")
        tmp.write_text(json.dumps(self.data, ensure_ascii=False, indent=2), encoding="utf-8")
        os.replace(tmp, self.path)

    # sessions
    def session(self, chat_id: int) -> str | None:
        return self.data["sessions"].get(str(chat_id))

    def set_session(self, chat_id: int, session_id: str | None) -> None:
        if session_id:
            self.data["sessions"][str(chat_id)] = session_id
        else:
            self.data["sessions"].pop(str(chat_id), None)
        self._save()

    # cumulative cost the SDK last reported for a session, to turn its running total into per-turn cost
    def turn_cost(self, session_id: str | None, session_total: float) -> float:
        if not session_id:
            return max(0.0, session_total)
        previous = float(self.data["session_costs"].get(session_id, 0.0))
        self.data["session_costs"][session_id] = session_total
        self._save()
        return max(0.0, session_total - previous)

    # files received but not yet mentioned in a prompt
    def add_pending_file(self, chat_id: int, rel_path: str) -> None:
        files = self.data["pending_files"].setdefault(str(chat_id), [])
        if rel_path not in files:
            files.append(rel_path)
        self._save()

    def take_pending_files(self, chat_id: int) -> list[str]:
        files = self.data["pending_files"].pop(str(chat_id), [])
        self._save()
        return files

    # spend
    def spent_today(self, today: date | None = None) -> float:
        return float(self.data["spend"].get((today or date.today()).isoformat(), 0.0))

    def add_spend(self, usd: float, today: date | None = None) -> None:
        key = (today or date.today()).isoformat()
        self.data["spend"][key] = round(self.spent_today(today) + float(usd or 0.0), 6)
        self._save()
