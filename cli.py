import logging
from bot.client import get_client
from bot.orders import place_order
from bot.validators import validate_inputs
from bot.logging_config import setup_logger


def main():
    setup_logger()

    print("\n=== Binance Futures Testnet Trading Bot ===\n")

    # 🔐 API Input
    api_key = input("Enter API Key: ").strip()
    api_secret = input("Enter API Secret: ").strip()

    # 📊 Basic Inputs
    symbol = input("Enter Symbol (e.g., BTCUSDT): ").upper().strip()
    side = input("Enter Side (BUY/SELL): ").upper().strip()

    # 📌 Order Type Menu
    print("\nSelect Order Type:")
    print("1. MARKET")
    print("2. LIMIT")
    print("3. STOP_LIMIT")

    choice = input("Enter choice (1/2/3): ").strip()

    if choice == "1":
        order_type = "MARKET"
    elif choice == "2":
        order_type = "LIMIT"
    elif choice == "3":
        order_type = "STOP_LIMIT"
    else:
        print("❌ Invalid order type selection")
        return

    # 📦 Quantity
    try:
        quantity = float(input("Enter Quantity: "))
    except ValueError:
        print("❌ Quantity must be a number")
        return

    # 💰 Price inputs
    price = None
    stop_price = None

    if order_type in ["LIMIT", "STOP_LIMIT"]:
        try:
            price = float(input("Enter Price: "))
        except ValueError:
            print("❌ Price must be a number")
            return

    if order_type == "STOP_LIMIT":
        try:
            stop_price = float(input("Enter Stop Price: "))
        except ValueError:
            print("❌ Stop Price must be a number")
            return

    # 🚀 Execute Order
    try:
        validate_inputs(symbol, side, order_type, quantity, price, stop_price)

        client = get_client(api_key, api_secret)

        print("\n=== ORDER REQUEST ===")
        print(f"Symbol: {symbol}")
        print(f"Side: {side}")
        print(f"Type: {order_type}")
        print(f"Quantity: {quantity}")
        if price:
            print(f"Price: {price}")
        if stop_price:
            print(f"Stop Price: {stop_price}")

        order = place_order(
            client,
            symbol,
            side,
            order_type,
            quantity,
            price,
            stop_price
        )

        print("\n=== ORDER RESPONSE ===")
        print(f"Order ID: {order.get('orderId')}")
        print(f"Status: {order.get('status')}")
        print(f"Executed Qty: {order.get('executedQty')}")
        print(f"Avg Price: {order.get('avgPrice', 'N/A')}")

        print("\n✅ Order placed successfully!")

    except Exception as e:
        logging.error(f"ERROR: {str(e)}", exc_info=True)
        print("\n❌ Order failed:", str(e))


if __name__ == "__main__":
    main()