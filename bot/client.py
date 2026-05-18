import time
import hmac
import hashlib
import requests
from urllib.parse import urlencode
from dotenv import load_dotenv
import os

load_dotenv()

API_KEY = os.getenv("BINANCE_API_KEY")
API_SECRET = os.getenv("BINANCE_API_SECRET")

BASE_URL = "https://demo-fapi.binance.com"


class BinanceFuturesClient:

    def _sign(self, params):
        query_string = urlencode(params)

        signature = hmac.new(
            API_SECRET.encode(),
            query_string.encode(),
            hashlib.sha256
        ).hexdigest()

        return signature

    def get_balance(self):

        endpoint = "/fapi/v2/balance"

        params = {
            "timestamp": int(time.time() * 1000)
        }

        params["signature"] = self._sign(params)

        headers = {
            "X-MBX-APIKEY": API_KEY
        }

        response = requests.get(
            BASE_URL + endpoint,
            headers=headers,
            params=params
        )

        return response.json()


client = BinanceFuturesClient()