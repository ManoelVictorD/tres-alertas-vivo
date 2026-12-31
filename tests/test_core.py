import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent.parent / 'src'))
import unittest

from tres_alertas import avaliar

BASE = [
    {"lugar": "RS", "tipo": "calor", "municipios": 100},
    {"lugar": "RS", "tipo": "umidade", "municipios": 90},
    {"lugar": "RS", "tipo": "tempestade", "municipios": 80},
    {"lugar": "MG", "tipo": "calor", "municipios": 200},
]


class TestTresAlertas(unittest.TestCase):
    def test_triplo(self):
        r = avaliar({"alertas": BASE})
        self.assertEqual(r["triplos"], ["RS"])
        self.assertEqual(r["municipios_somados"], 470)

    def test_ranking(self):
        self.assertEqual(avaliar({"alertas": BASE})["ranking"][0]["lugar"], "RS")

    def test_vazio(self):
        r = avaliar({"alertas": []})
        self.assertFalse(r["ok"])
        self.assertTrue(r["vazio"])

    def test_tipo_invalido(self):
        self.assertFalse(avaliar({"alertas": [{"lugar": "X", "tipo": "neve"}]})["ok"])

    def test_duplo(self):
        dados = BASE[:2]
        self.assertEqual(avaliar({"alertas": dados})["duplos"], ["RS"])
