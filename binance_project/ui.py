import streamlit as st
from bot.client import BinanceClient
from bot.orders import OrderExecutor
from bot.simulator import SimulatedTrader
from bot.validators import *

st.set_page_config(page_title="Trading Bot", layout="centered")

st.title("📈 Simple Trading Bot")
st.write("Place Market, Limit, and Stop-Limit Orders")

# Inputs
symbol = st.text_input("Symbol", "BTCUSDT")
side = st.selectbox("Side", ["BUY", "SELL"])
order_type = st.selectbox("Order Type", ["MARKET", "LIMIT", "STOP"])
quantity = st.number_input("Quantity", min_value=0.0001, value=0.01)

price = None
stop_price = None

if order_type in ["LIMIT", "STOP"]:
    price = st.number_input("Limit Price", min_value=0.0, value=60000.0)

if order_type == "STOP":
    stop_price = st.number_input("Stop Price", min_value=0.0, value=61000.0)

mode = st.selectbox("Mode", ["test", "live"])

# Button
if st.button("Place Order"):

    try:
        # Validate
        symbol = symbol.upper()
        side = validate_side(side)
        order_type = validate_order_type(order_type)
        quantity = validate_quantity(quantity)
        price = validate_price(price, order_type)
        stop_price = validate_stop_price(stop_price, order_type)

        # Mode selection
        if mode == "live":
            try:
                client = BinanceClient().get_client()
                trader = OrderExecutor(client)
                st.success("Connected to Binance Testnet")
            except Exception as e:
                st.warning("Live mode failed. Switching to simulation.")
                trader = SimulatedTrader()
        else:
            trader = SimulatedTrader()
            st.info("Running in Simulation Mode")

        # Execute
        if order_type == "MARKET":
            response = trader.place_market_order(symbol, side, quantity)

        elif order_type == "LIMIT":
            response = trader.place_limit_order(symbol, side, quantity, price)

        elif order_type == "STOP":
            response = trader.place_stop_limit_order(symbol, side, quantity, price, stop_price)

        # Output
        if response:
            st.success("Order Placed Successfully!")
            st.write(response)
        else:
            st.error("Order Failed. Check logs.")

    except Exception as e:
        st.error(f"Error: {str(e)}")