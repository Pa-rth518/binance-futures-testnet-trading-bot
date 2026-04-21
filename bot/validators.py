from typing import Optional


def validate_symbol(symbol: str) -> str:
    """
    Validate trading symbol.

    Requirements:
    - Uppercase
    - Ends with "USDT"
    """
    if not symbol:
        raise ValueError("Symbol is required.")

    symbol = symbol.strip().upper()

    if not symbol.endswith("USDT"):
        raise ValueError('Symbol must end with "USDT" (USDT-margined futures).')

    if len(symbol) <= 4:
        raise ValueError("Symbol is too short to be a valid trading pair.")

    return symbol


def validate_side(side: str) -> str:
    """
    Validate order side.

    Allowed values: BUY, SELL
    """
    if not side:
        raise ValueError("Side is required.")

    side_upper = side.strip().upper()
    if side_upper not in {"BUY", "SELL"}:
        raise ValueError('Side must be either "BUY" or "SELL".')

    return side_upper


def validate_order_type(order_type: str) -> str:
    """
    Validate order type.

    Allowed values: MARKET, LIMIT
    """
    if not order_type:
        raise ValueError("Order type is required.")

    order_type_upper = order_type.strip().upper()
    if order_type_upper not in {"MARKET", "LIMIT"}:
        raise ValueError('Order type must be either "MARKET" or "LIMIT".')

    return order_type_upper


def validate_quantity(quantity: str) -> float:
    """
    Validate order quantity.

    Requirements:
    - Convertible to float
    - Strictly positive
    """
    if quantity is None:
        raise ValueError("Quantity is required.")

    try:
        qty_value = float(quantity)
    except (TypeError, ValueError) as exc:
        raise ValueError("Quantity must be a valid number.") from exc

    if qty_value <= 0:
        raise ValueError("Quantity must be a positive number.")

    return qty_value


def validate_price(price: Optional[str], order_type: str) -> Optional[float]:
    """
    Validate price for the given order type.

    - For LIMIT orders: price is required and must be a positive float.
    - For MARKET orders: price must be None.
    """
    order_type_upper = validate_order_type(order_type)

    if order_type_upper == "MARKET":
        if price is not None:
            raise ValueError("Price must not be provided for MARKET orders.")
        return None

    # LIMIT order
    if price is None:
        raise ValueError("Price is required for LIMIT orders.")

    try:
        price_value = float(price)
    except (TypeError, ValueError) as exc:
        raise ValueError("Price must be a valid number.") from exc

    if price_value <= 0:
        raise ValueError("Price must be a positive number.")

    return price_value

