"""Gate do ZAP baseline (A43): reprova com alerta HIGH no relatório.
Uso: python scripts/zap_check.py report_json.json
"""
import json
import pathlib
import sys


def main() -> int:
    caminho = pathlib.Path(sys.argv[1] if len(sys.argv) > 1 else "report_json.json")
    relatorio = json.loads(caminho.read_text(encoding="utf-8"))
    altos = []
    for site in relatorio.get("site", []):
        for alerta in site.get("alerts", []):
            if str(alerta.get("riskcode")) == "3" or "high" in str(
                    alerta.get("riskdesc", "")).lower():
                altos.append(alerta.get("alert") or alerta.get("name") or "sem nome")
    if altos:
        print(f"ZAP reprovou com {len(altos)} alerta(s) HIGH: {'; '.join(altos)}")
        return 1
    print("zap_check OK: nenhum alerta HIGH no baseline")
    return 0


if __name__ == "__main__":
    sys.exit(main())
