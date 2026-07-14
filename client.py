import argparse
from orders import Exchange


api_key = 'PLACE YOUR API KEY HERE'
secret_key = 'PLACE YOUR SECRET KEY HERE'

parser = argparse.ArgumentParser(description="Binance Futures Trading Bot")


parser.add_argument('symbol' ,type=str, help = 'The symbol to trade ex. BTCUSDT')
parser.add_argument('side' ,type=str,choices=["BUY", "SELL"], help = 'To either BUY or SELL the symbol')
parser.add_argument('order_type' ,type=str,choices=["MARKET", "LIMIT"],help='Either to BUY/SELL at MARKET or place a LIMIT order')
parser.add_argument('quantity',type = float,help="Order quantity")
parser.add_argument('-p' ,"--price",type=float,help="Limit price (required for LIMIT orders)")


args = parser.parse_args()

if args.order_type == "LIMIT" and args.price is None:
    parser.error("--price is required when order-type from the choie is LIMIT")

if args.quantity <= 0:
    parser.error("--quantity must be greater than 0")

if args.price is not None and args.price <= 0:
    parser.error("--price must be greater than 0")






def validate_args(parser, args):

    args.symbol = args.symbol.upper()

    if args.quantity <= 0:
        parser.error("Quantity must be greater than 0.")

    if args.order_type == "LIMIT":

        if args.price is None:
            parser.error("--price is required for LIMIT orders.")

        if args.price <= 0:
            parser.error("Price must be greater than 0.")


def main():

    args = parser.parse_args()

    validate_args(parser, args)



    
    if not api_key or not secret_key:
        parser.error(
            "BINANCE_API_KEY or BINANCE_API_SECRET not found."
        )

    exchange = Exchange(
        api_key,
        secret_key
    )

    print("\n========== ORDER ==========")
    print(f"Symbol     : {args.symbol}")
    print(f"Side       : {args.side}")
    print(f"Type       : {args.order_type}")
    print(f"Quantity   : {args.quantity}")

    if args.order_type == "LIMIT":
        print(f"Price      : {args.price}")

    print("===========================\n")

    response = exchange.place_order(
        symbol=args.symbol,
        side=args.side,
        order_type=args.order_type,
        quantity=args.quantity,
        price=args.price
    )

    if response:

        print("\n========== RESPONSE ==========")

        print(f"Order ID      : {response['orderId']}")
        print(f"Status        : {response['status']}")
        print(f"Executed Qty  : {response['executedQty']}")

        if "avgPrice" in response:
            print(f"Average Price : {response['avgPrice']}")

        print("==============================")
        try:
            response = exchange.check_status(args.symbol,response['orderId'])
            if response:
                print("\n========== RESPONSE ==========")
                print(f"Order ID      : {response['orderId']}")
                print(f"Status        : {response['status']}")
                print(f"Executed Qty  : {response['executedQty']}")
                if "avgPrice" in response:
                    print(f"Average Price : {response['avgPrice']}")
                print("==============================")
        except Exception as e:
            exchange.error_log.log_error(e)
            print("Check logs error occured closing Program ...")
    else:
        print("Order Failed")
        exchange.error_log.log_info('Order Failed')

if __name__ == "__main__":
    main()



