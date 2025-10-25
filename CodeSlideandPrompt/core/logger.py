"""Logger utility for the AI Thuc Chien project using Loguru."""

import os
import sys
from datetime import datetime
from loguru import logger
from core.config import LOG_LEVEL, OUTPUT_DIR

# Remove default handler
logger.remove()

# Add console handler with custom format including clickable file path
logger.add(
    sys.stdout,
    format="<green>{time:HH:mm:ss}</green> | <level>{level: <8}</level> | <cyan>{file}:{line}</cyan> - <cyan>{function}</cyan> | <level>{message}</level>",
    level=LOG_LEVEL,
    colorize=True
)

# Create logs directory
logs_dir = os.path.join(OUTPUT_DIR, "logs")
os.makedirs(logs_dir, exist_ok=True)

# Add file handler with detailed format
date_str = datetime.now().strftime("%Y%m%d")
log_file = os.path.join(logs_dir, f"aithucchien_{date_str}.log")

logger.add(
    log_file,
    format="{time:YYYY-MM-DD HH:mm:ss} | {level: <8} | {name}:{function}:{line} | {message}",
    level=LOG_LEVEL,
    rotation="00:00",  # Rotate at midnight
    retention="7 days",  # Keep logs for 7 days
    encoding="utf-8"
)


def get_logger():
    """
    Get the logger instance.
    
    Returns:
        Loguru logger instance
    """
    return logger