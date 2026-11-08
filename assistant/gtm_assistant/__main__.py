"""Start the bot: python -m gtm_assistant"""

from __future__ import annotations

import logging
import os
import sys

from telegram import Update

from .config import from_env
from .core import Assistant
from .telegram_bot import build_app


def main() -> int:
    logging.basicConfig(format="%(asctime)s %(levelname)s %(name)s: %(message)s", level=logging.INFO)
    logging.getLogger("httpx").setLevel(logging.WARNING)  # keeps the bot token out of the console
    cfg = from_env()

    problems = []
    if not cfg.telegram_token:
        problems.append("TELEGRAM_BOT_TOKEN boş (BotFather'dan al).")
    if not os.environ.get("ANTHROPIC_API_KEY"):
        problems.append("ANTHROPIC_API_KEY boş (Claude Console'dan al).")
    if not cfg.skill_names():
        problems.append(f"gtm plugin bulunamadı: {cfg.plugin_path} (GTM_PLUGIN_PATH'i kontrol et).")
    if problems:
        print("Başlatılamadı:\n- " + "\n- ".join(problems), file=sys.stderr)
        return 1

    assistant = Assistant(cfg)
    if cfg.allowed_user_id is None:
        print("Kurulum modu: bota bir mesaj yaz, kullanıcı kimliğini söyleyecek.")
    else:
        print(f"Hazır. Model {cfg.model}, {len(cfg.skill_names())} skill, çalışma klasörü {cfg.workspace}")
    build_app(cfg, assistant).run_polling(allowed_updates=Update.ALL_TYPES)
    return 0


if __name__ == "__main__":
    sys.exit(main())
