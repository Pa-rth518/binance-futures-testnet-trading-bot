"""
Trading bot package for interacting with Binance Futures Testnet (USDT-M).

This package exposes a simple, production-ready interface for placing
orders via the Binance Futures testnet using the python-binance library.
"""

from .client import BinanceFuturesClient

__all__ = ["BinanceFuturesClient"]

