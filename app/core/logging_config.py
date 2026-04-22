import logging
import sys


class SafeFormatter(logging.Formatter):
    """
    Custom formatter to safely handle missing fields like batch_id.
    Prevents logging crashes.
    """
    def format(self, record):
        # Ensure batch_id always exists
        if not hasattr(record, "batch_id"):
            record.batch_id = "N/A"
        return super().format(record)


def setup_logging():
    """
    Configure application-wide logging.
    """

    # Create handler (console output)
    handler = logging.StreamHandler(sys.stdout)

    # Define log format
    formatter = SafeFormatter(
        "%(asctime)s | %(levelname)s | %(name)s | batch_id=%(batch_id)s | %(message)s"
    )

    handler.setFormatter(formatter)

    # Get root logger
    root_logger = logging.getLogger()
    root_logger.setLevel(logging.INFO)

    # Remove default handlers (important for reload issues)
    if root_logger.hasHandlers():
        root_logger.handlers.clear()

    root_logger.addHandler(handler)


def get_logger(name: str):
    """
    Helper to get logger instance.
    """
    return logging.getLogger(name)
