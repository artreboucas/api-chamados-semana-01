import unittest
from chamados import Chamados

PRIMEIRO = {"titulo": "Impressora sem conexão", "descricao": "A impressora não aparece na rede.", "solicitante": "Ana", "prioridade": "media"}
SEGUNDO = {"titulo": "Monitor com defeito", "descricao": "O monitor não liga.", "solicitante": "João", "prioridade": "alta"}
ATUALIZACAO = {"titulo": "Impressora em manutenção", "descricao": "Equipe verificando a rede.", "solicitante": "Ana", "prioridade": "alta", "status": "em_atendimento"}


class TestArmazenamento(unittest.TestCase):
    def test_crud_completo(self):
        chamados = Chamados()
        self.assertEqual(chamados.listar(), [])
        a = chamados.cadastrar(PRIMEIRO)
        b = chamados.cadastrar(SEGUNDO)
        self.assertIsInstance(a['id'], int)
        self.assertIsInstance(b['id'], int)
        self.assertNotEqual(a['id'], b['id'])
        self.assertEqual(a, {**PRIMEIRO, 'id': a['id'], 'status': 'aberto'})
        self.assertEqual(b, {**SEGUNDO, 'id': b['id'], 'status': 'aberto'})
        self.assertEqual(chamados.listar(), [a, b])
        self.assertEqual(chamados.consultar(a['id']), a)
        self.assertEqual(chamados.consultar(b['id']), b)
        atualizado = chamados.atualizar(a['id'], ATUALIZACAO)
        self.assertEqual(atualizado, {**ATUALIZACAO, 'id': a['id']})
        self.assertEqual(chamados.consultar(a['id']), atualizado)
        self.assertEqual(chamados.consultar(b['id']), b)
        self.assertTrue(chamados.excluir(a['id']))
        self.assertIsNone(chamados.consultar(a['id']))
        self.assertEqual(chamados.listar(), [b])
        self.assertIsNone(chamados.atualizar(a['id'], ATUALIZACAO))
        self.assertFalse(chamados.excluir(a['id']))
        self.assertEqual(chamados.listar(), [b])

    def test_id_nao_reutilizado_apos_exclusao(self):
        chamados = Chamados()
        a = chamados.cadastrar(PRIMEIRO)
        b = chamados.cadastrar(SEGUNDO)
        chamados.excluir(a['id'])
        c = chamados.cadastrar(PRIMEIRO)
        self.assertNotIn(c['id'], (a['id'], b['id']))
        self.assertEqual(chamados.listar(), [b, c])

    def test_id_e_status_protegidos_no_cadastro(self):
        chamados = Chamados()
        registro = chamados.cadastrar({**PRIMEIRO, 'id': 999, 'status': 'fechado'})
        self.assertNotEqual(registro['id'], 999)
        self.assertEqual(registro['status'], 'aberto')
        atualizado = chamados.atualizar(registro['id'], {**ATUALIZACAO, 'id': 999})
        self.assertEqual(atualizado['id'], registro['id'])


if __name__ == '__main__':
    unittest.main()
