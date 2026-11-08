"""Telegram glue: one allowed user, long polling, files in and out."""

from __future__ import annotations

import asyncio
import contextlib
import logging

from telegram import Update
from telegram.constants import ChatAction
from telegram.ext import Application, CommandHandler, ContextTypes, MessageHandler, filters

from .config import Config
from .core import Assistant
from .guard import Decision

log = logging.getLogger(__name__)
TELEGRAM_LIMIT = 4000
MAX_FILES_BACK = 5


def split_message(text: str, limit: int = TELEGRAM_LIMIT) -> list[str]:
    """Split on paragraph, then line, then hard boundaries so each part fits one message."""
    text = text.strip()
    if len(text) <= limit:
        return [text] if text else []
    parts: list[str] = []
    current = ""
    for para in text.split("\n\n"):
        candidate = f"{current}\n\n{para}" if current else para
        if len(candidate) <= limit:
            current = candidate
            continue
        if current:
            parts.append(current)
        while len(para) > limit:
            cut = para.rfind("\n", 0, limit)
            cut = cut if cut > 0 else limit
            parts.append(para[:cut])
            para = para[cut:].lstrip("\n")
        current = para
    if current:
        parts.append(current)
    return parts


async def _keep_typing(bot, chat_id: int) -> None:
    while True:
        with contextlib.suppress(Exception):
            await bot.send_chat_action(chat_id, ChatAction.TYPING)
        await asyncio.sleep(4)


def build_app(cfg: Config, assistant: Assistant) -> Application:
    app = Application.builder().token(cfg.telegram_token).concurrent_updates(False).build()

    if cfg.allowed_user_id is None:
        # Setup mode: tell whoever writes their user id, do nothing else.
        async def setup_reply(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
            uid = update.effective_user.id if update.effective_user else "?"
            await update.effective_message.reply_text(
                f"Kurulum modu. Telegram kullanıcı kimliğin: {uid}\n"
                "Bunu .env dosyasına ALLOWED_USER_ID olarak yaz ve botu yeniden başlat."
            )

        app.add_handler(MessageHandler(filters.ALL, setup_reply))
        return app

    owner = filters.User(user_id=cfg.allowed_user_id)

    async def run_and_reply(update: Update, context: ContextTypes.DEFAULT_TYPE, text: str) -> None:
        chat_id = update.effective_chat.id
        message = update.effective_message

        async def on_event(tool: str, tool_input: dict, decision: Decision) -> None:
            if not decision.allow:
                await message.reply_text(f"⛔ {tool} reddedildi: {decision.reason}")
            elif tool == "Skill":
                await message.reply_text(f"▶ {tool_input.get('skill', 'skill')} çalışıyor…")

        typing = asyncio.create_task(_keep_typing(context.bot, chat_id))
        try:
            reply = await assistant.handle(chat_id, text, on_event)
        finally:
            typing.cancel()
        for part in split_message(reply.text):
            await message.reply_text(part)
        for path in reply.files[:MAX_FILES_BACK]:
            await message.reply_document(document=path, filename=path.name)
        if len(reply.files) > MAX_FILES_BACK:
            await message.reply_text(f"{len(reply.files) - MAX_FILES_BACK} dosya daha out/ klasöründe.")

    async def on_text(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
        await run_and_reply(update, context, update.effective_message.text)

    async def on_document(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
        message = update.effective_message
        doc = message.document
        tg_file = await doc.get_file()
        data = bytes(await tg_file.download_as_bytearray())
        rel = assistant.save_file(update.effective_chat.id, doc.file_name or "dosya", data)
        if message.caption:
            await run_and_reply(update, context, message.caption)
        else:
            await message.reply_text(f"Aldım: {rel}. Ne yapayım?")

    async def cmd_start(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
        await update.effective_message.reply_text(
            f"Merhaba {cfg.owner_name}. Bir şey sor ya da bir liste gönder.\n"
            "/yeni yeni sohbet · /durum ayarlar ve harcama · /gunluk son eylemler"
        )

    async def cmd_new(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
        assistant.reset(update.effective_chat.id)
        await update.effective_message.reply_text("Yeni sohbet başladı.")

    async def cmd_status(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
        await update.effective_message.reply_text(assistant.status(update.effective_chat.id))

    async def cmd_log(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
        for part in split_message(assistant.recent_log()):
            await update.effective_message.reply_text(part)

    async def on_stranger(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
        uid = update.effective_user.id if update.effective_user else None
        assistant.log.write("stranger", user=uid)  # no reply: the bot stays silent to others

    app.add_handler(CommandHandler("start", cmd_start, filters=owner))
    app.add_handler(CommandHandler("yeni", cmd_new, filters=owner))
    app.add_handler(CommandHandler("durum", cmd_status, filters=owner))
    app.add_handler(CommandHandler("gunluk", cmd_log, filters=owner))
    app.add_handler(MessageHandler(owner & filters.Document.ALL, on_document))
    app.add_handler(MessageHandler(owner & filters.TEXT & ~filters.COMMAND, on_text))
    app.add_handler(MessageHandler(~owner, on_stranger))
    return app
