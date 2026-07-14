from binance.client import Client
from binance.exceptions import BinanceAPIException, BinanceRequestException
from logger import Logging



class Exchange:
    def __init__(self,api_key:str,secret_key:str):
        self.order_log = Logging("ORDER")
        self.error_log = Logging("ERROR")
        try:
            self.client = Client(api_key,secret_key,testnet=True)
        except BinanceAPIException as e:
            self.error_log.log_critical(e)
            print("API exception check log for info exiting...")
            raise
        except BinanceRequestException as e:
            self.error_log.log_critical(e)
            print("Request exception check log for info exiting...")
            raise
        except Exception as e:
            self.error_log.log_critical(e)   
            print("Some error occured check log for info exiting...")
            raise
        self.symbol_info = {
        symbol["symbol"]: symbol
        for symbol in self.info()["symbols"]
        }    
    
    def info(self):
        try:
            return self.client.futures_exchange_info()
        except BinanceAPIException as e:
            self.error_log.log_critical(e)
            print("API exception check log for info exiting...")
            raise
        except BinanceRequestException as e:
            self.error_log.log_critical(e)
            print("Request exception check log for info exiting...")
            raise
        except Exception as e:
            self.error_log.log_critical(e)   
            print("Some error occured check log for info exiting...")
            raise
                
    
    def is_trading(self,symbol:str,order_type:str):
        if symbol in self.symbol_info:
            if order_type in self.symbol_info[symbol]['orderTypes']:
                return True
            else:
                self.error_log.log_error(f"SYMBOL {symbol} is not trading the order type {order_type}")
                print(f"SYMBOL {symbol} is not trading the order type {order_type}")
                return False
        else:
            self.error_log.log_error(f"The symbol {symbol} does not exist") 
            print(f"The symbol {symbol} does not exist")
            return False         
            

    def place_order(self,symbol:str,side:str,order_type:str,quantity:float,price=None):
        if(self.is_trading(symbol,order_type)):
            if order_type=="LIMIT":
                try:
                    response = self.client.futures_create_order(
                            symbol=symbol,
                            side=side,
                            type=order_type,
                            quantity=quantity,
                            price=price,
                            timeInForce="GTC"
                            )

                    print(f"Order Submitted for {symbol}")
                    self.order_log.log_info(f"Order Submitted for {symbol}")
                    self.order_log.log_info(response)
                    #self.check_status(symbol,response['orderId'])
                    return response

                except BinanceAPIException as e:
                    self.error_log.log_critical(e)
                    print("API exception check log for info exiting...")
                    raise
                except BinanceRequestException as e:
                    self.error_log.log_critical(e)
                    print("Request exception check log for info exiting...")
                    raise
                except Exception as e:
                    self.error_log.log_critical(e)   
                    print("Some error occured check log for info exiting...")
                    raise       
            else :
                try:
                    response = self.client.futures_create_order(
                            symbol=symbol,
                            side=side,
                            type=order_type,
                            quantity=quantity,
                            )

                    print(f"Order Submitted for {symbol}")
                    self.order_log.log_info(f"Order Submitted for {symbol}")
                    self.order_log.log_info(response)
                    #self.check_status(symbol,response['orderId'])
                    return response

                except BinanceAPIException as e:
                    self.error_log.log_critical(e)
                    print("API exception check log for info exiting...")
                    raise
                except BinanceRequestException as e:
                    self.error_log.log_critical(e)
                    print("Request exception check log for info exiting...")
                    raise
                except Exception as e:
                    self.error_log.log_critical(e)   
                    print("Some error occured check log for info exiting...")
                    raise       
                     

    def check_status(self, symbol, order_id):
        print(f"Checking Order Status for {symbol}")
        try:

            response = self.client.futures_get_order(
                symbol=symbol,
                orderId=order_id
            )
            self.order_log.log_info(f"Status : {response["status"]} for {symbol}")
            self.order_log.log_info(response)
            return response
        except BinanceAPIException as e:
            self.error_log.log_critical(e)
            print("API exception check log for info exiting...")
            raise
        except BinanceRequestException as e:
            self.error_log.log_critical(e)
            print("Request exception check log for info exiting...")
            raise
        except Exception as e:
            self.error_log.log_critical(e)   
            print("Some error occured check log for info exiting...")
            raise    



