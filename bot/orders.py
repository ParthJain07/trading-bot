from binance.exceptions import BinanceAPIException, BinanceRequestException
from bot.client import get_binance_client
from bot.logging_config import setup_logger

logger = setup_logger()

def place_order(symbol: str, side: str, order_type: str, quantity: float, price: float = None):
    client = get_binance_client()
    
    logger.info(f"Sending Order Request -> Symbol: {symbol} | Side: {side} | Type: {order_type} | Qty: {quantity} | Price: {price}")
    
    try:
        if order_type == "MARKET":
            response = client.futures_create_order(
                symbol=symbol,
                side=side,
                type="MARKET",
                quantity=quantity
            )
        elif order_type == "LIMIT":
            # Binance Futures LIMIT orders require timeInForce="GTC" (Good Till Cancelled) and string price
            response = client.futures_create_order(
                symbol=symbol,
                side=side,
                type="LIMIT",
                quantity=quantity,
                price=str(price),
                timeInForce="GTC"
            )
        else:
            raise ValueError(f"Unsupported order type: {order_type}")

        # Extract details for summary
        order_id = response.get("orderId")
        status = response.get("status")
        executed_qty = response.get("executedQty", 0)
        avg_price = response.get("avgPrice", response.get("price", 0))

        # Log success to file
        logger.info(f"Order SUCCESS -> OrderID: {order_id} | Status: {status} | ExecutedQty: {executed_qty} | AvgPrice: {avg_price}")
        
        # Print clean summary to terminal
        print("\n" + "="*50)
        print("✅ ORDER PLACED SUCCESSFULLY")
        print("="*50)
        print(f"📌 Order ID     : {order_id}")
        print(f"📌 Status       : {status}")
        print(f"📌 Executed Qty : {executed_qty}")
        print(f"📌 Avg Price    : {avg_price}")
        print("="*50 + "\n")
        
        return response

    except BinanceAPIException as e:
        logger.error(f"Binance API Error (code={e.status_code}): {e.message}")
        print(f"\n❌ API ERROR: {e.message}\n")
        raise
    except BinanceRequestException as e:
        logger.error(f"Network/Request Error: {e}")
        print(f"\n❌ NETWORK ERROR: Please check your internet connection.\n")
        raise
    except Exception as e:
        logger.error(f"Unexpected Error: {str(e)}")
        print(f"\n❌ UNEXPECTED ERROR: {str(e)}\n")
        raise
