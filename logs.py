import logging
import os
from logging.handlers import RotatingFileHandler
from caminhos import DIRETORIO_DADOS


def configurar_logging():
    logging.basicConfig(
        level=logging.WARNING,
        format="%(asctime)s - %(levelname)s - %(message)s",
        handlers=[
            RotatingFileHandler(
                os.path.join(DIRETORIO_DADOS, "alerta.log"),
                maxBytes=1024 * 1024,
                backupCount=3
            ),
            logging.StreamHandler()
        ],
        force=True
    )