from flask import Flask, jsonify, request

app = Flask(__name__)

chamados = []


@app.get("/")
def inicio():
    return jsonify(mensagem="API de chamados em funcionamento"), 200


@app.post("/chamados")
def cadastrar_chamado():
    dados = request.get_json()

    chamado = {
        "id": len(chamados) + 1,
        "titulo": dados["titulo"],
        "descricao": dados["descricao"],
        "solicitante": dados["solicitante"],
        "prioridade": dados["prioridade"],
        "status": "aberto",
    }

    chamados.append(chamado)
    return jsonify(chamado), 201


@app.get("/chamados")
def listar_chamados():
    return jsonify(chamados), 200


@app.get("/chamados/<int:id>")
def consultar_chamado(id):
    for chamado in chamados:
        if chamado["id"] == id:
            return jsonify(chamado), 200

    return jsonify(mensagem="Chamado não encontrado"), 404
