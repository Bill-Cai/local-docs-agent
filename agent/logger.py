import logging
from datetime import datetime


class Logger:
    def __init__(self, name, log_path: str = "./log"):
        self.logger = logging.getLogger(name)
        self.logger.setLevel(logging.INFO)
        handler = logging.StreamHandler()
        handler.setLevel(logging.INFO)
        formatter = logging.Formatter(
            '%(asctime)s - %(name)s - %(levelname)s - %(message)s')
        handler.setFormatter(formatter)
        self.logger.addHandler(handler)
        self.logger.addHandler(
            logging.FileHandler(
                f"{log_path}/{name}_{datetime.now().strftime('%Y%m%d_%H%M%S')}.log",
                encoding='utf-8'
            )
        )

    def info(self, message):
        self.logger.info(message)

    def error(self, message):
        self.logger.error(message)
