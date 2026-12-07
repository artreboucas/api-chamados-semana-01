from flask import Flask, jsonify, request
from flasgger import Swagger

from chamados import Chamados


def create_app():
    app = Flask(__name__)
    chamados = Chamados()
    app.config["SWAGGER"] = {
        "title": "API de chamados de suporte",
        "uiversion": 3,
    }
    Swagger(app, template={
        "swagger": "2.0",
        "info": {
            "title": "API de chamados de suporte",
            "description": "CRUD de chamados em memória — Semana 03",
            "version": "1.0.0",
        },
        "produces": ["application/json"],
        "definitions": {
            "Cadastro": {
                "type": "object",
                "required": ["titulo", "descricao", "solicitante", "prioridade"],
                "properties": {
                    "titulo": {"type": "string", "example": "Impressora sem conexão"},
                    "descricao": {"type": "string", "example": "A impressora não aparece na rede."},
                    "solicitante": {"type": "string", "example": "Ana"},
                    "prioridade": {"type": "string", "example": "media"},
                },
            },
            "Atualizacao": {
                "type": "object",
                "required": ["titulo", "descricao", "solicitante", "status", "prioridade"],
                "properties": {
                    "titulo": {"type": "string", "example": "Impressora em manutenção"},
                    "descricao": {"type": "string", "example": "Equipe verificando a rede."},
                    "solicitante": {"type": "string", "example": "Ana"},
                    "status": {"type": "string", "example": "em_atendimento"},
                    "prioridade": {"type": "string", "example": "alta"},
                },
            },
            "Chamado": {
                "type": "object",
                "required": ["id", "titulo", "descricao", "solicitante", "status", "prioridade"],
                "properties": {
                    "id": {"type": "integer", "example": 1},
                    "titulo": {"type": "string", "example": "Impressora sem conexão"},
                    "descricao": {"type": "string", "example": "A impressora não aparece na rede."},
                    "solicitante": {"type": "string", "example": "Ana"},
                    "status": {"type": "string", "example": "aberto"},
                    "prioridade": {"type": "string", "example": "media"},
                },
            },
            "NaoEncontrado": {
                "type": "object",
                "required": ["mensagem"],
                "properties": {"mensagem": {"type": "string", "example": "Chamado não encontrado"}},
            },
        },
    })

    def nao_encontrado():
        return jsonify(mensagem="Chamado não encontrado"), 404

    @app.get("/")
    def inicio():
        """Verifica se a API está em funcionamento.
        ---
        tags:
          - Geral
        responses:
          200:
            description: API em funcionamento.
            schema:
              type: object
              properties:
                mensagem:
                  type: string
                  example: API de chamados em funcionamento
        """
        return jsonify(mensagem="API de chamados em funcionamento"), 200

    @app.post("/chamados")
    def cadastrar_chamado():
        """Cadastra um chamado com ID único e status inicial aberto.
        ---
        tags:
          - Chamados
        consumes:
          - application/json
        parameters:
          - name: corpo
            in: body
            required: true
            description: Dados do novo chamado.
            schema:
              $ref: '#/definitions/Cadastro'
        responses:
          201:
            description: Chamado cadastrado com sucesso.
            schema:
              $ref: '#/definitions/Chamado'
        """
        return jsonify(chamados.cadastrar(request.get_json())), 201

    @app.get("/chamados")
    def listar_chamados():
        """Lista todos os chamados; retorna um array vazio quando não há registros.
        ---
        tags:
          - Chamados
        responses:
          200:
            description: Lista de chamados cadastrados.
            schema:
              type: array
              items:
                $ref: '#/definitions/Chamado'
        """
        return jsonify(chamados.listar()), 200

    @app.get("/chamados/<int:id>")
    def consultar_chamado(id):
        """Consulta um chamado pelo identificador informado.
        ---
        tags:
          - Chamados
        parameters:
          - name: id
            in: path
            required: true
            type: integer
            description: Identificador do chamado.
        responses:
          200:
            description: Chamado encontrado.
            schema:
              $ref: '#/definitions/Chamado'
          404:
            description: Chamado não encontrado.
            schema:
              $ref: '#/definitions/NaoEncontrado'
        """
        chamado = chamados.consultar(id)
        if chamado is None:
            return nao_encontrado()
        return jsonify(chamado), 200

    @app.put("/chamados/<int:id>")
    def atualizar_chamado(id):
        """Atualiza os cinco campos editáveis de um chamado, preservando seu ID.
        ---
        tags:
          - Chamados
        consumes:
          - application/json
        parameters:
          - name: id
            in: path
            required: true
            type: integer
            description: Identificador do chamado a atualizar.
          - name: corpo
            in: body
            required: true
            description: Novos valores de todos os campos editáveis.
            schema:
              $ref: '#/definitions/Atualizacao'
        responses:
          200:
            description: Chamado atualizado com sucesso.
            schema:
              $ref: '#/definitions/Chamado'
          404:
            description: Chamado não encontrado.
            schema:
              $ref: '#/definitions/NaoEncontrado'
        """
        if chamados.consultar(id) is None:
            return nao_encontrado()
        chamado = chamados.atualizar(id, request.get_json())
        if chamado is None:
            return nao_encontrado()
        return jsonify(chamado), 200

    @app.delete("/chamados/<int:id>")
    def excluir_chamado(id):
        """Exclui um chamado pelo identificador informado.
        ---
        tags:
          - Chamados
        parameters:
          - name: id
            in: path
            required: true
            type: integer
            description: Identificador do chamado a excluir.
        responses:
          204:
            description: Chamado excluído com sucesso. Resposta sem corpo.
          404:
            description: Chamado não encontrado.
            schema:
              $ref: '#/definitions/NaoEncontrado'
        """
        if not chamados.excluir(id):
            return nao_encontrado()
        return "", 204

    return app


app = create_app()
