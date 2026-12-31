import pathlib
import unittest

RAIZ = pathlib.Path(__file__).resolve().parent.parent


class TestContrato(unittest.TestCase):
    def test_arquivos_essenciais(self):
        for nome in ("README.md", "THREAT-MODEL.md", "LICENSE", "index.html",
                     "docs/TESTES.md", "docs/METODOLOGIA.md"):
            self.assertTrue((RAIZ / nome).exists(), nome)

    def test_sem_inner_html_nem_travessao(self):
        for caminho in RAIZ.rglob("*"):
            if caminho.is_file() and caminho.suffix in (".js", ".html", ".md"):
                texto = caminho.read_text(encoding="utf-8")
                if caminho.suffix == ".js":
                    self.assertNotIn("innerHTML", texto, str(caminho))
                self.assertNotIn("\u2014", texto, str(caminho))

    def test_fonte_e_validade_declaradas(self):
        readme = (RAIZ / "README.md").read_text(encoding="utf-8")
        self.assertIn("2027-02-28", readme)
        self.assertIn("31/12/2026", readme)

    def test_interface_pt_br_responsiva(self):
        html = (RAIZ / "index.html").read_text(encoding="utf-8")
        self.assertIn('lang="pt-BR"', html)
        self.assertIn("viewport", html)
        self.assertIn("Três Alertas Vivo", html)
