# Registro de testes — Semana 04

**Estudante:** Arthur Rebouças do Carmo
**Data:** 21/12/2026

## Testes HTTP com persistência

Executados por um script cliente HTTP em Python contra o servidor Flask, com um banco SQLite em arquivo novo. Os IDs usados são os retornados pela API (A = 1, B = 2).

| Nº | Operação | Esperado | Observado | Situação |
| --- | --- | --- | --- | --- |
| 1 | Cadastro A: `POST /chamados` | 201 | 201, `{"descricao": "A impressora não aparece na rede.", "id": 1, "prioridade": "media", "solicitante": "Ana", "status": "aberto", "titulo": "Impressora sem conexão"}` | Sucesso |
| 2 | Cadastro B: `POST /chamados` | 201 | 201, `{"descricao": "O monitor não liga.", "id": 2, "prioridade": "alta", "solicitante": "João", "status": "aberto", "titulo": "Monitor com defeito"}` | Sucesso |
| — | **API reiniciada** | — | Processo encerrado e iniciado novamente | — |
| 3 | A persistiu: `GET /chamados/1` | 200 | 200, `{"descricao": "A impressora não aparece na rede.", "id": 1, "prioridade": "media", "solicitante": "Ana", "status": "aberto", "titulo": "Impressora sem conexão"}` | Sucesso |
| 4 | Listagem: `GET /chamados` | 200 | 200, `[{"descricao": "A impressora não aparece na rede.", "id": 1, "prioridade": "media", "solicitante": "Ana", "status": "aberto", "titulo": "Impressora sem conexão"}, {"descricao": "O monitor não liga.", "id": 2, "prioridade": "alta", "solicitante": "João", "status": "aberto", "titulo": "Monitor com defeito"}]` | Sucesso |
| 5 | Atualiza A: `PUT /chamados/1` | 200 | 200, `{"descricao": "Equipe verificando a rede.", "id": 1, "prioridade": "alta", "solicitante": "Ana", "status": "em_atendimento", "titulo": "Impressora em manutenção"}` | Sucesso |
| — | **API reiniciada** | — | Processo encerrado e iniciado novamente | — |
| 6 | Atualização persistiu: `GET /chamados/1` | 200 | 200, `{"descricao": "Equipe verificando a rede.", "id": 1, "prioridade": "alta", "solicitante": "Ana", "status": "em_atendimento", "titulo": "Impressora em manutenção"}` | Sucesso |
| 7 | B não mudou: `GET /chamados/2` | 200 | 200, `{"descricao": "O monitor não liga.", "id": 2, "prioridade": "alta", "solicitante": "João", "status": "aberto", "titulo": "Monitor com defeito"}` | Sucesso |
| 8 | Exclui A: `DELETE /chamados/1` | 204 | 204, sem corpo | Sucesso |
| — | **API reiniciada** | — | Processo encerrado e iniciado novamente | — |
| 9 | A continua excluído: `GET /chamados/1` | 404 | 404, `{"mensagem": "Chamado não encontrado"}` | Sucesso |
| 10 | B não mudou: `GET /chamados/2` | 200 | 200, `{"descricao": "O monitor não liga.", "id": 2, "prioridade": "alta", "solicitante": "João", "status": "aberto", "titulo": "Monitor com defeito"}` | Sucesso |
| 11 | Consulta inexistente: `GET /chamados/999999` | 404 | 404, `{"mensagem": "Chamado não encontrado"}` | Sucesso |
| 12 | Atualização inexistente: `PUT /chamados/999999` | 404 | 404, `{"mensagem": "Chamado não encontrado"}` | Sucesso |
| 13 | Exclusão inexistente: `DELETE /chamados/999999` | 404 | 404, `{"mensagem": "Chamado não encontrado"}` | Sucesso |
| 14 | Atualizar excluído: `PUT /chamados/1` | 404 | 404, `{"mensagem": "Chamado não encontrado"}` | Sucesso |
| 15 | Excluir excluído: `DELETE /chamados/1` | 404 | 404, `{"mensagem": "Chamado não encontrado"}` | Sucesso |
| 16 | Cadastro sem campos: `POST /chamados` | 400 | 400, `{"mensagem": "Campos obrigatórios ausentes ou inválidos: titulo, descricao, solicitante, prioridade"}` | Sucesso |
| 17 | Listagem final: `GET /chamados` | 200 | 200, `[{"descricao": "O monitor não liga.", "id": 2, "prioridade": "alta", "solicitante": "João", "status": "aberto", "titulo": "Monitor com defeito"}]` | Sucesso |
| 18 | Exclui B: `DELETE /chamados/2` | 204 | 204, sem corpo | Sucesso |
| 19 | Listagem vazia: `GET /chamados` | 200 | 200, `[]` | Sucesso |

## Testes automatizados

`uv run python -m unittest -v`: todos aprovados.
