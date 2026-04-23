from enum import Enum
import re

class OrderSide(str, Enum):
    BUY = "BUY"
    SELL = "SELL"

class OrderType(str, Enum):
    MARKET = "MARKET"
    LIMIT = "LIMIT"
    STOP_MARKET = "STOP_MARKET"

def validate_symbol(symbol: str) -> str:
    """Validates that a symbol looks roughly like a standard crypto pairing."""
    symbol = symbol.upper()
    if not re.match(r"^[A-Z0-9]{3,15}$", symbol):
        raise ValueError(f"Invalid symbol format: {symbol}")
    return symbol

def validate_quantity(qty: float) -> float:
    """Ensures quantity is positive."""
    if qty <= 0:
        raise ValueError("Quantity must be greater than zero.")
    return qty

def validate_price(price: float) -> float:
    """Ensures price is positive."""
    if price is not None and price <= 0:
        raise ValueError("Price must be greater than zero.")
    return price
