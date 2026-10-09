"""Каркас Telegram-бота (aiogram 3). Стартуй отсюда, не пиши с нуля."""

import asyncio
import logging
import os

from aiogram import Bot, Dispatcher, F
from aiogram.filters import Command
from aiogram.types import Message

logging.basicConfig(level=logging.INFO, format="%(asctime)s %(levelname)s %(name)s: %(message)s")
log = logging.getLogger("bot")

BOT_TOKEN = os.environ["BOT_TOKEN"]
ALLOWED_USERS = {int(x) for x in os.environ.get("ALLOWED_USERS", "").split(",") if x}

bot = Bot(token=BOT_TOKEN)
dp = Dispatcher()


def is_allowed(user_id: int) -> bool:
    return not ALLOWED_USERS or user_id in ALLOWED_USERS


@dp.message(Command("start"))
async def cmd_start(message: Message):
    log.info("start from user_id=%s", message.from_user.id)
    await message.answer("Привет! Я работаю.")


@dp.message(F.text)
async def echo(message: Message):
    if not is_allowed(message.from_user.id):
        await message.answer("Доступ запрещён.")
        return
    await message.answer(message.text)


async def main():
    # Реагировать на сообщения, пришедшие пока бот был офлайн
    await bot.delete_webhook(drop_pending_updates=True)
    await dp.start_polling(bot)


if __name__ == "__main__":
    asyncio.run(main())
