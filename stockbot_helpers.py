import yfinance as yf
import ollama
import pandas as pd

def get_market_data(symbol):
    ticker = yf.Ticker(symbol)

    # FIX 1: Fetch 5 days to ensure we have enough data points for a 'change' calculation
    # group_by='column' helps prevent the Multi-Index error in newer yfinance versions
    df = ticker.history(period="5d", interval="1d")

    if df.empty:
        raise ValueError(f"No data found for {symbol}. Check your internet or ticker symbol.")

    # FIX 2: Handle Multi-Index columns if they exist
    if isinstance(df.columns, pd.MultiIndex):
        df.columns = df.columns.get_level_values(0)

    current_price = df['Close'].iloc[-1]
    prev_price = df['Close'].iloc[-2]
    change_pct = ((current_price - prev_price) / prev_price) * 100

    # FIX 3: News formatting has changed; extracting titles safely
    raw_news = ticker.news
    headlines = [item.get('title', 'No Title') for item in raw_news[:3]]

    return current_price, change_pct, headlines


def analyze_with_local_ai(name, price, change, news):
    # Use Llama 3.2 (3B) - best for 8GB RAM
    model_name = "llama3.2:3b"

    news_str = " | ".join(news)
    prompt = f"""
    Analyze {name} ({'UP' if change > 0 else 'DOWN'} {change:.2f}%).
    Price: ${price:.2f}. 
    News: {news_str}.
    Briefly explain the move and any geopolitical/chip-market impact (US/China/Taiwan).
    """

    # FIX 4: Ensure you are using the correct Ollama dictionary response
    response = ollama.generate(model=model_name, prompt=prompt)
    return response['response']
