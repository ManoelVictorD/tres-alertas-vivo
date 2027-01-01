"""Contrato de dados executável (A132): forma, volume e domínio de
data/alertas.csv. Se a fonte mudar de forma, o CI reprova alto em vez
de o dashboard cruzar número sem lastro. Relatório guardado em
reports/contrato-dados.json.
"""
import csv
import datetime
import json
import pathlib
import sys

RAIZ = pathlib.Path(__file__).resolve().parent.parent
REGIOES = {"Norte", "Nordeste", "Centro-Oeste", "Sudeste", "Sul"}


def main() -> int:
    caminho = RAIZ / "data" / "alertas.csv"
    with caminho.open(newline="", encoding="utf-8") as fh:
        leitor = csv.DictReader(fh)
        linhas = list(leitor)
        campos = leitor.fieldnames or []
    problemas = []
    if campos != ["nome", "categoria", "valor", "validade"]:
        problemas.append(f"colunas divergentes do contrato: {campos}")
    if not 1 <= len(linhas) <= 100:
        problemas.append(f"volume fora do esperado: {len(linhas)} linhas")
    nomes = set()
    for i, linha in enumerate(linhas, start=2):
        nome = (linha.get("nome") or "").strip()
        if len(nome) != 2 or not nome.isupper():
            problemas.append(f"linha {i}: UF inválida {nome!r}")
        if nome in nomes:
            problemas.append(f"linha {i}: UF repetida {nome}")
        nomes.add(nome)
        if linha.get("categoria") not in REGIOES:
            problemas.append(f"linha {i}: região fora do domínio")
        try:
            valor = int(linha.get("valor") or "")
            if not 0 <= valor <= 3:
                problemas.append(f"linha {i}: avisos simultâneos fora de 0 a 3")
        except ValueError:
            problemas.append(f"linha {i}: valor não inteiro")
        if not (linha.get("validade") or "").strip():
            problemas.append(f"linha {i}: validade vazia")
    relatorio = {"arquivo": "data/alertas.csv", "linhas": len(linhas),
                 "colunas": campos, "problemas": problemas,
                 "conferido_em": datetime.datetime.now(
                     datetime.timezone.utc).isoformat()}
    destino = RAIZ / "reports"
    destino.mkdir(exist_ok=True)
    (destino / "contrato-dados.json").write_text(
        json.dumps(relatorio, indent=2, ensure_ascii=False), encoding="utf-8")
    if problemas:
        print("contrato de dados reprovado:\n" + "\n".join(problemas))
        return 1
    print(f"contrato de dados OK: {len(linhas)} linhas, forma e domínio conferidos")
    return 0


if __name__ == "__main__":
    sys.exit(main())
