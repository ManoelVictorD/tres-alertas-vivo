"""Mutação dirigida: a suíte precisa matar o mutante declarado."""
import json
import pathlib
import shutil
import subprocess
import sys
import tempfile

RAIZ = pathlib.Path(__file__).resolve().parent.parent


def main() -> int:
    cfg = json.loads((RAIZ / "scripts/mutation.json").read_text(encoding="utf-8"))
    with tempfile.TemporaryDirectory() as tmp:
        destino = pathlib.Path(tmp)
        shutil.copytree(RAIZ / "src", destino / "src")
        shutil.copytree(RAIZ / "tests", destino / "tests")
        alvo = destino / "src" / cfg["arquivo"]
        texto = alvo.read_text(encoding="utf-8")
        assert cfg["de"] in texto, "ponto de mutação não encontrado"
        alvo.write_text(texto.replace(cfg["de"], cfg["para"], 1), encoding="utf-8")
        proc = subprocess.run(
            [sys.executable, "-m", "unittest", "discover", "-s", "tests"],
            check=False, cwd=destino, capture_output=True, text=True, timeout=120)
        if proc.returncode == 0:
            print("mutante sobreviveu: a suíte não protege a regra")
            return 1
    print("mutação dirigida: mutante morto pela suíte")
    return 0


if __name__ == "__main__":
    sys.exit(main())
