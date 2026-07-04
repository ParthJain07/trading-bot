import argparse
import sys
from bot.validators import validate_inputs
from bot.orders import place_order
from bot.logging_config import setup_logger

logger = setup_logger()

def main():
    parser = argparse.ArgumentParser(
        description="Binance Futures Testnet Trading Bot (USDT-M)",
        formatter_class=argparse.ArgumentDefaultsHelpFormatter
    )
    
    parser.add_argument("--symbol", "-s", type=str, required=True, help="Trading pair symbol (e.g., BTCUSDT)")
    parser.add_argument("--side", "-d", type=str, required=True, choices=["BUY", "SELL", "buy", "sell"], help="Order side: BUY or SELL")
    parser.add_argument("--type", "-t", type=str, required=True, choices=["MARKET", "LIMIT", "market", "limit"], help="Order type: MARKET or LIMIT")
    parser.add_argument("--qty", "-q", type=float, required=True, help="Order quantity (e.g., 0.005)")
    parser.add_argument("--price", "-p", type=float, default=None, help="Order price (Required if type is LIMIT)")

    args = parser.parse_args()

    print("\n" + "-"*50)
    print("🚀 BINANCE FUTURES TESTNET TRADING BOT")
    print("-" * 50)
    print(f"Request Summary:")
    print(f"  Symbol   : {args.symbol.upper()}")
    print(f"  Side     : {args.side.upper()}")
    print(f"  Type     : {args.type.upper()}")
    print(f"  Quantity : {args.qty}")
    if args.type.upper() == "LIMIT":
        print(f"  Price    : {args.price}")
    print("-" * 50)

    try:

        symbol, side, order_type, quantity, price = validate_inputs(
            symbol=args.symbol,
            side=args.side,
            order_type=args.type,
            quantity=args.qty,
            price=args.price
        )
        

        place_order(symbol, side, order_type, quantity, price)

    except ValueError as ve:
        logger.error(f"Validation Error: {ve}")
        print(f"\n⚠️ VALIDATION ERROR: {ve}\n")
        sys.exit(1)
    except Exception:
        sys.exit(1)

if __name__ == "__main__":
    main()
