import typer
from rich.console import Console
from rich.table import Table
from typing import Optional

from bot.validators import validate_symbol, validate_quantity, validate_price, OrderSide, OrderType
from bot.orders import OrderManager

app = typer.Typer(help="Internshala Binance Futures Trading Bot CLI")
console = Console()

@app.command()
def trade(
    symbol: str = typer.Argument(..., help="Trading pair symbol (e.g., BTCUSDT)"),
    side: OrderSide = typer.Option(..., "--side", "-s", prompt="Order Side", help="BUY or SELL"),
    order_type: OrderType = typer.Option(..., "--type", "-t", prompt="Order Type", help="MARKET, LIMIT, or STOP_MARKET"),
    quantity: float = typer.Option(..., "--qty", "-q", prompt="Quantity", help="Amount to trade (in base asset)"),
    price: Optional[float] = typer.Option(None, "--price", "-p", help="Required for LIMIT/STOP_MARKET orders"),
    stop_price: Optional[float] = typer.Option(None, "--stopPrice", "-sp", help="Required for STOP_MARKET orders")
):
    """
    Execute a Futures trade on the Binance Testnet.
    """
    console.print(f"[bold blue]Initializing Trade Sequence...[/bold blue]")

    # 1. Validation
    try:
        symbol = validate_symbol(symbol)
        quantity = validate_quantity(quantity)
        price = validate_price(price) if price else None
        
        if order_type in [OrderType.LIMIT, OrderType.STOP_MARKET] and price is None:
            console.print("[bold red]Error: You must provide a --price for LIMIT/STOP_MARKET orders.[/bold red]")
            raise typer.Exit()
            
        if order_type == OrderType.STOP_MARKET and stop_price is None:
            console.print("[bold red]Error: You must provide a --stopPrice for STOP_MARKET orders.[/bold red]")
            raise typer.Exit()

    except ValueError as e:
        console.print(f"[bold red]Validation Error: {e}[/bold red]")
        raise typer.Exit()

    # 2. Execution Confirmation Table
    table = Table("Parameter", "Value")
    table.add_row("Symbol", symbol)
    table.add_row("Side", side.value)
    table.add_row("Type", order_type.value)
    table.add_row("Quantity", str(quantity))
    if price: table.add_row("Price", str(price))
    if stop_price: table.add_row("Stop Price", str(stop_price))
    
    console.print(table)
    
    confirm = typer.confirm("Does the order summary look correct?", default=True)
    if not confirm:
        console.print("[yellow]Order Cancelled.[/yellow]")
        raise typer.Exit()

    console.print("[bold yellow]Executing Order on Testnet...[/bold yellow]")
    
    # 3. Call Manager
    om = OrderManager()
    result = om.execute_order(
        symbol=symbol,
        side=side.value,
        order_type=order_type.value,
        quantity=quantity,
        price=price,
        stopPrice=stop_price
    )

    # 4. Result Output Format
    if result.get("status") == "success":
        console.print("[bold green]\n✅ Order Successfully Placed![/bold green]")
        console.print(f"Order ID: {result['orderId']}")
        console.print(f"Executed Qty: {result['executedQty']}")
        console.print(f"Average Price: {result['avgPrice']}")
    else:
        console.print(f"[bold red]\n❌ Order Failed![/bold red]")
        console.print(f"Reason: {result.get('message')}")

if __name__ == "__main__":
    app()
