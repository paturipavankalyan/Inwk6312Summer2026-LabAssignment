import logging

# Configure logging (optional but recommended)
logging.basicConfig(level=logging.WARNING)

# Create a named logger
logger = logging.getLogger("example_logger")

# Log a warning message
logger.warning("This is a warning")
