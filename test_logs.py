import unittest
import logging
from unittest.mock import patch

from logs import configurar_logging


class TestarLogs(unittest.TestCase):
    def test_configurar_rotating_file_handler(self):
        with patch("logs.logging.basicConfig"):
            with patch("logs.RotatingFileHandler") as handler_simulado:
                configurar_logging()

        handler_simulado.assert_called_once_with(
            "alerta.log",
            maxBytes=1024 * 1024,
            backupCount=3
        )

    def test_configurar_stream_handler(self):
        with patch("logs.logging.basicConfig") as config_simulado:
            with patch("logs.RotatingFileHandler"):
                with patch("logs.logging.StreamHandler") as stream_simulado:
                    configurar_logging()

        configuracao = config_simulado.call_args.kwargs

        self.assertEqual(len(configuracao["handlers"]), 2)

        self.assertIs(
            configuracao["handlers"][1],
            stream_simulado.return_value
        )

        stream_simulado.assert_called_once_with()

    def test_nivel_logging(self):
        with patch("logs.logging.basicConfig") as config_simulado:
            with patch("logs.RotatingFileHandler"):
                with patch("logs.logging.StreamHandler"):
                    configurar_logging()

        configuracao = config_simulado.call_args.kwargs

        self.assertEqual(
            configuracao["level"],
            logging.WARNING
        )

    def test_formato_logging(self):
        with patch("logs.logging.basicConfig") as config_simulado:
            with patch("logs.RotatingFileHandler"):
                with patch("logs.logging.StreamHandler"):
                    configurar_logging()

        configuracao = config_simulado.call_args.kwargs

        self.assertEqual(
            configuracao["format"],
            "%(asctime)s - %(levelname)s - %(message)s"
        )

if __name__ == "__main__":
    unittest.main()