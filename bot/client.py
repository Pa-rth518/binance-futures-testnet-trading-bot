import logging
import os
from typing import Any, Dict, Optional

from binance.client import Client
from binance.exceptions import BinanceAPIException, BinanceRequestException
from .logging_config import setup_logging

logger = logging.getLogger(__name__)


class BinanceFuturesClientError(Exception):
    """Base exception for BinanceFuturesClient-related errors."""


class BinanceFuturesClient:
    """
    Thin wrapper around the python-binance USDT-M futures client configured for testnet.
    """

    TESTNET_BASE_URL = "https://testnet.binancefuture.com"

    def __init__(
        self,
        api_key_env: str = "API_KEY",
        api_secret_env: str = "API_SECRET",
    ) -> None:
        setup_logging()

        api_key = os.getenv(api_key_env)
        api_secret = os.getenv(api_secret_env)

        if not api_key or not api_secret:
            raise BinanceFuturesClientError(
                "Missing API credentials. Please set API_KEY and API_SECRET."
            )

        logger.info("Initializing Binance Futures client (testnet)")

        self._client = Client(api_key, api_secret)
        # 🔥 IMPORTANT: point futures client to TESTNET
        self._client.FUTURES_URL = self.TESTNET_BASE_URL

    def place_order(
        self,
        symbol: str,
        side: str,
        order_type: str,
        quantity: float,
        price: Optional[float] = None,
        time_in_force: str = "GTC",
    ) -> Dict[str, Any]:
        params: Dict[str, Any] = {
            "symbol": symbol,
            "side": side.upper(),
            "type": order_type.upper(),
            "quantity": quantity,
            # Ask Binance for a richer payload than ACK so required fields
            # (orderId/status/executedQty) are available in output and logs.
            "newOrderRespType": "RESULT",
        }

        if order_type.upper() == "LIMIT":
            if price is None:
                raise BinanceFuturesClientError(
                    "Price must be provided for LIMIT orders."
                )
            params["price"] = price
            params["timeInForce"] = time_in_force

        logger.info("Placing futures order: %s", params)

        try:
            response = self._client.futures_create_order(**params)
            logger.info("Order placed successfully: %s", response)
            return response

        except BinanceAPIException as exc:
            logger.error("Binance API error: %s", exc, exc_info=True)
            raise BinanceFuturesClientError(
                f"Binance API error: {exc.message}"
            ) from exc

        except BinanceRequestException as exc:
            logger.error("Binance request error: %s", exc, exc_info=True)
            raise BinanceFuturesClientError(
                f"Binance request error: {exc}"
            ) from exc

        except Exception as exc:
            logger.exception("Unexpected error while placing order")
            raise BinanceFuturesClientError(
                f"Unexpected error: {exc}"
            ) from exc
