import os
from binance.client import Client
from binance.exceptions import BinanceAPIException, BinanceRequestException
from dotenv import load_dotenv

from .logging_config import logger

load_dotenv()

class BinanceTestnetClient:
    """Wrapper around the python-binance client tailored for the Futures Testnet."""

    def __init__(self):
        api_key = os.getenv("BINANCE_API_KEY")
        api_secret = os.getenv("BINANCE_API_SECRET")

        if not api_key or not api_secret:
            logger.error("API credentials missing in environment variables.")
            raise ValueError("Please set BINANCE_API_KEY and BINANCE_API_SECRET in a .env file.")

        try:
            self.client = Client(api_key, api_secret, testnet=True)
            # Crucial: Override the base endpoints for the Futures module
            self.client.FUTURES_TESTNET_URL = 'https://testnet.binancefuture.com/fapi'
            logger.info("Binance Futures Testnet client initialized.")
        except Exception as e:
            logger.error(f"Failed to initialize Binance Client: {str(e)}")
            raise

    def get_client(self) -> Client:
        return self.client
