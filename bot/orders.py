import logging
from typing import Any, Dict, Optional

from .client import BinanceFuturesClient


logger = logging.getLogger(__name__)


def place_order(
    client: BinanceFuturesClient,
    symbol: str,
    side: str,
    order_type: str,
    quantity: float,
    price: Optional[float] = None,
) -> Dict[str, Any]:
    """
    High-level order placement function.

    - Logs request payload and API response.
    - Normalizes the response to a clean dictionary.
    """
    request_payload = {
        "symbol": symbol,
        "side": side,
        "type": order_type,
        "quantity": quantity,
        "price": price,
    }

    logger.info("Order request payload: %s", request_payload)

    raw_response = client.place_order(
        symbol=symbol,
        side=side,
        order_type=order_type,
        quantity=quantity,
        price=price,
    )

    logger.info("Order API response: %s", raw_response)

    # Normalize response
    normalized = {
        "orderId": raw_response.get("orderId"),
        "status": raw_response.get("status"),
        "executedQty": raw_response.get("executedQty"),
    }

    # avgPrice is not always present; attempt to map it gracefully
    avg_price: Optional[str] = None
    if "avgPrice" in raw_response:
        avg_price = raw_response.get("avgPrice")
    elif "price" in raw_response and raw_response.get("status") == "FILLED":
        # Some responses may only contain "price"; this is a fallback.
        avg_price = raw_response.get("price")

    if avg_price is not None:
        normalized["avgPrice"] = avg_price

    return normalized

