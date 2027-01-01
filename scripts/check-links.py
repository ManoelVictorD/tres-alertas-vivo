"""Integridade de links da vitrine (A174): referência interna do
index.html e link relativo do README precisam resolver para arquivo
existente. A fixture de link quebrado prova que o detector reprova.
Sem rede: só sistema de arquivos, nenhum abridor dinâmico.
"""
import pathlib
import re
import sys

RAIZ = pathlib.Path(__file__).resolve().parent.parent


def links_quebrados(html: str, md: str, existe) -> list:
    quebrados = []
    for alvo in re.findall(r'(?:href|src)="([^"#]+)"', html):
        if re.match(r"^(https?:|mailto:|data:)", alvo):
            continue
        if not existe(alvo):
            quebrados.append(f"index.html -> {alvo}")
    for alvo in re.findall(r"\]\(([^)\s]+)\)", md):
        alvo = alvo.split("#")[0]
        if not alvo or re.match(r"^(https?:|mailto:|data:)", alvo):
            continue
        if not existe(alvo):
            quebrados.append(f"README.md -> {alvo}")
    return quebrados


def main() -> int:
    def existe(alvo: str) -> bool:
        return (RAIZ / alvo).exists()

    quebrados = links_quebrados(
        (RAIZ / "index.html").read_text(encoding="utf-8"),
        (RAIZ / "README.md").read_text(encoding="utf-8"), existe)
    if quebrados:
        print("links quebrados:\n" + "\n".join(quebrados))
        return 1
    fixture = links_quebrados('<a href="nao-existe-xyz.html">x</a>',
                               "[x](pasta-fantasma/arquivo.md)", existe)
    if len(fixture) != 2:
        print(f"fixture de link quebrado não detectada: {len(fixture)}")
        return 1
    print("check-links OK: referências internas íntegras, fixture detectada")
    return 0


if __name__ == "__main__":
    sys.exit(main())
