from itertools import count
from threading import Lock


class Chamados:
    """Armazenamento de chamados em memória durante a execução."""

    def __init__(self):
        self.registros = {}
        self.proximo_id = count(1)
        self.lock = Lock()

    def cadastrar(self, dados):
        with self.lock:
            chamado = {
                "id": next(self.proximo_id),
                "titulo": dados["titulo"],
                "descricao": dados["descricao"],
                "solicitante": dados["solicitante"],
                "prioridade": dados["prioridade"],
                "status": "aberto",
            }
            self.registros[chamado["id"]] = chamado
            return chamado.copy()

    def listar(self):
        with self.lock:
            return [chamado.copy() for chamado in self.registros.values()]

    def consultar(self, id):
        with self.lock:
            chamado = self.registros.get(id)
            return chamado.copy() if chamado is not None else None

    def atualizar(self, id, dados):
        with self.lock:
            if id not in self.registros:
                return None
            chamado = {"id": id, **{campo: dados[campo] for campo in (
                "titulo", "descricao", "solicitante", "status", "prioridade"
            )}}
            self.registros[id] = chamado
            return chamado.copy()

    def excluir(self, id):
        with self.lock:
            return self.registros.pop(id, None) is not None
