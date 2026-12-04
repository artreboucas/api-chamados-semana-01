import unittest

from app import app, chamados


class TestChamados(unittest.TestCase):
    def setUp(self):
        chamados.clear()
        self.client = app.test_client()
        self.dados = {
            "titulo": "Impressora sem conexão",
            "descricao": "A impressora do laboratório não aparece na rede.",
            "solicitante": "Ana",
            "prioridade": "media",
        }

    def tearDown(self):
        chamados.clear()

    def verificar_resposta(self, resposta, status, dados):
        self.assertEqual(resposta.status_code, status)
        self.assertEqual(resposta.mimetype, "application/json")
        self.assertEqual(resposta.get_json(), dados)

    def test_inicio(self):
        self.verificar_resposta(self.client.get("/"), 200,
                                {"mensagem": "API de chamados em funcionamento"})

    def test_listagem_vazia(self):
        self.verificar_resposta(self.client.get("/chamados"), 200, [])

    def test_cadastro(self):
        resposta = self.client.post("/chamados", json=self.dados)
        esperado = {**self.dados, "id": 1, "status": "aberto"}
        self.verificar_resposta(resposta, 201, esperado)
        self.verificar_resposta(self.client.get("/chamados"), 200, [esperado])

    def test_multiplos_chamados_e_consulta(self):
        primeiro = self.client.post("/chamados", json=self.dados).get_json()
        outros_dados = {**self.dados, "titulo": "Monitor com defeito", "solicitante": "João"}
        segundo = self.client.post("/chamados", json=outros_dados).get_json()
        self.assertIsInstance(primeiro["id"], int)
        self.assertIsInstance(segundo["id"], int)
        self.assertNotEqual(primeiro["id"], segundo["id"])
        self.verificar_resposta(self.client.get("/chamados"), 200, [primeiro, segundo])
        self.verificar_resposta(self.client.get(f"/chamados/{primeiro['id']}"), 200, primeiro)
        self.verificar_resposta(self.client.get(f"/chamados/{segundo['id']}"), 200, segundo)

    def test_chamado_inexistente(self):
        self.client.post("/chamados", json=self.dados)
        self.verificar_resposta(self.client.get("/chamados/999"), 404,
                                {"mensagem": "Chamado não encontrado"})


if __name__ == "__main__":
    unittest.main()
