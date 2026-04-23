import logging
from logging.handlers import RotatingFileHandler
import os

def setup_logger():
    """
    Configures a rotating file logger for API requests and errors.
    """
    logger = logging.getLogger("binance_bot")
    logger.setLevel(logging.INFO)

    if not logger.handlers:
        # Create formatter
        formatter = logging.Formatter('%(asctime)s - %(levelname)s - %(message)s')

        # Create file handler
        file_handler = RotatingFileHandler(
            "bot.log", maxBytes=5*1024*1024, backupCount=2
        )
        file_handler.setFormatter(formatter)

        # Add handlers
        logger.addHandler(file_handler)

    return logger

logger = setup_logger()
