# Aiogram
from aiogram import Router, F, Bot
from aiogram.filters import CommandStart
from aiogram.types import Message, CallbackQuery
from aiogram.fsm.context import FSMContext

# FSM
from aiogram.fsm.state import State, StatesGroup

# Class of FSM
class UserForm(StatesGroup):
    waiting_for_text = State()