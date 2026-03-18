from binance.client import Client

def get_client(api_key: str, api_secret: str):
    return Client(api_key, api_secret, testnet=True)