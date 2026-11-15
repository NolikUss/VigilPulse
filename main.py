import asyncio
import os

from aiogram import Bot, Dispatcher
from dotenv import load_dotenv


# Logging
from bot.services.logger import setup_logging

# Routes
from bot import router as main_router

# Middlewares
from bot.middlewares.auth import AuthMiddleware

# Database

from bot.database.init_db import init_db


async def main() -> None:
    load_dotenv()
    dp = Dispatcher()
    setup_logging()
    await init_db()


    dp.include_router(main_router)
    dp.message.middleware(AuthMiddleware())
    bot_token = os.getenv("BOT_TOKEN")
    if not bot_token:
        raise RuntimeError("BOT_TOKEN is not set. Add it to your .env file.")
    async with Bot(token=bot_token) as bot:
        await dp.start_polling(bot)


if __name__ == "__main__":
    asyncio.run(main())
