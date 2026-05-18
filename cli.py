import typer
from rich import print

from bot.orders import place_order

app = typer.Typer()


@app.command()
def trade(
    symbol: str = typer.Option(..., help="Trading pair symbol"),
    side: str = typer.Option(..., help="BUY or SELL"),
    order_type: str = typer.Option(..., help="MARKET or LIMIT"),
    quantity: float = typer.Option(..., help="Order quantity"),
    price: float = typer.Option(None, help="Price for LIMIT orders")
):

    try:

        response = place_order(
            symbol=symbol,
            side=side,
            order_type=order_type,
            quantity=quantity,
            price=price
        )

        print("\n[bold cyan]ORDER REQUEST[/bold cyan]")
        print(f"Symbol: {symbol}")
        print(f"Side: {side}")
        print(f"Order Type: {order_type}")
        print(f"Quantity: {quantity}")

        if price:
            print(f"Price: {price}")

        print("\n[bold green]ORDER RESPONSE[/bold green]")
        if "code" in response:

    print("\n[bold red]ORDER FAILED[/bold red]")
    print(f"Error Code: {response['code']}")
    print(f"Message: {response['msg']}")

else:

    print("\n[bold green]ORDER SUCCESSFUL[/bold green]")
    print(f"Order ID: {response.get('orderId')}")
    print(f"Status: {response.get('status')}")
    print(f"Executed Quantity: {response.get('executedQty')}")

    except Exception as e:
        print("\n[bold red]ERROR[/bold red]")
        print(str(e))


if __name__ == "__main__":
    app()