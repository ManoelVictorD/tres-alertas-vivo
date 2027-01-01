"""QA visual: capturas em 3 larguras, console limpo e acessibilidade básica."""
import pathlib
import sys

from playwright.sync_api import sync_playwright

RAIZ = pathlib.Path(__file__).resolve().parent.parent
SAIDA = RAIZ / "reports/qa-visual"
LARGURAS = [("desktop", 1440, 900), ("tablet", 834, 1112), ("mobile", 390, 844)]


def main() -> int:
    SAIDA.mkdir(parents=True, exist_ok=True)
    erros = []
    with sync_playwright() as pw:
        navegador = pw.chromium.launch()
        for nome, largura, altura in LARGURAS:
            pagina = navegador.new_page(viewport={"width": largura, "height": altura})
            pagina.on("console", lambda m: erros.append(m.text)
                      if m.type == "error" else None)
            pagina.on("pageerror", lambda e: erros.append(str(e)))
            pagina.goto((RAIZ / "index.html").as_uri())
            pagina.wait_for_timeout(400)
            overflow = pagina.evaluate(
                "document.documentElement.scrollWidth > innerWidth + 1")
            assert not overflow, f"rolagem horizontal em {nome}"
            sem_rotulo = pagina.evaluate(
                "[...document.querySelectorAll('input,select,textarea')]"
                ".filter(e=>!e.closest('label')&&(!e.id||!document.querySelector(`label[for='${e.id}']`)))"
                ".length")
            assert sem_rotulo == 0, f"campo sem rótulo em {nome}: {sem_rotulo}"
            titulo = pagina.title()
            assert titulo, "página sem título"
            # Estado carregando resolvido e estado vazio com próxima ação.
            assert pagina.evaluate(
                "document.getElementById('carregando').hidden"), \
                f"carregando não resolveu em {nome}"
            pagina.fill("#f-busca", "zzz-sem-resultado")
            pagina.wait_for_timeout(200)
            vazio = pagina.evaluate(
                "document.getElementById('estado-tabela').textContent")
            assert "Nenhum registro" in vazio, f"estado vazio ausente em {nome}"
            pagina.fill("#f-busca", "")
            pagina.wait_for_timeout(200)
            pagina.screenshot(path=str(SAIDA / f"{nome}.png"), full_page=True)
            pagina.close()
        navegador.close()
    assert not erros, f"console com erro: {erros}"
    print("qa visual ok: 3 larguras, sem overflow, console limpo, rótulos ok")
    return 0


if __name__ == "__main__":
    sys.exit(main())
