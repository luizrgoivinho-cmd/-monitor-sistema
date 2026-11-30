import logging

def configurar_logging():
    logging.basicConfig(
        level=logging.WARNING,
        format="%(asctime)s - %(levelname)s - %(message)s",
        handlers=[
            logging.FileHandler("alerta.log"),
            logging.StreamHandler()
        ],
        force=True
    )