from binance.exceptions import BinanceAPIException, BinanceRequestException
from .client import BinanceTestnetClient
from .logging_config import logger

class OrderManager:
    def __init__(self):
        try:
            self.api = BinanceTestnetClient().get_client()
        except Exception:
            self.api = None

    def execute_order(self, symbol: str, side: str, order_type: str, quantity: float, price: float = None, stopPrice: float = None) -> dict:
        """
        Executes a futures order on Binance Testnet.
        """
        if not self.api:
            return {"status": "error", "message": "API Client not initialized. Check credentials."}

        params = {
            'symbol': symbol,
            'side': side,
            'type': order_type,
            'quantity': quantity,
        }

        if price and order_type in ["LIMIT", "STOP_MARKET"]:
            params['price'] = price
            if order_type == "LIMIT":
                params['timeInForce'] = 'GTC'
                
        if stopPrice and order_type == "STOP_MARKET":
            params['stopPrice'] = stopPrice

        logger.info(f"Attempting to place {order_type} order: {params}")

        try:
            # We must use futures_create_order for USDT-M Futures
            response = self.api.futures_create_order(**params)
            
            logger.info(f"Order Success! Response: {response}")
            return {
                "status": "success",
                "orderId": response.get('orderId'),
                "executedQty": response.get('executedQty'),
                "avgPrice": response.get('avgPrice', price),
                "full_response": response
            }

        except BinanceAPIException as e:
            logger.error(f"Binance API Exception: {e.status_code} - {e.message}")
            return {"status": "error", "message": f"API Error: {e.message}"}
        except BinanceRequestException as e:
            logger.error(f"Binance Request Exception: {e}")
            return {"status": "error", "message": f"Network Error: {e}"}
        except Exception as e:
            logger.error(f"Unexpected Exception: {e}")
            return {"status": "error", "message": f"System Error: {str(e)}"}
