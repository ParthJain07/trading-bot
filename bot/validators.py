def validate_inputs(symbol: str, side: str, order_type: str, quantity: float, price: float = None):

    if not symbol or not symbol.isalnum():
        raise ValueError(f"Invalid symbol '{symbol}'. Must be alphanumeric like BTCUSDT.")

    side = side.upper()
    if side not in ["BUY", "SELL"]:
        raise ValueError(f"Invalid side '{side}'. Must be BUY or SELL.")

    order_type = order_type.upper()
    if order_type not in ["MARKET", "LIMIT"]:
        raise ValueError(f"Invalid order type '{order_type}'. Must be MARKET or LIMIT.")

    if quantity <= 0:
        raise ValueError(f"Quantity must be greater than 0. Got {quantity}.")

    if order_type == "LIMIT":
        if price is None or price <= 0:
            raise ValueError("Price is required and must be > 0 for LIMIT orders.")

    return symbol.upper(), side, order_type, quantity, price
