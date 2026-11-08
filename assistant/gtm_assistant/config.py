"""Settings, read from the environment and an optional .env file."""

from __future__ import annotations

import os
from dataclasses import dataclass
from pathlib import Path

ASSISTANT_DIR = Path(__file__).resolve().parent.parent
DEFAULT_PLUGIN = ASSISTANT_DIR.parent / "plugin" / "gtm"


def load_dotenv(path: Path) -> None:
    """Read KEY=VALUE lines into os.environ without overriding what is already set."""
    if not path.is_file():
        return
    for raw in path.read_text(encoding="utf-8").splitlines():
        line = raw.strip()
        if not line or line.startswith("#") or "=" not in line:
            continue
        key, value = line.split("=", 1)
        key, value = key.strip(), value.strip()
        if len(value) >= 2 and value[0] == value[-1] and value[0] in "'\"":
            value = value[1:-1]
        os.environ.setdefault(key, value)


def _float(name: str, default: float) -> float:
    raw = os.environ.get(name, "").strip()
    return float(raw.replace(",", ".")) if raw else default


def _int(name: str, default: int | None) -> int | None:
    raw = os.environ.get(name, "").strip()
    return int(raw) if raw else default


@dataclass(frozen=True)
class Config:
    telegram_token: str
    allowed_user_id: int | None
    plugin_path: Path
    data_dir: Path
    model: str
    daily_budget_usd: float
    task_budget_usd: float
    max_turns: int
    owner_name: str
    show_cost: bool

    @property
    def workspace(self) -> Path:
        return self.data_dir / "workspace"

    @property
    def inbox(self) -> Path:
        return self.workspace / "inbox"

    @property
    def outbox(self) -> Path:
        return self.workspace / "out"

    @property
    def state_file(self) -> Path:
        return self.data_dir / "state.json"

    @property
    def log_file(self) -> Path:
        return self.data_dir / "logs" / "actions.jsonl"

    def ensure_dirs(self) -> None:
        for d in (self.workspace, self.inbox, self.outbox, self.log_file.parent):
            d.mkdir(parents=True, exist_ok=True)

    def skill_names(self) -> list[str]:
        """Plugin-qualified names of every skill in the plugin, e.g. gtm:signal-radar."""
        skills_dir = self.plugin_path / "skills"
        if not skills_dir.is_dir():
            return []
        plugin = self.plugin_path.name
        return sorted(
            f"{plugin}:{d.name}" for d in skills_dir.iterdir() if (d / "SKILL.md").is_file()
        )


def from_env(env_file: Path | None = None) -> Config:
    load_dotenv(env_file or ASSISTANT_DIR / ".env")
    plugin = Path(os.environ.get("GTM_PLUGIN_PATH", "").strip() or DEFAULT_PLUGIN).expanduser()
    data = Path(os.environ.get("DATA_DIR", "").strip() or ASSISTANT_DIR / "data").expanduser()
    return Config(
        telegram_token=os.environ.get("TELEGRAM_BOT_TOKEN", "").strip(),
        allowed_user_id=_int("ALLOWED_USER_ID", None),
        plugin_path=plugin.resolve(),
        data_dir=data.resolve(),
        model=os.environ.get("CLAUDE_MODEL", "").strip() or "claude-sonnet-5",
        daily_budget_usd=_float("DAILY_BUDGET_USD", 3.0),
        task_budget_usd=_float("TASK_BUDGET_USD", 1.5),
        max_turns=_int("MAX_TURNS", 60) or 60,
        owner_name=os.environ.get("OWNER_NAME", "").strip() or "Lara",
        show_cost=os.environ.get("SHOW_COST", "1").strip() not in ("0", "false", "no"),
    )
