import argparse
import sys
from typing import Any, Dict

from bot.client import BinanceFuturesClient, BinanceFuturesClientError
from bot.logging_config import setup_logging
from bot import orders
from bot import validators


def parse_args(argv: list[str]) -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description="Binance USDT-M Futures Testnet Trading Bot CLI"
    )
    parser.add_argument(
        "--symbol",
        required=True,
        help='Trading pair symbol, e.g., "BTCUSDT". Must end with "USDT".',
    )
    parser.add_argument(
        "--side",
        required=True,
        help='Order side, "BUY" or "SELL".',
    )
    parser.add_argument(
        "--type",
        dest="order_type",
        required=True,
        help='Order type, "MARKET" or "LIMIT".',
    )
    parser.add_argument(
        "--quantity",
        required=True,
        help="Order quantity as a positive number.",
    )
    parser.add_argument(
        "--price",
        required=False,
        help="Order price. Required for LIMIT orders, must be omitted for MARKET orders.",
    )

    return parser.parse_args(argv)


def validate_inputs(args: argparse.Namespace) -> Dict[str, Any]:
    symbol = validators.validate_symbol(args.symbol)
    side = validators.validate_side(args.side)
    order_type = validators.validate_order_type(args.order_type)
    quantity = validators.validate_quantity(args.quantity)
    price = validators.validate_price(args.price, order_type)

    return {
        "symbol": symbol,
        "side": side,
        "order_type": order_type,
        "quantity": quantity,
        "price": price,
    }


def main(argv: list[str] | None = None) -> int:
    setup_logging()

    if argv is None:
        argv = sys.argv[1:]

    try:
        args = parse_args(argv)
        validated = validate_inputs(args)
    except ValueError as exc:
        print(f"Input validation error: {exc}", file=sys.stderr)
        return 1

    print("Order request summary:")
    print(f"  Symbol     : {validated['symbol']}")
    print(f"  Side       : {validated['side']}")
    print(f"  Type       : {validated['order_type']}")
    print(f"  Quantity   : {validated['quantity']}")
    if validated["order_type"] == "LIMIT":
        print(f"  Price      : {validated['price']}")

    try:
        client = BinanceFuturesClient()
    except BinanceFuturesClientError as exc:
        print(f"Client initialization error: {exc}", file=sys.stderr)
        return 1

    try:
        response = orders.place_order(
            client=client,
            symbol=validated["symbol"],
            side=validated["side"],
            order_type=validated["order_type"],
            quantity=validated["quantity"],
            price=validated["price"],
        )
    except BinanceFuturesClientError as exc:
        print("Failed to place order.")
        print(f"Reason: {exc}", file=sys.stderr)
        return 1

    print("\nOrder response details:")
    for key, value in response.items():
        print(f"  {key}: {value}")

    print("\nOrder placement succeeded.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

