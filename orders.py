from bot.client import get_client
from bot.logging_config import setup_logger

logger = setup_logger()

def place_market_order(symbol, side, quantity):
    client = get_client()

    try:
        logger.info(f"Placing MARKET order: {symbol} {side} {quantity}")

        order = client.futures_create_order(
            symbol=symbol,
            side=side,
            type="MARKET",
            quantity=quantity
        )

        logger.info(f"Response: {order}")
        return order

    except Exception as e:
        logger.error(str(e))
        raise


def place_limit_order(symbol, side, quantity, price):
    client = get_client()

    try:
        logger.info(f"Placing LIMIT order: {symbol} {side} {quantity} @ {price}")

        order = client.futures_create_order(
            symbol=symbol,
            side=side,
            type="LIMIT",
            timeInForce="GTC",
            quantity=quantity,
            price=price
        )

        logger.info(f"Response: {order}")
        return order

    except Exception as e:
        logger.error(str(e))
        raise