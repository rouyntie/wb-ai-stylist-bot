import os
from dotenv import load_dotenv

# Aiogram
import asyncio
import logging
from aiogram import Bot, Dispatcher

# Routers
from handlers.callbacks import callbacks_router
from handlers.commands import commands_router
from handlers.fsm_handlers import fsm_router

load_dotenv()

# Start logging
logging.basicConfig(level=logging.INFO)

# Intializing a bot and dispatcher
bot = Bot(token=os.getenv("BOT_TOKEN"))
dp = Dispatcher()

# Include routers
dp.include_routers(
    commands_router,
    callbacks_router,
    fsm_router
)

async def main():
    # Start Telegram (polling)
    await dp.start_polling(bot)

if __name__ == "__main__":
    try:
        asyncio.run(main())
    except KeyboardInterrupt:
        print("Bot is stop")
