"""The assistant without Telegram: budget, sessions, files in and out, the log."""

from __future__ import annotations

import re
from dataclasses import dataclass, field
from datetime import datetime
from pathlib import Path
from typing import Awaitable, Callable

from .actionlog import ActionLog
from .agent import OnEvent, TurnResult, run_turn
from .config import Config
from .guard import Guard
from .state import State

Runner = Callable[[int, str, str | None, float, OnEvent | None], Awaitable[TurnResult]]

ERROR_NOTES = {
    "error_max_budget_usd": "Bu görevin bütçesi doldu; iş yarım kalmış olabilir.",
    "error_max_turns": "Adım sınırına ulaştım; iş yarım kalmış olabilir.",
}


@dataclass
class Reply:
    text: str
    files: list[Path] = field(default_factory=list)


def safe_name(name: str) -> str:
    stem = Path(name).name
    stem = re.sub(r"[^\w.\-]+", "_", stem).lstrip("._") or "dosya"
    return stem[-100:]


class Assistant:
    def __init__(self, cfg: Config, runner: Runner | None = None):
        cfg.ensure_dirs()
        self.cfg = cfg
        self.state = State(cfg.state_file)
        self.log = ActionLog(cfg.log_file)
        self.guard = Guard(cfg.workspace, [cfg.plugin_path])
        self._runner = runner or self._sdk_runner

    async def _sdk_runner(self, chat_id, prompt, resume, budget, on_event) -> TurnResult:
        return await run_turn(self.cfg, self.guard, self.log, chat_id, prompt, resume, budget, on_event)

    def _snapshot(self) -> dict[Path, float]:
        return {p: p.stat().st_mtime for p in self.cfg.outbox.rglob("*") if p.is_file()}

    def _cost_line(self, cost: float) -> str:
        spent = self.state.spent_today()
        return f"— {cost:.2f} $ · bugün {spent:.2f} / {self.cfg.daily_budget_usd:.2f} $"

    async def handle(self, chat_id: int, text: str, on_event: OnEvent | None = None) -> Reply:
        spent = self.state.spent_today()
        remaining = self.cfg.daily_budget_usd - spent
        if remaining < 0.05:
            return Reply(
                f"Bugünkü bütçe doldu ({spent:.2f} / {self.cfg.daily_budget_usd:.2f} $). "
                "Yarın devam edebiliriz ya da .env dosyasında DAILY_BUDGET_USD değerini artırabilirsin."
            )
        budget = round(min(self.cfg.task_budget_usd, remaining), 2)

        files = self.state.take_pending_files(chat_id)
        prompt = text
        if files:
            prompt = "Gönderdiğim dosyalar: " + ", ".join(files) + "\n\n" + text

        before = self._snapshot()
        resume = self.state.session(chat_id)
        self.log.write("turn_start", chat=chat_id, prompt=text, files=files, resumed=bool(resume), budget_usd=budget)
        try:
            result = await self._runner(chat_id, prompt, resume, budget, on_event)
        except Exception as exc:
            if not resume:
                return self._failed(chat_id, files, exc)
            # A stored session can go missing (cleared cache, another machine): start fresh once.
            self.log.write("resume_failed", chat=chat_id, error=repr(exc))
            self.state.set_session(chat_id, None)
            try:
                result = await self._runner(chat_id, prompt, None, budget, on_event)
            except Exception as exc2:
                return self._failed(chat_id, files, exc2)

        cost = self.state.turn_cost(result.session_id, result.session_cost_usd)
        self.state.add_spend(cost)
        if result.session_id:
            self.state.set_session(chat_id, result.session_id)
        after = self._snapshot()
        new_files = sorted(p for p, m in after.items() if before.get(p) != m)
        self.log.write(
            "turn_end",
            chat=chat_id,
            ok=result.ok,
            error=result.error,
            cost_usd=round(cost, 4),
            files=[str(p.relative_to(self.cfg.workspace)) for p in new_files],
        )

        parts = []
        if not result.ok:
            parts.append(ERROR_NOTES.get(result.error, f"Bir sorun çıktı ({result.error})."))
        parts.append(result.text or "(Yanıt boş geldi.)")
        if self.cfg.show_cost:
            parts.append(self._cost_line(cost))
        return Reply("\n\n".join(parts), new_files)

    def _failed(self, chat_id: int, files: list[str], exc: Exception) -> Reply:
        for f in files:  # keep the files for the next try
            self.state.add_pending_file(chat_id, f)
        self.log.write("turn_failed", chat=chat_id, error=repr(exc))
        return Reply(f"Çalıştıramadım: {type(exc).__name__}. Ayrıntı günlükte (/gunluk).")

    def save_file(self, chat_id: int, filename: str, data: bytes) -> str:
        name = safe_name(filename)
        target = self.cfg.inbox / name
        n = 2
        while target.exists():
            target = self.cfg.inbox / f"{Path(name).stem}-{n}{Path(name).suffix}"
            n += 1
        target.write_bytes(data)
        rel = str(target.relative_to(self.cfg.workspace))
        self.state.add_pending_file(chat_id, rel)
        self.log.write("file_in", chat=chat_id, path=rel, bytes=len(data))
        return rel

    def reset(self, chat_id: int) -> None:
        self.state.set_session(chat_id, None)
        self.log.write("session_reset", chat=chat_id)

    def status(self, chat_id: int) -> str:
        has_context = (self.cfg.workspace / "company-context.md").is_file()
        skills = ", ".join(s.split(":", 1)[1] for s in self.cfg.skill_names())
        return "\n".join(
            [
                f"Model: {self.cfg.model}",
                f"Bugün harcanan: {self.state.spent_today():.2f} / {self.cfg.daily_budget_usd:.2f} $ "
                f"(görev başına en fazla {self.cfg.task_budget_usd:.2f} $)",
                f"Sohbet: {'devam ediyor' if self.state.session(chat_id) else 'yeni'}",
                f"company-context.md: {'var' if has_context else 'yok'}",
                f"Skill'ler: {skills}",
            ]
        )

    def recent_log(self, n: int = 12) -> str:
        rows = self.log.tail(n)
        if not rows:
            return "Günlük boş."
        lines = []
        for r in rows:
            t = datetime.fromisoformat(r["ts"]).astimezone().strftime("%H:%M")
            ev = r.get("event")
            if ev == "tool":
                inp = r.get("input") or {}
                what = inp.get("skill") or inp.get("file_path") or inp.get("path") or inp.get("query") or inp.get("url") or ""
                what = str(what).replace(str(self.cfg.workspace) + "/", "")
                mark = "✓" if r.get("decision") == "allow" else f"✗ {r.get('reason', '')}"
                lines.append(f"{t} {r.get('tool')} {what} {mark}".strip())
            elif ev == "turn_end":
                lines.append(f"{t} yanıt · {r.get('cost_usd', 0):.2f} $" + ("" if r.get("ok") else f" · {r.get('error')}"))
            elif ev == "turn_start":
                lines.append(f"{t} istek: {str(r.get('prompt', ''))[:60]}")
            else:
                lines.append(f"{t} {ev}")
        return "\n".join(lines)
