import unittest
from pathlib import Path

from processar import processar

AMOSTRAS = Path(__file__).resolve().parents[1] / "amostras"


class ProcessarTeste(unittest.TestCase):
    def test_fatura(self):
        resultado = processar((AMOSTRAS / "fatura.txt").read_text(encoding="utf-8"))
        self.assertEqual(resultado["tipo"], "fatura")
        self.assertEqual(resultado["datas"], ["12/03/2024"])
        self.assertEqual(resultado["valores"], [1250.0])
        self.assertGreater(resultado["pontos"]["fatura"], 0)

    def test_recibo(self):
        resultado = processar((AMOSTRAS / "recibo.txt").read_text(encoding="utf-8"))
        self.assertEqual(resultado["tipo"], "recibo")
        self.assertEqual(resultado["valores"], [350.0])

    def test_contrato(self):
        resultado = processar((AMOSTRAS / "contrato.txt").read_text(encoding="utf-8"))
        self.assertEqual(resultado["tipo"], "contrato")
        self.assertEqual(resultado["valores"], [8000.0])

    def test_identificacao(self):
        resultado = processar((AMOSTRAS / "bilhete.txt").read_text(encoding="utf-8"))
        self.assertEqual(resultado["tipo"], "identificacao")
        self.assertIn("04/07/1999", resultado["datas"])

    def test_desconhecido(self):
        resultado = processar((AMOSTRAS / "nota.txt").read_text(encoding="utf-8"))
        self.assertEqual(resultado["tipo"], "desconhecido")
        self.assertEqual(resultado["valores"], [])
        self.assertEqual(sum(resultado["pontos"].values()), 0)


if __name__ == "__main__":
    unittest.main()
