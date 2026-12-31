"""Drill de rollback da vitrine estática com RTO medido."""
import pathlib
import shutil
import tempfile
import time

RAIZ = pathlib.Path(__file__).resolve().parent.parent


def main() -> int:
    inicio = time.perf_counter()
    with tempfile.TemporaryDirectory() as tmp:
        destino = pathlib.Path(tmp)
        for nome in ("index.html",):
            shutil.copy(RAIZ / nome, destino / nome)
        shutil.copytree(RAIZ / "assets", destino / "assets")
        assert (destino / "index.html").exists()
    rto = time.perf_counter() - inicio
    print(f"drill de rollback ok; RTO medido de {rto:.3f} s")
    assert rto < 30
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
