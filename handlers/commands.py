from aiogram import Router, F, Bot
from aiogram.filters import CommandStart
from aiogram.types import Message, CallbackQuery
from aiogram.fsm.context import FSMContext

from keyboards.inline import get_main_menu

commands_router = Router()

@commands_router.message(CommandStart())
async def cmd_start(message: Message):
    # Delete user text to not clotter up the chat
    await message.delete()
    
    await message.answer(
        f"Hello, {message.from_user.first_name}!",
        reply_markup=get_main_menu()
    )