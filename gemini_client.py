import json
import os
from dotenv import load_dotenv
from google import genai
from google.genai import types

import httpx

load_dotenv()

client = genai.Client(api_key=os.getenv("GEMINI_API_KEY"))

FAST_CONFIG_BASE = {
    "thinking_config": types.ThinkingConfig(thinking_level="medium"),
    "automatic_function_calling": types.AutomaticFunctionCallingConfig(
        disable=True
    ),
}

SYSTEM_PROMPT_RESULT = """
Pick 3 best products from the provided list (total response up to 1000 characters).
Evaluate products based on the photos, for more precise result (use "image_urls"). 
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
    print(response.text)
    return json.loads(response.text)["queries"]


async def get_result(user_request: str, products: list[dict]) -> str:
    prompt = [f"User request: {user_request}\nProducts:"]

    async with httpx.AsyncClient() as http_client:
        for item in products:
            product_text = (
                    f"Articul: {item.get("id")} | title: {item.get("title")}",
                    f"price: {item.get("price")} | rating: {item.get("rating")}",
                    f"url: {item.get("url")}"
                )
            prompt.append(product_text)

            image_url = item.get("image_url")
            if image_url:
                try:
                    img_resp = await http_client.get(image_url, timeout=10.0)
                    img_resp.raise_for_status()
                    mime_type = img_resp.headers.get("content-type", "image/jpeg")

                    prompt.append(
                        types.Part.from_bytes(
                            data=img_resp.content,
                            mime_type=mime_type
                        )
                    )
                except Exception as e:
                    print(f"Failed to download a photo: {image_url}: {e}")
    
    print(prompt)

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
