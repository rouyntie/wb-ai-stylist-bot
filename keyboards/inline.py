from aiogram.types import InlineKeyboardButton, InlineKeyboardMarkup

def get_main_menu() -> InlineKeyboardMarkup: 
    buttons = [
        [InlineKeyboardButton(text="Find clothes", callback_data="find")]
    ]

    return InlineKeyboardMarkup(inline_keyboard=buttons)