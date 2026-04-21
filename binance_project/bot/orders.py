import logging

class OrderExecutor:
    def __init__(self, client):
        self.client = client

    def place_market_order(self, symbol, side, quantity):
        try:
            response = self.client.futures_create_order(
                symbol=symbol,
                side=side,
                type="MARKET",
                quantity=quantity
            )
            logging.info(f"[LIVE] Market Order Response: {response}")
            return response

        except Exception as e:
            logging.error(f"[LIVE] Market Order Failed: {str(e)}")
            return None

    def place_stop_limit_order(self, symbol, side, quantity, price, stop_price):
        try:
            response = self.client.futures_create_order(
                symbol=symbol,
                side=side,
                type="STOP",  # Binance uses STOP for stop-limit
                quantity=quantity,
                price=price,
                stopPrice=stop_price,
                timeInForce="GTC"
            )
            logging.info(f"[LIVE] Stop-Limit Order Response: {response}")
            return response

        except Exception as e:
            logging.error(f"[LIVE] Stop-Limit Order Failed: {str(e)}")
            print(f"\n LIVE STOP ORDER ERROR: {str(e)}")
            return None