"""Regressão visual com baseline versionada (A85/A94): screenshot do
dashboard em desktop 1440, tablet 834 e mobile 390, comparado pixel a
pixel com tests/visual-baselines/*.png. Atualizar baseline:
python scripts/visual_regression.py --atualizar (só com revisão
visual registrada, nunca cego no CI). Também reprova overflow
horizontal e console com erro nos 3 viewports.
"""
import os
import pathlib
import sys

from PIL import Image, ImageChops
from playwright.sync_api import sync_playwright

RAIZ = pathlib.Path(__file__).resolve().parent.parent
BASELINES = RAIZ / "tests" / "visual-baselines"
VIEWPORTS = [("desktop", 1440, 900), ("tablet", 834, 1112), ("mobile", 390, 844)]
# Rasterização de fonte difere entre máquinas: no CI a tolerância é
# 2% de pixels diferentes; localmente 10% cobre só a rasterização.
MAX_DIFF = 0.02 if os.environ.get("CI") else 0.10
LIMIAR_PIXEL = 24


def razao_diferente(a: Image.Image, b: Image.Image) -> float:
    diff = ImageChops.difference(a.convert("RGB"), b.convert("RGB"))
    cinza = diff.convert("L").point(lambda p: 255 if p > LIMIAR_PIXEL else 0)
    diferentes = sum(1 for p in cinza.getdata() if p)
    return diferentes / (a.width * a.height)


def main() -> int:
    atualizar = "--atualizar" in sys.argv
    BASELINES.mkdir(parents=True, exist_ok=True)
    falhas = []
    with sync_playwright() as pw:
        navegador = pw.chromium.launch()
        for nome, largura, altura in VIEWPORTS:
            pagina = navegador.new_page(
                viewport={"width": largura, "height": altura},
                reduced_motion="reduce")
            erros = []
            pagina.on("console", lambda m, erros=erros: erros.append(m.text)
                      if m.type == "error" else None)
            pagina.on("pageerror", lambda e, erros=erros: erros.append(str(e)))
            pagina.goto((RAIZ / "index.html").as_uri())
            pagina.wait_for_timeout(600)
            # Estado carregando precisa ter resolvido após a renderização.
            carregando = pagina.evaluate(
                "document.getElementById('carregando').hidden")
            if not carregando:
                falhas.append(f"{nome}: estado carregando não resolveu")
            overflow = pagina.evaluate(
                "document.documentElement.scrollWidth > innerWidth + 1")
            if overflow:
                falhas.append(f"{nome}: overflow horizontal")
            if erros:
                falhas.append(f"{nome}: console com erro {erros}")
            atual_path = BASELINES / f"atual-{nome}.png"
            pagina.screenshot(path=str(atual_path), full_page=True)
            pagina.close()
            baseline_path = BASELINES / f"dashboard-{nome}.png"
            if atualizar:
                atual_path.replace(baseline_path)
                print(f"baseline atualizada: {baseline_path.name}")
                continue
            if not baseline_path.exists():
                falhas.append(f"{nome}: baseline ausente {baseline_path.name}")
                continue
            with Image.open(baseline_path) as base, Image.open(atual_path) as atual:
                if base.size != atual.size:
                    falhas.append(
                        f"{nome}: tamanho divergiu {atual.size} vs {base.size}")
                    continue
                razao = razao_diferente(base, atual)
            print(f"{nome}: {razao * 100:.3f}% de pixels diferentes "
                  f"(tolerância {MAX_DIFF * 100:.0f}%)")
            if razao > MAX_DIFF:
                falhas.append(f"{nome}: regressão visual de {razao * 100:.2f}%")
            else:
                atual_path.unlink(missing_ok=True)
        navegador.close()
    if falhas:
        print("FALHOU regressão visual:")
        for f in falhas:
            print("- " + f)
        return 1
    print("regressão visual OK: desktop, tablet e mobile dentro da tolerância")
    return 0


if __name__ == "__main__":
    sys.exit(main())
