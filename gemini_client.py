import json
import os
from dotenv import load_dotenv
from google import genai
from google.genai import types

load_dotenv()

client = genai.Client(api_key=os.getenv("GEMINI_API_KEY"))

# Общий конфиг без размышлений для максимальной скорости ответа
FAST_CONFIG_BASE = {
    "thinking_config": types.ThinkingConfig(thinking_budget=0),
    "automatic_function_calling": types.AutomaticFunctionCallingConfig(
        disable=True
    ),
}

SYSTEM_PROMPT_RESULT = """
Pick 3 best products from the provided list (total response up to 1000 characters).
For each product write:
- Title, price and link/article
- Short reason why it fits the user's request

Write in the same language as the user's request.
Format with Telegram HTML ONLY: <b>, <i>, <u>, <s>, <code>, <pre>, <a href="...">, <blockquote>.
NEVER use <p>, <br>, <div>, <h1>-<h6>, <ul>, <li>, <hr>. Use \\n for line breaks and emojis/dashes for lists.
Do not wrap output in ```html markdown blocks.
""".strip()


async def get_queries(user_queries: str) -> list[str]:
    response = await client.aio.models.generate_content(
        model="gemini-3.6-flash",
        contents=f"Generate 3 marketplace search queries for: {user_queries}. Consider trends and parameters.",
        config=types.GenerateContentConfig(
            **FAST_CONFIG_BASE,
            response_mime_type="application/json",
            response_schema={
                "type": "OBJECT",
                "properties": {
                    "queries": {
                        "type": "ARRAY",
                        "items": {"type": "STRING"},
                    }
                },
                "required": ["queries"],
            },
        ),
    )
    return json.loads(response.text)["queries"]


async def get_result(user_request: str, cards: list[dict]) -> str:
    prompt = f"User request: {user_request}\nProducts: {json.dumps(cards, ensure_ascii=False)}"

    response = await client.aio.models.generate_content(
        model="gemini-3.6-flash",
        contents=prompt,
        config=types.GenerateContentConfig(
            **FAST_CONFIG_BASE,
            system_instruction=SYSTEM_PROMPT_RESULT,
            temperature=0.4,
        ),
    )

    return response.text
