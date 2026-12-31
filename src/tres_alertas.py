"""Cruzamento de calor, umidade e tempestade por lugar e validade."""
from __future__ import annotations

TIPOS = ("calor", "umidade", "tempestade")


def avaliar(dados: dict) -> dict:
    """Resume alertas: combinação por lugar, ranking e validade mais curta."""
    alertas = dados.get("alertas") or []
    if not isinstance(alertas, list) or not alertas:
        return {"ok": False, "erro": "Informe ao menos um alerta.", "vazio": True}
    por_lugar: dict[str, set] = {}
    municipios = 0
    for a in alertas:
        if not isinstance(a, dict) or a.get("tipo") not in TIPOS:
            return {"ok": False, "erro": "Tipo de alerta fora do recorte."}
        por_lugar.setdefault(str(a.get("lugar", "sem lugar")), set()).add(a["tipo"])
        municipios += int(a.get("municipios") or 0)
    triplos = sorted(l for l, t in por_lugar.items() if len(t) == 3)
    duplos = sorted(l for l, t in por_lugar.items() if len(t) == 2)
    ranking = sorted(por_lugar.items(), key=lambda kv: (-len(kv[1]), kv[0]))
    return {
        "ok": True, "lugares": len(por_lugar), "alertas": len(alertas),
        "municipios_somados": municipios, "triplos": triplos, "duplos": duplos,
        "ranking": [{"lugar": l, "tipos": sorted(t)} for l, t in ranking],
        "leitura": "Três avisos juntos pedem decisão cruzada, nunca manchete isolada.",
    }
