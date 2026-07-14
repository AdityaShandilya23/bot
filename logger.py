import logging
import os 
import datetime as dt



class Logging:
    def __init__(self,type:str):
        os.makedirs("logs", exist_ok=True)

        self.log_dir = os.path.join("logs", type.upper())
        os.makedirs(self.log_dir, exist_ok=True)


        self.today = dt.datetime.today()
        self.filename = os.path.join(self.log_dir,f"{type}_{self.today.day:02d}-{self.today.month:02d}-{self.today.year}.log")
        self.logger = logging.getLogger(type)
        self.logger.setLevel(logging.DEBUG)
        self.format = logging.Formatter("%(asctime)s | %(levelname)s | %(module)s | %(message)s")
    

        if not self.logger.handlers:
                file_handler = logging.FileHandler(self.filename)
                file_handler.setFormatter(self.format)
                self.logger.addHandler(file_handler)


    def log_info(self,message):
        self.logger.info(message)    
    def log_error(self,message):
        self.logger.error(message)
    def log_critical(self,message):
        self.logger.critical(message)    

