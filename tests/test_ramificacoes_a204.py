"""Cobertura de ramificacoes (A204, ESP-14) sobre avaliar().

Cada transferencia de controle da decisao exercitada dos dois lados:
lista vazia, tipo fora do recorte, lugar triplo, duplo e simples.
Exercitar ramificacao mede alcance do teste, nao prova correcao.
"""

from pathlib import Path

from src.tres_alertas import avaliar

RAIZ = Path(__file__).resolve().parents[1]


def test_sem_alerta_recusa_com_vazio_nomeado():
    assert avaliar({})["vazio"] is True
    assert avaliar({"alertas": []})["ok"] is False
    assert avaliar({"alertas": "calor"})["ok"] is False


def test_tipo_fora_do_recorte_recusa_o_lote():
    r = avaliar({"alertas": [{"tipo": "granizo", "lugar": "Sul"}]})
    assert r["ok"] is False
    r2 = avaliar({"alertas": ["calor"]})
    assert r2["ok"] is False


def test_lugar_triplo_duplo_e_simples_no_ranking():
    r = avaliar(
        {
            "alertas": [
                {"tipo": "calor", "lugar": "Vale", "municipios": 10},
                {"tipo": "umidade", "lugar": "Vale", "municipios": 5},
                {"tipo": "tempestade", "lugar": "Vale"},
                {"tipo": "calor", "lugar": "Serra", "municipios": 3},
                {"tipo": "umidade", "lugar": "Serra"},
                {"tipo": "tempestade", "lugar": "Costa"},
            ]
        }
    )
    assert r["ok"] is True
    assert r["triplos"] == ["Vale"]
    assert r["duplos"] == ["Serra"]
    assert r["lugares"] == 3
    assert r["municipios_somados"] == 18
    assert r["ranking"][0]["lugar"] == "Vale"
    assert r["ranking"][-1]["lugar"] == "Costa"


def test_lugar_ausente_vira_sem_lugar_sem_quebrar():
    r = avaliar({"alertas": [{"tipo": "calor"}]})
    assert r["ranking"][0]["lugar"] == "sem lugar"


def test_artefatos_da_passada_presentes():
    assert "PW.2" in (RAIZ / "docs/REVISAO-DESENHO-SEGURANCA.md").read_text()
    assert "DiRT" in (RAIZ / "docs/SLO.md").read_text()
    assert "2027-01-01" in (RAIZ / "docs/ESPECIALISTAS.md").read_text()
