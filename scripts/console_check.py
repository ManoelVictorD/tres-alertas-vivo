"""Console silencioso ao abrir a vitrine e interagir com o controle principal."""
import pathlib
import sys

from playwright.sync_api import sync_playwright

RAIZ = pathlib.Path(__file__).resolve().parent.parent


def main() -> int:
    mensagens = []
    with sync_playwright() as pw:
        navegador = pw.chromium.launch()
        pagina = navegador.new_page()
        pagina.on("console", lambda m: mensagens.append((m.type, m.text)))
        pagina.on("pageerror", lambda e: mensagens.append(("pageerror", str(e))))
        pagina.goto((RAIZ / "index.html").as_uri())
        pagina.wait_for_timeout(400)
        botao = pagina.query_selector("#btn-calcular, #btn-exportar")
        if botao:
            botao.click()
            pagina.wait_for_timeout(200)
        navegador.close()
    ruins = [m for m in mensagens if m[0] in ("error", "warning", "pageerror")]
    assert not ruins, f"console não silencioso: {ruins}"
    print("console silencioso ok")
    return 0


if __name__ == "__main__":
    sys.exit(main())
