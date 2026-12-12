Wildberries AI Shopping Assistant

A Telegram bot powered by Google Gemini and Apify that helps users find the best products on Wildberries based on natural language requests.

How It Works

1. Query Generation: The user describes what they are looking for in plain text. Google Gemini analyzes the request (considering trends, seasonality, and parameters) and generates 3 targeted search queries.
2. Marketplace Parsing: The bot sends these queries to the Wildberries scraper via Apify API to fetch relevant, in-stock products with ratings and prices.
3. AI Curation: Gemini evaluates the scraped items and selects the top 3 matches, returning a formatted summary with links and explanations directly in Telegram.

Tech Stack

• Language: Python 3.10+
• Telegram Framework: Aiogram 3.x (with FSM)
• AI / LLM: Google GenAI SDK (gemini-3.6-flash with Structured Outputs)
• Web Scraping: Apify Client (memo23/wildberries-scraper)

Installation & Setup


1. Clone the repository

bash
git clone https://github.com/your-username/your-repo-name.git
cd your-repo-name
Use code with caution.

2. Create and activate a virtual environment

bash
python -m venv venv
# For Linux/macOS:
source venv/bin/activate
# For Windows:
venv\Scripts\activate
Use code with caution.

3. Install dependencies

bash
pip install -r requirements.txt
Use code with caution.

4. Configure environment variables

Create a .env file in the root directory based on .env.example:
bash
cp .env.example .env
Use code with caution.
Fill in your API keys inside .env:
env
BOT_TOKEN=your_telegram_bot_token
APIFY_API_KEY=your_apify_api_key
GEMINI_API_KEY=your_google_gemini_api_key
Use code with caution.

5. Run the bot

bash
python main.py
Use code with caution.

Future Improvements

• Add user profile preferences (size, budget, favorite brands).
• Implement product comparison and price tracking.
• Add inline pagination for viewing more search results.