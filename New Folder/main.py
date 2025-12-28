from aiogram import Dispatcher, Bot
from handlers import router
from config import *
import asyncio
import logging

logging.basicConfig(level=logging.INFO)
bot = Bot(TOKEN)
dp = Dispatcher()

async def main():
    dp.include_router(router)
    print("started")
    await dp.start_polling(bot)


if __name__ == "__main__":
    asyncio.run(main())
