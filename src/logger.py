# Customer built logger
import logging
import os
from datetime import datetime
import sys
from logging.handlers import RotatingFileHandler

## Constants for log configuration
LOG_DIR = "logs"
LOG_FILE = f"{datetime.now().strftime('%Y_%m_%d_%H_%M_%S')}.log"
MAX_LOG_SIZE = 10*1024*1024 # 10MB
MAX_BACKUP_COUNT = 5 # Number of backup log files to keep

# Get path for storing logs
root_dir = os.path.dirname(os.getcwd())
logs_path = os.path.join(root_dir, LOG_DIR)
os.makedirs(logs_path, exist_ok=True)
LOG_FILE_PATH = os.path.join(logs_path, LOG_FILE)

FORMAT = """[ %(asctime)s ] %(lineno)d: %(name)s -> %(levelname)s -> %(message)s"""


## Configuration
""" Configures logging with a rotation file handler and a console handler. """
## Custom formatter for logs
formatter = logging.Formatter(FORMAT)

# Create a custom logger
file_logger = logging.getLogger(__name__) # Give logs source
file_logger.setLevel(logging.INFO)

## 1. File handler with rotation for size management
file_handler = RotatingFileHandler(LOG_FILE_PATH, maxBytes=MAX_LOG_SIZE, backupCount=MAX_BACKUP_COUNT, encoding='utf-8')
file_handler.setFormatter(formatter)
file_handler.setLevel(logging.DEBUG)

console_logger = logging.getLogger(__name__) # Give logs source
console_logger.setLevel(logging.INFO)

## 2. Console handler for Pipeline working and errors
console_handler = logging.StreamHandler()
console_handler.setFormatter(formatter)
console_handler.setLevel(logging.INFO)

## Add handler to loggers
file_logger.addHandler(file_handler)
console_logger.addHandler(console_handler)







