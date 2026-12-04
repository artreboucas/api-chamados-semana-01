# API de chamados de suporte — Semana 02

**Estudante:** Arthur Rebouças do Carmo

## Objetivo

Evoluir a API de chamados de suporte desenvolvida na Semana 01, utilizando Python, Flask e uv. Nesta etapa, é possível cadastrar, listar e consultar chamados por identificador. Os dados são armazenados em uma lista Python, em memória, sem banco de dados. Ao reiniciar o servidor, os chamados são perdidos.

## Requisitos

- Python 3.10 ou superior
- uv ([instruções de instalação](https://docs.astral.sh/uv/getting-started/installation/))

## Instalação

No terminal, dentro da pasta do projeto, execute:

```bash
uv sync --locked
```

## Execução

Execute o comando abaixo, inclusive no GitHub Codespaces:

```bash
uv run flask --app app run --host=0.0.0.0 --port=5000
```

A API estará disponível em `http://localhost:5000`. No Codespaces, abra a URL encaminhada da porta 5000 na aba **Ports** (Portas).

## Endpoints

| Método | Rota | Descrição | Status HTTP |
| --- | --- | --- | --- |
| GET | `/` | Verifica o funcionamento da API | 200 |
| POST | `/chamados` | Cadastra um chamado | 201 |
| GET | `/chamados` | Lista todos os chamados | 200 |
| GET | `/chamados/{id}` | Consulta um chamado pelo identificador | 200 ou 404 |

As respostas das operações são retornadas em JSON (`application/json`).

## Exemplos de uso

Com o servidor em execução, abra outro terminal (Bash, Git Bash ou Codespaces).

### Verificar a rota inicial

```bash
curl -i http://localhost:5000/
```

Resposta: HTTP 200.

```json
{"mensagem": "API de chamados em funcionamento"}
```

### Cadastrar um chamado

```bash
curl -i -X POST http://localhost:5000/chamados \
  -H "Content-Type: application/json" \
  -d '{"titulo":"Impressora sem conexão","descricao":"A impressora do laboratório não aparece na rede.","solicitante":"Ana","prioridade":"media"}'
```

Resposta: HTTP 201. Exemplo para o primeiro chamado cadastrado:

```json
{
  "id": 1,
  "titulo": "Impressora sem conexão",
  "descricao": "A impressora do laboratório não aparece na rede.",
  "solicitante": "Ana",
  "prioridade": "media",
  "status": "aberto"
}
```

O identificador é gerado automaticamente e cada novo chamado é armazenado sem sobrescrever os anteriores. O status inicial é sempre `aberto`.

### Listar os chamados

```bash
curl -i http://localhost:5000/chamados
```

Resposta: HTTP 200 e um array JSON com todos os chamados cadastrados. Se ainda não houver chamados, o retorno será `[]`.

### Consultar um chamado por identificador

```bash
curl -i http://localhost:5000/chamados/1
```

Resposta: HTTP 200 e os dados do chamado de ID 1, caso exista.

Para testar um identificador inexistente (por exemplo, após cadastrar apenas um chamado):

```bash
curl -i http://localhost:5000/chamados/999
```

Resposta: HTTP 404.

```json
{"mensagem": "Chamado não encontrado"}
```

## Testes automatizados

```bash
uv run --locked python -m unittest -v
```

Os testes verificam a rota inicial, listagem vazia, cadastro de múltiplos chamados, consulta por ID, retorno 404 e o tipo de conteúdo JSON.

Para encerrar o servidor, pressione `Ctrl+C`.
