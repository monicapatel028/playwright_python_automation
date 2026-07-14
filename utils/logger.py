import logging
import os

# Create logs directory
os.makedirs("logs", exist_ok=True)

logger = logging.getLogger("playwright_framework")
logger.setLevel(logging.INFO)

# Prevent duplicate handlers
if not logger.handlers:

    file_handler = logging.FileHandler("logs/test.log", mode="a")

    formatter = logging.Formatter(
        "%(asctime)s | %(levelname)s | %(message)s"
    )

    file_handler.setFormatter(formatter)

    logger.addHandler(file_handler)
