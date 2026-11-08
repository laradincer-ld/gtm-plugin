# GTM assistant · step 1

A personal go-to-market assistant you talk to on Telegram. It runs the [gtm plugin](../README.md) skills (signal-radar, hook-research, call-block-sheet, proposal-builder and the rest) through the Claude Agent SDK. Send it a target list and it tells you where to start. Ask a follow-up and it remembers the conversation. Anything long comes back as a file.

This is step 1 of 4: a bot that runs on your laptop and can read, think and write files in its own folder. It cannot touch anything outside that folder. Step 2 adds calendar and Gmail drafts behind an approval button, step 3 moves it to Cloud Run, and step 4 is a weekly scheduled run.

## What it can and cannot do

| | Step 1 |
| --- | --- |
| Talk on Telegram | Only to one Telegram user id (yours); silent to everyone else |
| Skills | Every skill in `plugin/gtm` |
| Read | Its workspace folder and the plugin, nothing else on the machine |
| Write | Its workspace folder only; files in `out/` are sent to you |
| Web | Search and fetch |
| Shell, browser, e-mail, calendar | None |
| Spend | A daily cap and a per-task cap, enforced in code |

The limits are enforced by a `PreToolUse` hook (`gtm_assistant/guard.py`) that sees every tool call before it runs, whatever the model was told or read on a web page. The tool list itself has no shell, and the machine's own Claude settings, `CLAUDE.md` files and MCP servers are not loaded. Every tool call, allowed or denied, is written to `data/logs/actions.jsonl`; `/gunluk` shows the last few.

## Setup (macOS)

You need Python 3.10 or newer (`python3 --version`; if it is older, `brew install python@3.12`).

1. **Telegram bot.** In Telegram, open @BotFather, send `/newbot`, pick a name and a username ending in `bot`. Copy the token.
2. **Claude API key.** In the Claude Console, create an API key and add credit. Set a monthly spend limit there as well; it is the outer fence around the bot's own caps.
3. **Install.**
   ```bash
   git clone https://github.com/laradincer-ld/gtm-plugin.git
   cd gtm-plugin/assistant
   python3 -m venv .venv
   source .venv/bin/activate
   pip install -r requirements.txt
   cp .env.example .env
   open -e .env        # paste TELEGRAM_BOT_TOKEN and ANTHROPIC_API_KEY, save
   ```
4. **Find your user id.** Run `python -m gtm_assistant` and send the bot any message. It replies with your Telegram user id. Put it in `.env` as `ALLOWED_USER_ID`, stop the bot (Ctrl+C) and start it again.
5. **First try, with fictional data.**
   ```bash
   cp demo/company-context.md data/workspace/
   python -m gtm_assistant
   ```
   In Telegram, send `demo/ege-kobi-listesi.md` as a file with the caption *Bu listeden kimle başlayalım?* The bot runs signal-radar, answers in a few lines and sends the ranked list back as a file.

Step 1 is done when that last step works on your laptop.

## Commands

| Command | What it does |
| --- | --- |
| `/start` | Greeting and the command list |
| `/yeni` | Start a new conversation (forget the current one) |
| `/durum` | Model, today's spend, whether `company-context.md` is in place, loaded skills |
| `/gunluk` | The last tool calls and answers, allowed and denied |

## Settings

All in `.env`; only the first three are required.

| Variable | Default | Meaning |
| --- | --- | --- |
| `TELEGRAM_BOT_TOKEN` | | From @BotFather |
| `ALLOWED_USER_ID` | | Your Telegram user id; empty = setup mode |
| `ANTHROPIC_API_KEY` | | From the Claude Console |
| `CLAUDE_MODEL` | `claude-sonnet-5` | Any Claude model id |
| `DAILY_BUDGET_USD` | `3` | The bot refuses new work once today's spend reaches this |
| `TASK_BUDGET_USD` | `1.5` | Most one request may spend |
| `MAX_TURNS` | `60` | Most agent steps per request |
| `SHOW_COST` | `1` | Add the cost line under each answer |
| `GTM_PLUGIN_PATH` | `../plugin/gtm` | Where the plugin is |
| `DATA_DIR` | `./data` | Workspace, state and log |

## Cost, measured

Measured with `claude-sonnet-5` on 8 November 2026:
- A short message that starts a conversation, or comes more than an hour after the last one, costs about $0.05–0.06. Most of it is writing the roughly 13,000-token prompt prefix (system prompt, tools, skill list) to the one-hour prompt cache.
- A follow-up within the hour reads that prefix from the cache and costs about $0.005–0.01.
- signal-radar on the 12-row demo list took 110 seconds and cost $0.18: two A, two B, one C, one held, two out, the ranked file sent back, no personal details recorded. The demo list carries its own research packet, so no web searches ran; a scan of real companies on the web costs more.

The SDK reports a session's running total, so `core.py` stores the last total per session and charges each turn only the difference.

## Layout

```
assistant/
  gtm_assistant/
    config.py        settings from .env
    guard.py         the code-level gate (tools and paths)
    agent.py         one agent turn: options, hook, system prompt
    core.py          budget, sessions, files in and out, log view
    state.py         session per chat, per-session cost, spend per day
    actionlog.py     JSON-lines action log
    telegram_bot.py  Telegram handlers
    __main__.py      python -m gtm_assistant
  tests/             python -m unittest discover -s tests -t .
  demo/              fictional company context and target list
  data/              created at run time; never committed
```

## Data rules

- Use the demo files or your own fictional data. Do not put an employer's customer lists, price lists or internal documents into this workspace.
- Telegram bot chats are not end-to-end encrypted. Do not send passwords, card numbers or personal documents to the bot.
- `.env` and `data/` are git-ignored.
