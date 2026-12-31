import json
import os

from pathlib import Path

import psutil


ARQUIVO_SAUDE = Path("/tmp/monitor-sistemas-health.json")


def registrar_processo():
    processo = psutil.Process(os.getpid())

    dados = {
        "pid": processo.pid,
        "criacao": processo.create_time()
    }

    ARQUIVO_SAUDE.write_text(
        json.dumps(dados),
        encoding="utf-8"
    )


def verificar_saude():
    try:
        dados = json.loads(
            ARQUIVO_SAUDE.read_text(encoding="utf-8")
        )

        processo = psutil.Process(dados["pid"])

        return (
            processo.is_running()
            and processo.status() != psutil.STATUS_ZOMBIE
            and processo.create_time() == dados["criacao"]
        )

    except (
        FileNotFoundError,
        ValueError,
        KeyError,
        TypeError,
        psutil.NoSuchProcess,
        psutil.AccessDenied
    ):
        return False


if __name__ == "__main__":
    raise SystemExit(0 if verificar_saude() else 1)