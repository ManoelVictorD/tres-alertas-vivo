"""Orçamento de performance do núcleo e da vitrine."""
import pathlib
import sys
import time

RAIZ = pathlib.Path(__file__).resolve().parent.parent
sys.path.insert(0, str(RAIZ / "src"))
from tres_alertas import avaliar


def main() -> int:
    inicio = time.perf_counter()
    for _ in range(2000):
        avaliar({})
    ms = (time.perf_counter() - inicio) * 1000 / 2000
    tamanho = sum(p.stat().st_size for p in (RAIZ / "assets").glob("*"))
    tamanho += (RAIZ / "index.html").stat().st_size
    print(f"núcleo p95 aproximado: {ms:.3f} ms por chamada; vitrine: {tamanho} bytes")
    assert ms < 50, "núcleo acima do orçamento de 50 ms"
    assert tamanho < 300_000, "vitrine acima do orçamento de 300 KB"
    return 0


if __name__ == "__main__":
    sys.exit(main())
