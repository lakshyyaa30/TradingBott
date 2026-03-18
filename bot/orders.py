import logging


def place_order(client, symbol, side, order_type, quantity, price=None, stop_price=None):
    try:
        logging.info(f"""
--- ORDER REQUEST ---
Symbol: {symbol}
Side: {side}
Type: {order_type}
Quantity: {quantity}
Price: {price}
Stop Price: {stop_price}
""")

        if order_type == "MARKET":
            order = client.futures_create_order(
                symbol=symbol,
                side=side,
                type="MARKET",
                quantity=quantity
            )

        elif order_type == "LIMIT":
            order = client.futures_create_order(
                symbol=symbol,
                side=side,
                type="LIMIT",
                quantity=quantity,
                price=price,
                timeInForce="GTC"
            )

        elif order_type == "STOP_LIMIT":
            # ✅ Correct way for Binance Futures
            order = client.futures_create_order(
                symbol=symbol,
                side=side,
                type="STOP",   # IMPORTANT
                quantity=quantity,
                price=price,
                stopPrice=stop_price,
                timeInForce="GTC"
            )

        else:
            raise ValueError("Unsupported order type")

        logging.info(f"""
--- ORDER RESPONSE ---
OrderID: {order.get('orderId')}
Status: {order.get('status')}
ExecutedQty: {order.get('executedQty')}
AvgPrice: {order.get('avgPrice')}
""")

        return order

    except Exception as e:
        logging.error(f"ERROR OCCURRED: {str(e)}", exc_info=True)
        raise