import time
import requests

from bot.client import client, API_KEY, BASE_URL
from bot.logging_config import logger


def place_order(symbol, side, order_type, quantity, price=None):

    try:

        endpoint = "/fapi/v1/order"

        params = {
            "symbol": symbol.upper(),
            "side": side.upper(),
            "type": order_type.upper(),
            "quantity": quantity,
            "timestamp": int(time.time() * 1000)
        }

        # LIMIT ORDER
        if order_type.upper() == "LIMIT":

            if price is None:
                raise ValueError("LIMIT order requires a price")

            params["price"] = price
            params["timeInForce"] = "GTC"

        # Log request
        logger.info(
            f"Placing {order_type.upper()} "
            f"{side.upper()} order for {symbol.upper()} "
            f"Quantity: {quantity}"
        )

        # Create signature
        params["signature"] = client._sign(params)

        headers = {
            "X-MBX-APIKEY": API_KEY
        }

        # Send request
        response = requests.post(
            BASE_URL + endpoint,
            headers=headers,
            params=params
        )

        data = response.json()

        # Log response
        logger.info(f"API Response: {data}")

        return data

    except Exception as e:

        logger.error(f"Order Placement Error: {str(e)}")

        return {
            "code": -1,
            "msg": str(e)
        }