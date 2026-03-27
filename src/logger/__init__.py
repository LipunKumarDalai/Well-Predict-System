import logging
from logging.handlers import RotatingFileHandler
import os
from from_root import from_root
from datetime import datetime

log_file = "logs"
file_format = f"{datetime.now().strftime('%m_%d_%Y_%H_%M_%S')}.log"
backup_count = 5
max_bytes = 1024 * 1024 * 5

log_path = os.path.join(from_root,log_file)
os.makedirs(log_path,exist_ok=True)
log_file = os.path.join(log_path,file_format)


def configure_logging():
    logger = logging.getLogger()
    logger.setLevel(logging.INFO)

    

    formatter = logging.Formatter(
        "%(asctime)s - %(name)s - %(levelname)s - %(message)s")

    file_handler = RotatingFileHandler(log_path, maxBytes=max_bytes, backupCount=backup_count)
    file_handler.setFormatter(formatter)
    file_handler.setLevel(logging.DEBUG)
    

    console_handler = logging.StreamHandler()
    console_handler.setFormatter(formatter)
    console_handler.setLevel(logging.INFO)

    
    logger.addHandler(console_handler)
    logger.addHandler(file_handler)

configure_logging()