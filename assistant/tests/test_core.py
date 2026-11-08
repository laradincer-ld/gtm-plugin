import asyncio
import os
import tempfile
import unittest
from dataclasses import replace
from pathlib import Path

from gtm_assistant.agent import TurnResult, build_options
from gtm_assistant.config import Config, load_dotenv
from gtm_assistant.core import Assistant, safe_name
from gtm_assistant.state import State


def make_config(root: Path, **over) -> Config:
    plugin = root / "plugin" / "gtm"
    for name in ("signal-radar", "hook-research"):
        (plugin / "skills" / name).mkdir(parents=True, exist_ok=True)
        (plugin / "skills" / name / "SKILL.md").write_text("---\nname: x\n---\n")
    cfg = Config(
        telegram_token="t",
        allowed_user_id=1,
        plugin_path=plugin,
        data_dir=root / "data",
        model="claude-sonnet-5",
        daily_budget_usd=3.0,
        task_budget_usd=1.5,
        max_turns=60,
        owner_name="Lara",
        show_cost=True,
    )
    return replace(cfg, **over)


class FakeRunner:
    """Stands in for the SDK: records calls, can write a file and fail on resume."""

    def __init__(self, cfg, cost=0.25, write=None, fail_on_resume=False):
        self.cfg, self.cost, self.write, self.fail_on_resume = cfg, cost, write, fail_on_resume
        self.calls = []
        self.totals = {}

    async def __call__(self, chat_id, prompt, resume, budget, on_event):
        self.calls.append({"prompt": prompt, "resume": resume, "budget": budget})
        if resume and self.fail_on_resume:
            raise RuntimeError("No conversation found with session ID")
        if self.write and len(self.calls) == 1:  # only the first turn produces the file
            (self.cfg.outbox / self.write).write_text("rapor")
        sid = resume or "s-1"
        self.totals[sid] = self.totals.get(sid, 0.0) + self.cost  # the SDK reports a running total
        return TurnResult(text="Tamam.", session_cost_usd=self.totals[sid], session_id=sid, ok=True)


class AssistantTest(unittest.IsolatedAsyncioTestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.cfg = make_config(Path(self.tmp.name))

    def tearDown(self):
        self.tmp.cleanup()

    async def test_turn_keeps_session_spend_and_returns_new_files(self):
        runner = FakeRunner(self.cfg, write="radar.md")
        a = Assistant(self.cfg, runner)
        reply = await a.handle(7, "listeyi tara")
        self.assertIn("Tamam.", reply.text)
        self.assertIn("0.25 $", reply.text)
        self.assertEqual([p.name for p in reply.files], ["radar.md"])
        self.assertEqual(a.state.session(7), "s-1")
        self.assertAlmostEqual(a.state.spent_today(), 0.25)
        reply2 = await a.handle(7, "ilk üçü kim?")
        self.assertEqual(runner.calls[1]["resume"], "s-1")
        self.assertEqual(reply2.files, [])  # unchanged file is not sent again
        self.assertIn("— 0.25 $ · bugün 0.50", reply2.text)  # per-turn cost, not the session total
        self.assertAlmostEqual(a.state.spent_today(), 0.50)

    async def test_pending_files_go_into_the_next_prompt_once(self):
        runner = FakeRunner(self.cfg)
        a = Assistant(self.cfg, runner)
        rel = a.save_file(7, "Ege liste.md", b"# liste")
        self.assertEqual(rel, "inbox/Ege_liste.md")
        await a.handle(7, "bunu tara")
        self.assertTrue(runner.calls[0]["prompt"].startswith("Gönderdiğim dosyalar: inbox/Ege_liste.md"))
        await a.handle(7, "teşekkürler")
        self.assertEqual(runner.calls[1]["prompt"], "teşekkürler")

    async def test_same_file_name_is_not_overwritten(self):
        a = Assistant(self.cfg, FakeRunner(self.cfg))
        self.assertEqual(a.save_file(7, "l.md", b"1"), "inbox/l.md")
        self.assertEqual(a.save_file(7, "l.md", b"2"), "inbox/l-2.md")

    async def test_daily_budget_stops_the_turn(self):
        runner = FakeRunner(self.cfg)
        a = Assistant(self.cfg, runner)
        a.state.add_spend(2.99)
        reply = await a.handle(7, "listeyi tara")
        self.assertIn("bütçe doldu", reply.text)
        self.assertEqual(runner.calls, [])

    async def test_task_budget_is_capped_by_what_is_left_today(self):
        runner = FakeRunner(self.cfg)
        a = Assistant(self.cfg, runner)
        a.state.add_spend(2.5)
        await a.handle(7, "x")
        self.assertEqual(runner.calls[0]["budget"], 0.5)

    async def test_missing_session_falls_back_to_a_new_one(self):
        runner = FakeRunner(self.cfg, fail_on_resume=True)
        a = Assistant(self.cfg, runner)
        a.state.set_session(7, "old")
        reply = await a.handle(7, "devam")
        self.assertIn("Tamam.", reply.text)
        self.assertEqual([c["resume"] for c in runner.calls], ["old", None])
        self.assertEqual(a.state.session(7), "s-1")

    async def test_error_result_is_explained(self):
        async def runner(chat_id, prompt, resume, budget, on_event):
            return TurnResult("Yarısını yaptım.", 1.5, "s-2", False, "error_max_budget_usd")

        a = Assistant(self.cfg, runner)
        reply = await a.handle(7, "x")
        self.assertTrue(reply.text.startswith("Bu görevin bütçesi doldu"))

    async def test_log_lists_tool_calls(self):
        a = Assistant(self.cfg, FakeRunner(self.cfg))
        a.log.write("tool", chat=7, tool="Read", input={"file_path": "/etc/passwd"}, decision="deny", reason="dışarısı")
        self.assertIn("Read /etc/passwd ✗ dışarısı", a.recent_log())


class OptionsTest(unittest.IsolatedAsyncioTestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.cfg = make_config(Path(self.tmp.name))
        self.cfg.ensure_dirs()
        self.a = Assistant(self.cfg, FakeRunner(self.cfg))

    def tearDown(self):
        self.tmp.cleanup()

    async def test_options_and_hook(self):
        seen = []

        async def on_event(tool, tool_input, decision):
            seen.append((tool, decision.allow))

        opts = build_options(self.cfg, self.a.guard, self.a.log, 7, None, 1.0, on_event)
        self.assertEqual(opts.skills, ["gtm:hook-research", "gtm:signal-radar"])
        self.assertEqual(opts.setting_sources, [])
        self.assertNotIn("Bash", opts.tools)
        self.assertEqual(opts.permission_mode, "dontAsk")
        self.assertEqual(opts.cwd, str(self.cfg.workspace))
        hook = opts.hooks["PreToolUse"][0].hooks[0]
        denied = await hook({"tool_name": "Bash", "tool_input": {"command": "ls"}}, "t1", None)
        self.assertEqual(denied["hookSpecificOutput"]["permissionDecision"], "deny")
        allowed = await hook({"tool_name": "Read", "tool_input": {"file_path": "company-context.md"}}, "t2", None)
        self.assertEqual(allowed, {})
        self.assertEqual(seen, [("Bash", False), ("Read", True)])
        self.assertEqual(len(self.a.log.tail(5)), 2)

    async def test_a_failing_progress_note_does_not_block(self):
        async def broken(tool, tool_input, decision):
            raise ConnectionError("telegram down")

        opts = build_options(self.cfg, self.a.guard, self.a.log, 7, None, 1.0, broken)
        hook = opts.hooks["PreToolUse"][0].hooks[0]
        self.assertEqual(await hook({"tool_name": "Read", "tool_input": {"file_path": "a.md"}}, "t", None), {})


class SmallTest(unittest.TestCase):
    def test_safe_name(self):
        self.assertEqual(safe_name("../../etc/passwd"), "passwd")
        self.assertEqual(safe_name("Müşteri listesi (Ekim).csv"), "Müşteri_listesi_Ekim_.csv")
        self.assertEqual(safe_name(".env"), "env")

    def test_dotenv_does_not_override(self):
        with tempfile.TemporaryDirectory() as d:
            p = Path(d) / ".env"
            p.write_text('# yorum\nGTM_TEST_A="bir"\nGTM_TEST_B=iki\n')
            os.environ["GTM_TEST_B"] = "önceden"
            load_dotenv(p)
            self.assertEqual(os.environ["GTM_TEST_A"], "bir")
            self.assertEqual(os.environ["GTM_TEST_B"], "önceden")

    def test_state_survives_reload(self):
        with tempfile.TemporaryDirectory() as d:
            s = State(Path(d) / "state.json")
            s.set_session(1, "abc")
            s.add_spend(0.1)
            s.add_spend(0.2)
            s2 = State(Path(d) / "state.json")
            self.assertEqual(s2.session(1), "abc")
            self.assertAlmostEqual(s2.spent_today(), 0.3)


class SplitTest(unittest.TestCase):
    def test_split(self):
        from gtm_assistant.telegram_bot import split_message

        self.assertEqual(split_message("kısa"), ["kısa"])
        long_text = "\n\n".join(["a" * 1500] * 5)
        parts = split_message(long_text, 4000)
        self.assertTrue(all(len(p) <= 4000 for p in parts))
        self.assertEqual("".join(parts).replace("\n", ""), long_text.replace("\n", ""))
        one_block = "b" * 9000
        self.assertTrue(all(len(p) <= 4000 for p in split_message(one_block, 4000)))


if __name__ == "__main__":
    unittest.main()
