from aiogram import types, F, Router
from aiogram.filters import Command

router = Router()

@router.message(Command("start"))
async def start(message: types.Message):
    await message.reply("salom")

@router.message(F.photo | F.sticker)
async def get_photo(message: types.Message):
    if message.photo:
        await message.answer("zebo ast")
    elif message.sticker:
        await message.answer(f"{message.sticker.file_id}")