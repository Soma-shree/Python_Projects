import argparse
from bot.client import BinanceClient
from bot.orders import OrderExecutor
from bot.simulator import SimulatedTrader
from bot.validators import *
from bot.logging_config import setup_logging


def main():
    setup_logging()

    parser = argparse.ArgumentParser(description="Simple Trading Bot")

    parser.add_argument("--symbol", required=True)
    parser.add_argument("--side", required=True)
    parser.add_argument("--type", required=True)
    parser.add_argument("--quantity", required=True)
    parser.add_argument("--price", required=False)
    parser.add_argument("--mode", default="test", help="test or live")

    args = parser.parse_args()

    try:
        #  Validate inputs
        symbol = args.symbol.upper()
        side = validate_side(args.side.upper())
        order_type = validate_order_type(args.type.upper())
        quantity = validate_quantity(args.quantity)
        price = validate_price(args.price, order_type)

        mode = args.mode.lower()

        if mode not in ["test", "live"]:
            raise ValueError("Mode must be 'test' or 'live'")

        #  Print order summary
        print("\n Order Summary:")
        print(f"Symbol: {symbol}")
        print(f"Side: {side}")
        print(f"Type: {order_type}")
        print(f"Quantity: {quantity}")
        if price:
            print(f"Price: {price}")

        #  Mode selection with fallback
        if mode == "live":
            print("\n Attempting LIVE mode...")
            try:
                client = BinanceClient().get_client()
                trader = OrderExecutor(client)
                print(" Connected to Binance Testnet")
            except Exception as e:
                print("\n Live mode unavailable. Switching to simulation.")
                print(f"Reason: {str(e)}")
                trader = SimulatedTrader()
                mode = "test"
        else:
            trader = SimulatedTrader()
            print("\n Running in TEST (Simulation) mode")

        #  Execute order
        if order_type == "MARKET":
            response = trader.place_market_order(symbol, side, quantity)
        else:
            response = trader.place_limit_order(symbol, side, quantity, price)

        #  Output result
        if response:
            print("\n Order Successful!")
            print(f"Order ID: {response.get('orderId')}")
            print(f"Status: {response.get('status')}")
            print(f"Executed Qty: {response.get('executedQty')}")
            print(f"Avg Price: {response.get('avgPrice', 'N/A')}")
        else:
            print("\n Order Failed.")
            if mode == "live":
                print("👉 Tip: Try running in simulation mode using --mode test")
            print("👉 Check logs for details.")

    except Exception as e:
        print(f"\n Error: {str(e)}")


if __name__ == "__main__":
    main()