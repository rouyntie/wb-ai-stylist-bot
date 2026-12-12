from aiogram import Router, F, Bot
from aiogram.filters import CommandStart
from aiogram.types import Message, CallbackQuery
from aiogram.fsm.context import FSMContext

from states.user_states import UserForm

callbacks_router = Router()

@callbacks_router.callback_query(F.data == "find")
async def ask_find(callback: CallbackQuery, state: FSMContext):
    # Get object (message)
    message = await callback.message.edit_text(
        text = "What find today?"
    )

    # Save id of message from bot
    await state.update_data(bot_message_id=message.message_id)
    # Update state
    await state.set_state(UserForm.waiting_for_text)
    # Response
    await callback.answer()