import logging


def setup_logger():
    """Simple logger setup"""
    logging.basicConfig(
        level=logging.INFO,
        format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
        handlers=[
            logging.FileHandler('bookbuddy.log', encoding='utf-8'),
            logging.StreamHandler()
        ]
    )

    return logging.getLogger('BookBuddy')


# Create global logger
logger = setup_logger()