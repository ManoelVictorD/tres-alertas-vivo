"""Contrato de conteúdo, frescor e segurança da interface."""
import datetime
import pathlib
import sys

RAIZ = pathlib.Path(__file__).resolve().parent.parent
VALIDADE = datetime.date.fromisoformat("2027-02-28")


def main() -> int:
    hoje = datetime.date.today()
    if hoje > VALIDADE:
        print(f"Frescor vencido em {VALIDADE}: revisar a fonte antes de seguir.")
        return 1
    problemas = []
    for caminho in RAIZ.rglob("*"):
        if caminho.is_file() and caminho.suffix in (".md", ".html", ".py", ".js"):
            if "reports" in caminho.parts:
                continue
            texto = caminho.read_text(encoding="utf-8", errors="ignore")
            if "\u2014" in texto:
                problemas.append(f"travessão em {caminho.relative_to(RAIZ)}")
            if caminho.suffix == ".js" and "innerHTML" in texto:
                problemas.append(f"innerHTML em {caminho.relative_to(RAIZ)}")
    if problemas:
        print("\n".join(problemas))
        return 1
    print(f"contrato ok; frescor válido até {VALIDADE}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
