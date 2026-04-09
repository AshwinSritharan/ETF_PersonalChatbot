import streamlit as st
import stockbot_helpers as helpers
import pandas as pd
import yfinance as yf


import sys
print(sys.executable)

# App Page Config (makes it look good on mobile)
st.set_page_config(page_title="M4 Market Bot", page_icon="📈", layout="centered")

st.title("🚀 M4 AI Market Intelligence")
st.write("Local AI Analysis running on Mac mini")

TICKERS = {
    "Broadcom": "AVGO", "Apple": "AAPL", "Nvidia": "NVDA",
    "S&P 500": "SPY", "TSMC": "TSM", "Vanguard FTSE": "VWRL.AS"
}

# Add a "Refresh" button
if st.button('Update Market Analysis'):
    for name, symbol in TICKERS.items():
        with st.expander(f"Analyzing {name} ({symbol})", expanded=True):
            try:
                # 1. Fetch Data
                price, change, news = helpers.get_market_data(symbol)

                # 2. Display Price Stats
                col1, col2 = st.columns(2)
                col1.metric("Price", f"${price:.2f}")
                col2.metric("Change", f"{change:+.2f}%", delta_color="normal")

                # 3. AI Analysis
                with st.spinner('AI is thinking...'):
                    analysis = helpers.analyze_with_local_ai(name, price, change, news)
                st.info(analysis)

            except Exception as e:
                st.error(f"Error: {e}")
else:
    st.write("Tap the button above to start the AI scan.")
