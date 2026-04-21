import random
import time
import logging

class SimulatedTrader:
    def __init__(self):
        pass

    def _generate_order_id(self):
        return random.randint(1000000, 9999999)

    # ✅ MARKET ORDER
    def place_market_order(self, symbol, side, quantity):
        time.sleep(1)

        price = round(random.uniform(30000, 65000), 2)

        response = {
            "orderId": self._generate_order_id(),
            "symbol": symbol,
            "side": side,
            "type": "MARKET",
            "status": "FILLED",
            "executedQty": quantity,
            "avgPrice": price
        }

        logging.info(f"[SIMULATION] Market Order: {response}")
        return response

    # ✅ LIMIT ORDER (THIS FIXES YOUR ERROR)
    def place_limit_order(self, symbol, side, quantity, price):
        time.sleep(1)

        filled = random.choice([True, False])

        response = {
            "orderId": self._generate_order_id(),
            "symbol": symbol,
            "side": side,
            "type": "LIMIT",
            "price": price,
            "status": "FILLED" if filled else "NEW",
            "executedQty": quantity if filled else 0,
            "avgPrice": price if filled else None
        }

        logging.info(f"[SIMULATION] Limit Order: {response}")
        return response

    # ✅ STOP-LIMIT ORDER
    def place_stop_limit_order(self, symbol, side, quantity, price, stop_price):
        time.sleep(1)

        triggered = random.choice([True, False])

        response = {
            "orderId": self._generate_order_id(),
            "symbol": symbol,
            "side": side,
            "type": "STOP_LIMIT",
            "stopPrice": stop_price,
            "price": price,
            "status": "FILLED" if triggered else "NEW",
            "executedQty": quantity if triggered else 0,
            "avgPrice": price if triggered else None
        }

        logging.info(f"[SIMULATION] Stop-Limit Order: {response}")
        return response