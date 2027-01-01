"""Acessibilidade com axe-core no Chromium real (A84): dashboard na
visão inicial e na tabela, em desktop, tablet e mobile. Reprova
violação critical/serious, nenhuma regra desligada. A fonte do
axe-core vem de reports/axe.min.js, baixada pinada e com checksum
conferido no CI, ou de AXE_PATH local.
"""
import os
import pathlib
import sys

from playwright.sync_api import sync_playwright

RAIZ = pathlib.Path(__file__).resolve().parent.parent
VIEWPORTS = [("desktop", 1440, 900), ("tablet", 768, 1024), ("mobile", 390, 844)]


def main() -> int:
    caminho_axe = pathlib.Path(os.environ.get(
        "AXE_PATH", str(RAIZ / "reports" / "axe.min.js")))
    fonte_axe = caminho_axe.read_text(encoding="utf-8")
    graves = []
    with sync_playwright() as pw:
        navegador = pw.chromium.launch()
        for nome, largura, altura in VIEWPORTS:
            contexto = navegador.new_context(
                viewport={"width": largura, "height": altura}, bypass_csp=True)
            pagina = contexto.new_page()
            pagina.goto((RAIZ / "index.html").as_uri())
            pagina.wait_for_timeout(500)
            for rotulo in ("inicial", "tabela"):
                if rotulo == "tabela":
                    pagina.click('[data-aba="tabela"]')
                    pagina.wait_for_timeout(200)
                pagina.add_script_tag(content=fonte_axe)
                resultado = pagina.evaluate(
                    "async () => await window.axe.run(document,"
                    " {resultTypes: ['violations']})")
                for v in resultado["violations"]:
                    if v["impact"] in ("critical", "serious"):
                        graves.append(
                            f"{nome}/{rotulo}: {v['id']} ({v['impact']}) {v['help']}")
            contexto.close()
        navegador.close()
    if graves:
        print(f"FALHOU axe: {len(graves)} violação(ões) critical/serious:")
        for g in graves:
            print("- " + g)
        return 1
    print("axe OK: 0 violações critical/serious em desktop, tablet e mobile")
    return 0


if __name__ == "__main__":
    sys.exit(main())
