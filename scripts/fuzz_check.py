"""Fuzz determinístico do núcleo: entrada estranha nunca quebra o contrato."""
import pathlib
import random
import sys

RAIZ = pathlib.Path(__file__).resolve().parent.parent
sys.path.insert(0, str(RAIZ / "src"))
from tres_alertas import avaliar


def main() -> int:
    rng = random.Random(20261228)
    valores = [None, "", "x", -1, 0, 10**9, 3.5, True, [], {}]
    chaves = ["receita_2026", "competencia", "nivel_m", "cota_m", "recebido",
              "alertas", "casos", "clientes", "minutos_ensaio", "tentativas"]
    for _ in range(3000):
        dados = {rng.choice(chaves): rng.choice(valores)
                 for _ in range(rng.randint(0, 4))}
        try:
            resultado = avaliar(dados)
        except Exception as erro:  # noqa: BLE001
            print(f"exceção fora do contrato para {dados}: {erro}")
            return 1
        assert isinstance(resultado, dict) and "ok" in resultado
    print("fuzz ok: 3000 entradas sem exceção fora do contrato")
    return 0


if __name__ == "__main__":
    sys.exit(main())
