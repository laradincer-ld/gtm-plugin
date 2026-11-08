"""The code-level gate: which tools the agent may call, and on which paths.

This runs as a PreToolUse hook, so it sees every tool call before it happens,
whatever the model was told or read. The model's instructions are a second
line of defence, never the first.

Step 1 has no tool that changes anything outside the workspace folder, so the
gate only allows or denies. Step 2 adds "ask": calendar and e-mail tools wait
for the owner's approval in Telegram.
"""

from __future__ import annotations

import os
from dataclasses import dataclass
from pathlib import Path

READ_TOOLS = {"Read", "Glob", "Grep"}
WRITE_TOOLS = {"Write", "Edit"}
FREE_TOOLS = {"WebSearch", "WebFetch", "Skill"}
ALLOWED_TOOLS = READ_TOOLS | WRITE_TOOLS | FREE_TOOLS


@dataclass(frozen=True)
class Decision:
    allow: bool
    reason: str = ""


def _inside(path: Path, root: Path) -> bool:
    try:
        path.relative_to(root)
        return True
    except ValueError:
        return False


def _resolve(raw: str, cwd: Path) -> Path:
    p = Path(os.path.expanduser(raw))
    if not p.is_absolute():
        p = cwd / p
    # realpath follows symlinks, so a link inside the workspace that points
    # outside it is judged by where it really leads.
    return Path(os.path.realpath(p))


class Guard:
    def __init__(self, workspace: Path, read_only_roots: list[Path]):
        self.workspace = Path(os.path.realpath(workspace))
        self.read_roots = [self.workspace] + [Path(os.path.realpath(r)) for r in read_only_roots]

    def check(self, tool: str, tool_input: dict) -> Decision:
        if tool not in ALLOWED_TOOLS:
            return Decision(False, f"{tool} bu sürümde kapalı.")
        if tool in FREE_TOOLS:
            return Decision(True)

        if tool in WRITE_TOOLS:
            raw = tool_input.get("file_path")
            if not raw:
                return Decision(False, "Dosya yolu yok.")
            target = _resolve(str(raw), self.workspace)
            if _inside(target, self.workspace):
                return Decision(True)
            return Decision(False, "Yalnızca çalışma klasörüne yazılabilir.")

        # Read, Glob, Grep
        raw = tool_input.get("file_path") or tool_input.get("path")
        target = _resolve(str(raw), self.workspace) if raw else self.workspace
        if not any(_inside(target, r) for r in self.read_roots):
            return Decision(False, "Çalışma klasörü ve plugin dışı okunamaz.")
        for key in ("pattern", "glob"):
            if tool == "Grep" and key == "pattern":
                continue  # Grep's pattern is a regex over file contents, not a path
            value = str(tool_input.get(key) or "")
            if value.startswith(("/", "~")) or ".." in Path(value).parts:
                return Decision(False, "Desen çalışma klasörünün dışına çıkamaz.")
        return Decision(True)
