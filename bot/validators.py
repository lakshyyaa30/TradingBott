def validate_inputs(symbol, side, order_type, quantity, price=None, stop_price=None):
    # Validate symbol
    if not symbol or not isinstance(symbol, str):
        raise ValueError("Symbol must be a valid string (e.g., BTCUSDT)")

    # Validate side
    if side not in ["BUY", "SELL"]:
        raise ValueError("Side must be BUY or SELL")

    # Validate order type
    if order_type not in ["MARKET", "LIMIT", "STOP_LIMIT"]:
        raise ValueError("Order type must be MARKET, LIMIT, or STOP_LIMIT")

    # Validate quantity
    if quantity <= 0:
        raise ValueError("Quantity must be greater than 0")

    # LIMIT order validation
    if order_type == "LIMIT":
        if price is None:
            raise ValueError("Price is required for LIMIT orders")
        if price <= 0:
            raise ValueError("Price must be greater than 0")

    # STOP-LIMIT validation
    if order_type == "STOP_LIMIT":
        if price is None or stop_price is None:
            raise ValueError("Both price and stop_price are required for STOP_LIMIT")
        if price <= 0 or stop_price <= 0:
            raise ValueError("Price and stop_price must be greater than 0")

    return True