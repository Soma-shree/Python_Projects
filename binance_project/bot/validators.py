def validate_side(side):
    if side not in ["BUY", "SELL"]:
        raise ValueError("Side must be BUY or SELL")
    return side


def validate_order_type(order_type):
    if order_type not in ["MARKET", "LIMIT", "STOP"]:
        raise ValueError("Order type must be MARKET, LIMIT, or STOP")
    return order_type


def validate_quantity(qty):
    qty = float(qty)
    if qty <= 0:
        raise ValueError("Quantity must be greater than 0")
    return qty


def validate_price(price, order_type):
    if order_type == "LIMIT":
        if price is None:
            raise ValueError("Price is required for LIMIT orders")
        price = float(price)
        if price <= 0:
            raise ValueError("Price must be greater than 0")
        return price
    return None

def validate_stop_price(stop_price, order_type):
    if order_type == "STOP":
        if stop_price is None:
            raise ValueError("Stop price required for STOP order")
        stop_price = float(stop_price)
        if stop_price <= 0:
            raise ValueError("Stop price must be > 0")
        return stop_price
    return None