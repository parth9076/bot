import logging
from binance import Client
from binance.exceptions import BinanceAPIException, BinanceOrderException

logging.basicConfig(
    filename="bot.log",
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)

class BasicBot:
    def __init__(self, api_key, api_secret, testnet=True):
        self.client = Client(api_key, api_secret)
        if testnet:
            self.client.FUTURES_URL = "https://testnet.binancefuture.com/fapi"

    def place_market_order(self, symbol, side, quantity):
        try:
            order = self.client.futures_create_order(
                symbol=symbol,
                side=side,
                type="MARKET",
                quantity=quantity
            )
            logging.info(order)
            return order
        except (BinanceAPIException, BinanceOrderException) as e:
            logging.error(e)
            return None

    def place_limit_order(self, symbol, side, quantity, price):
        try:
            order = self.client.futures_create_order(
                symbol=symbol,
                side=side,
                type="LIMIT",
                timeInForce="GTC",
                quantity=quantity,
                price=price
            )
            logging.info(order)
            return order
        except (BinanceAPIException, BinanceOrderException) as e:
            logging.error(e)
            return None

    def place_stop_limit(self, symbol, side, quantity, price, stop_price):
        try:
            order = self.client.futures_create_order(
                symbol=symbol,
                side=side,
                type="STOP",
                quantity=quantity,
                price=price,
                stopPrice=stop_price,
                timeInForce="GTC"
            )
            logging.info(order)
            return order
        except (BinanceAPIException, BinanceOrderException) as e:
            logging.error(e)
            return None

def main():
    api_key = input("Enter API Key: ").strip()
    api_secret = input("Enter API Secret: ").strip()

    bot = BasicBot(api_key, api_secret, testnet=True)

    symbol = input("Symbol (e.g., BTCUSDT): ").upper()
    side = input("Side (BUY/SELL): ").upper()
    order_type = input("Order Type (MARKET / LIMIT / STOP): ").upper()
    quantity = float(input("Quantity: "))

    if order_type == "MARKET":
        result = bot.place_market_order(symbol, side, quantity)
    elif order_type == "LIMIT":
        price = input("Limit Price: ")
        result = bot.place_limit_order(symbol, side, quantity, price)
    elif order_type == "STOP":
        price = input("Limit Price: ")
        stop_price = input("Stop Price: ")
        result = bot.place_stop_limit(symbol, side, quantity, price, stop_price)
    else:
        print("Invalid order type")
        return

    if result:
        print("Order Successful")
        print("Order ID:", result["orderId"])
        print("Status:", result["status"])
    else:
        print("Order Failed. Check logs.")

if __name__ == "__main__":
    main()
