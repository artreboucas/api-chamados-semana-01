import tempfile
import unittest
from pathlib import Path

from app import create_app
from banco import inicializar_banco
from test_chamados import PRIMEIRO, SEGUNDO, ATUALIZACAO


class TestAPI(unittest.TestCase):
    def setUp(self):
        pasta = tempfile.TemporaryDirectory()
        self.addCleanup(pasta.cleanup)
        self.config = {"DATABASE": str(Path(pasta.name) / "teste.db"), "TESTING": True}
        self.app = create_app(self.config)
        with self.app.app_context():
            inicializar_banco()
        self.client = self.app.test_client()

    def verificar(self, resposta, status, dados):
        self.assertEqual(resposta.status_code, status)
        self.assertEqual(resposta.mimetype, 'application/json')
        self.assertEqual(resposta.get_json(), dados)

    def test_inicio(self):
        self.verificar(self.client.get('/'), 200, {'mensagem': 'API de chamados em funcionamento'})

    def test_crud_completo(self):
        self.verificar(self.client.get('/chamados'), 200, [])
        resposta_a = self.client.post('/chamados', json=PRIMEIRO)
        resposta_b = self.client.post('/chamados', json=SEGUNDO)
        a, b = resposta_a.get_json(), resposta_b.get_json()
        self.verificar(resposta_a, 201, {**PRIMEIRO, 'id': a['id'], 'status': 'aberto'})
        self.verificar(resposta_b, 201, {**SEGUNDO, 'id': b['id'], 'status': 'aberto'})
        self.assertIsInstance(a['id'], int)
        self.assertIsInstance(b['id'], int)
        self.assertNotEqual(a['id'], b['id'])
        rota_a, rota_b = f"/chamados/{a['id']}", f"/chamados/{b['id']}"
        self.verificar(self.client.get('/chamados'), 200, [a, b])
        self.verificar(self.client.get(rota_a), 200, a)
        self.verificar(self.client.get(rota_b), 200, b)
        atualizado = {**ATUALIZACAO, 'id': a['id']}
        self.verificar(self.client.put(rota_a, json=ATUALIZACAO), 200, atualizado)
        self.verificar(self.client.get(rota_a), 200, atualizado)
        self.verificar(self.client.get(rota_b), 200, b)
        resposta = self.client.delete(rota_a)
        self.assertEqual(resposta.status_code, 204)
        self.assertEqual(resposta.data, b'')
        erro = {'mensagem': 'Chamado não encontrado'}
        self.verificar(self.client.get(rota_a), 404, erro)
        self.verificar(self.client.get('/chamados'), 200, [b])
        self.verificar(self.client.put(rota_a, json=ATUALIZACAO), 404, erro)
        self.verificar(self.client.delete(rota_a), 404, erro)
        self.verificar(self.client.get('/chamados'), 200, [b])
        c = self.client.post('/chamados', json=PRIMEIRO).get_json()
        self.assertNotIn(c['id'], (a['id'], b['id']))

    def test_persistencia_e_reinicializacao(self):
        criado = self.client.post('/chamados', json=PRIMEIRO).get_json()
        nova = create_app(self.config)
        with nova.app_context():
            inicializar_banco()  # não pode apagar registros
        self.verificar(nova.test_client().get(f"/chamados/{criado['id']}"), 200, criado)

    def test_validacao(self):
        for corpo in ({}, [], {**PRIMEIRO, 'titulo': '  '}, {**PRIMEIRO, 'prioridade': 1}):
            self.assertEqual(self.client.post('/chamados', json=corpo).status_code, 400)
        self.assertEqual(self.client.post('/chamados', data='x').status_code, 400)
        criado = self.client.post('/chamados', json=PRIMEIRO).get_json()
        rota = f"/chamados/{criado['id']}"
        self.assertEqual(self.client.put(rota, json=PRIMEIRO).status_code, 400)
        self.verificar(self.client.get(rota), 200, criado)

    def test_documentacao(self):
        self.assertEqual(self.client.get('/apidocs/').status_code, 200)
        resposta = self.client.get('/apispec_1.json')
        self.assertEqual(resposta.status_code, 200)
        spec = resposta.get_json()
        self.assertEqual(spec['swagger'], '2.0')
        for rota, metodo, codigos in [
            ('/', 'get', ['200']),
            ('/chamados', 'post', ['201']),
            ('/chamados', 'get', ['200']),
            ('/chamados/{id}', 'get', ['200', '404']),
            ('/chamados/{id}', 'put', ['200', '404']),
            ('/chamados/{id}', 'delete', ['204', '404']),
        ]:
            operacao = spec['paths'][rota][metodo]
            self.assertTrue(operacao.get('tags'))
            self.assertTrue(operacao.get('summary') or operacao.get('description'))
            for codigo in codigos:
                self.assertTrue(operacao['responses'][codigo]['description'])
            if '{id}' in rota:
                self.assertTrue(any(p.get('name') == 'id' and p.get('in') == 'path' and p.get('required') and p.get('type') == 'integer' for p in operacao['parameters']))
            if metodo in ('post', 'put'):
                corpo = next(p for p in operacao['parameters'] if p['in'] == 'body')
                self.assertTrue(corpo['required'])
                nome = corpo['schema']['$ref'].split('/')[-1]
                campos = {'titulo', 'descricao', 'solicitante', 'prioridade'}
                if metodo == 'put':
                    campos.add('status')
                self.assertEqual(set(spec['definitions'][nome]['required']), campos)
                for campo in campos:
                    self.assertEqual(spec['definitions'][nome]['properties'][campo]['type'], 'string')
                    self.assertIn('example', spec['definitions'][nome]['properties'][campo])


if __name__ == '__main__':
    unittest.main()
