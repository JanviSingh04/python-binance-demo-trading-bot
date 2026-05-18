from bot.client import client
from bot.orders import place_order
from bot.validators import (
    validate_side,
    validate_order_type,
    validate_quantity
)

print("\n========== TESTING TRADING BOT ==========\n")

# TEST 1 - API CONNECTION
try:
    balance = client.get_balance()

    print("API CONNECTION TEST: SUCCESS")

except Exception as e:
    print("API CONNECTION TEST: FAILED")
    print(e)

print("\n----------------------------------------\n")

# TEST 2 - VALIDATORS
try:

    validate_side("BUY")
    validate_order_type("MARKET")
    validate_quantity(0.001)

    print("VALIDATOR TEST: SUCCESS")

except Exception as e:

    print("VALIDATOR TEST: FAILED")
    print(e)

print("\n----------------------------------------\n")

# TEST 3 - PLACE MARKET ORDER
try:

    response = place_order(
        symbol="BTCUSDT",
        side="BUY",
        order_type="MARKET",
        quantity=0.001
    )

    print("ORDER REQUEST SENT\n")

    if "code" in response:

        print("ORDER FAILED")
        print(f"Error Code: {response['code']}")
        print(f"Message: {response['msg']}")

    else:

        print("ORDER SUCCESSFUL")
        print(f"Order ID: {response.get('orderId')}")
        print(f"Status: {response.get('status')}")
        print(f"Executed Qty: {response.get('executedQty')}")

except Exception as e:

    print("ORDER TEST FAILED")
    print(e)

print("\n========== TEST COMPLETE ==========\n")