from aiogram import Router, Bot
from aiogram.types import Message
from aiogram.fsm.context import FSMContext

from gemini_client import get_queries, get_result
from apify_scraper import scrape_all_queries
from states.user_states import UserForm

import time
import logging

fsm_router = Router()

@fsm_router.message(UserForm.waiting_for_text)
async def process_find(message: Message, state: FSMContext, bot: Bot):
    data = await state.get_data()
    bot_message_id = data.get("bot_message_id")
    user_query = message.text

    # Delete user text to not clotter up the chat
    await message.delete()

    await bot.edit_message_text(
        chat_id=message.chat.id,
        message_id=bot_message_id,
        text="Подбираю поисковые запросы.."
    )

    # Timing 1
    t0 = time.monotonic()

    queries = await get_queries(user_query)

    await bot.edit_message_text(
        chat_id=message.chat.id,
        message_id=bot_message_id,
        text="Ищу подходящие вещи на Wildberries.."
    )

    # Timing 2
    t1 = time.monotonic()

    products = await scrape_all_queries(queries)
    
    await bot.edit_message_text(
            chat_id=message.chat.id,
            message_id=bot_message_id,
            text="Собираю лучшее из найденного.."
    )

    # Timing 3    
    t2 = time.monotonic()

    result = await get_result(user_query, products)

    # Timing 4    
    t3 = time.monotonic()

    # Measure timings for statistics
    logging.info(
    f"Timings: LLM1={t1-t0:.1f}s | Apify={t2-t1:.1f}s | LLM2={t3-t2:.1f}s"
    )

    await bot.edit_message_text(
        chat_id=message.chat.id,
        message_id=bot_message_id,
        parse_mode="HTML",
        text=result
    )

    await state.clear()
