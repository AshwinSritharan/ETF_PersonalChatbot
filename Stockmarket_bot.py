import stockbot_helpers as helpers
import time

TICKERS = {
    "Broadcom": "AVGO",
    "Apple": "AAPL",
    "Nvidia": "NVDA",
    "S&P 500": "SPY",
    "TSMC": "TSM"  # Added this since you mentioned it earlier
}

print("--- M4 Local AI Market Report (8GB Optimized) ---")
for name, symbol in TICKERS.items():
    try:
        # 1. Fetch data
        price, change, news = helpers.get_market_data(symbol)
        print(f"\n[+] Analyzing {name} ({symbol})...")

        # 2. AI Analysis
        analysis = helpers.analyze_with_local_ai(name, price, change, news)

        # 3. Output
        print(f"PRICE: ${price:.2f} ({change:+.2f}%)")
        print(f"AI ANALYSIS:\n{analysis.strip()}")
        print("-" * 40)

        # Give the M4 a 2-second breather to clear RAM/Cache
        time.sleep(2)

    except Exception as e:
        print(f"[-] Error with {name}: {e}")