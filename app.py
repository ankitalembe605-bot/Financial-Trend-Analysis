import streamlit as st
import yfinance as yf
import pandas as pd
import plotly.graph_objects as go
from src.indicators import add_indicators

st.set_page_config(page_title="Financial Trend Analysis", layout="wide")

st.title("📈 Financial Trend Analysis Dashboard")

ticker = st.text_input("Stock Symbol", "RELIANCE.NS")

if st.button("Analyze"):
    df = yf.download(ticker, period="5y", auto_adjust=True)

    if len(df) == 0:
        st.error("No data found.")
    else:
        df = add_indicators(df)

        st.subheader("Price Trend")

        fig = go.Figure()
        fig.add_trace(go.Scatter(x=df.index, y=df["Close"], name="Close"))
        fig.add_trace(go.Scatter(x=df.index, y=df["MA20"], name="MA20"))
        fig.add_trace(go.Scatter(x=df.index, y=df["MA50"], name="MA50"))
        st.plotly_chart(fig, width="stretch")
        latest = df.iloc[-1]

        ma20 = float(latest["MA20"].iloc[0]) if hasattr(latest["MA20"], "iloc") else float(latest["MA20"])
        ma50 = float(latest["MA50"].iloc[0]) if hasattr(latest["MA50"], "iloc") else float(latest["MA50"])

        signal = "BUY" if ma20 > ma50 else "SELL"

        col1, col2, col3 = st.columns(3)
        rsi = float(latest["RSI"].iloc[0]) if hasattr(latest["RSI"], "iloc") else float(latest["RSI"])
        macd = float(latest["MACD"].iloc[0]) if hasattr(latest["MACD"], "iloc") else float(latest["MACD"])

        col1.metric("RSI", round(rsi, 2))
        col2.metric("MACD", round(macd, 2))
        col3.metric("Signal", signal)

        st.dataframe(df.tail())
