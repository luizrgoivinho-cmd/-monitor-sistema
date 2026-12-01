import logging
from logging.handlers import RotatingFileHandler


def configurar_logging():
    logging.basicConfig(
        level=logging.WARNING,
        format="%(asctime)s - %(levelname)s - %(message)s",
        handlers=[
            RotatingFileHandler(
                "alerta.log",
                maxBytes=1024 * 1024,
                backupCount=3
            ),
            logging.StreamHandler()
        ],
        force=True
    )