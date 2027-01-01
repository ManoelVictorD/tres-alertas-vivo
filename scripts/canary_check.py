"""Confere o canário plantado sem acessar a URL."""
import pathlib
import re
import sys

RAIZ = pathlib.Path(__file__).resolve().parent.parent
PADRAO = re.compile(r"https://(?:[a-z0-9-]+\.)?canarytokens\.[a-z]+/[^\s)\]<>\"\']+")


def main() -> int:
    readme = PADRAO.findall((RAIZ / "README.md").read_text(encoding="utf-8"))
    ameacas = PADRAO.findall((RAIZ / "THREAT-MODEL.md").read_text(encoding="utf-8"))
    assert len(readme) == 1 and readme == ameacas, "canário ausente ou divergente"
    print("canário plantado e idêntico; URL não acessada")
    return 0


if __name__ == "__main__":
    sys.exit(main())
