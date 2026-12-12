import os
from dotenv import load_dotenv

import asyncio
import logging

from apify_client import ApifyClientAsync

load_dotenv()

client = ApifyClientAsync(token=os.getenv("APIFY_API_KEY"))

async def scrape_all_queries(queries: list[str], max_items: int = 3) -> list[dict]:
    # Request
    run_data = {
        "mode": "products",
        "queries": queries,
        "maxItems": max_items * len(queries),
        "inStockOnly": True,
        "sort": "popular",
        "scrapeProductDetails": False,
        "deliveryCity": "moscow",
        "currency": "rub"
    }

    # Start pars
    run = await client.actor("memo23/wildberries-scraper").call(
        run_input=run_data,
        memory_mbytes=128,
    )

    clean_result = []
    async for item in client.dataset(run.default_dataset_id).iterate_items():
        clean_result.append({
            "id": item.get("id") or item.get("productId"),
            "title": item.get("name") or item.get("title"),
            "price": item.get("priceSale") or item.get("priceBasic"),
            "rating": item.get("rating"),
            "url": item.get("url"),
        })
    
    return clean_result