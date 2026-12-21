import sqlite3
import unittest
from pathlib import Path

import chamados

PRIMEIRO = {"titulo": "Impressora sem conexão", "descricao": "A impressora não aparece na rede.", "solicitante": "Ana", "prioridade": "media"}
SEGUNDO = {"titulo": "Monitor com defeito", "descricao": "O monitor não liga.", "solicitante": "João", "prioridade": "alta"}
ATUALIZACAO = {"titulo": "Impressora em manutenção", "descricao": "Equipe verificando a rede.", "solicitante": "Ana", "prioridade": "alta", "status": "em_atendimento"}


class TestSQLite(unittest.TestCase):
    def setUp(self):
        self.banco = sqlite3.connect(":memory:")
        self.banco.row_factory = sqlite3.Row
        self.addCleanup(self.banco.close)
        self.banco.executescript(Path(__file__).with_name("schema.sql").read_text(encoding="utf-8"))

    def test_operacoes_preservam_outros_registros(self):
        a = chamados.cadastrar(self.banco, PRIMEIRO)
        b = chamados.cadastrar(self.banco, SEGUNDO)
        atualizado = chamados.atualizar(self.banco, a["id"], ATUALIZACAO)
        self.assertEqual(atualizado, {**ATUALIZACAO, "id": a["id"]})
        self.assertEqual(chamados.listar(self.banco), [atualizado, b])
        self.assertTrue(chamados.excluir(self.banco, a["id"]))
        self.assertFalse(chamados.excluir(self.banco, a["id"]))
        self.assertIsNone(chamados.atualizar(self.banco, a["id"], ATUALIZACAO))
        self.assertEqual(chamados.listar(self.banco), [b])


if __name__ == "__main__":
    unittest.main()
