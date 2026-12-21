# API de chamados de suporte — Semana 04

**Estudante:** Arthur Rebouças do Carmo

API REST em Python com Flask, persistência em SQLite e documentação Flasgger (Swagger 2.0).

## Requisitos

- Git;
- Python 3.10 ou superior;
- [uv](https://docs.astral.sh/uv/getting-started/installation/).

## Instalação e execução

```bash
git clone https://github.com/artreboucas/api-chamados-semana-01.git
cd api-chamados-semana-01
git checkout semana-04
uv sync                              # instala as dependências
uv run flask --app app init-db       # inicializa o banco
uv run flask --app app run --port 5000   # inicia a API
```

O banco é criado em `instance/chamados.db`. O `init-db` pode ser executado novamente sem apagar registros.

- API: <http://localhost:5000/>
- **Swagger UI:** <http://localhost:5000/apidocs/>

No GitHub Codespaces, abra a porta 5000 na aba **Ports** e acrescente `/apidocs/` à URL.

## Endpoints

| Método | Rota | Descrição | Status |
| --- | --- | --- | --- |
| GET | `/` | Verifica a API | 200 |
| POST | `/chamados` | Cadastra com status `aberto` | 201, 400 |
| GET | `/chamados` | Lista (ou `[]`) | 200 |
| GET | `/chamados/{id}` | Consulta por ID | 200, 404 |
| PUT | `/chamados/{id}` | Atualiza, preservando o ID | 200, 400, 404 |
| DELETE | `/chamados/{id}` | Exclui (sem corpo) | 204, 404 |

Todos os campos enviados são textos obrigatórios e não vazios.

## Exemplos de JSON

Cadastro (`POST /chamados`):

```json
{
  "titulo": "Impressora sem conexão",
  "descricao": "A impressora não aparece na rede.",
  "solicitante": "Ana",
  "prioridade": "media"
}
```

Atualização (`PUT /chamados/{id}`):

```json
{
  "titulo": "Impressora em manutenção",
  "descricao": "Equipe verificando a rede.",
  "solicitante": "Ana",
  "prioridade": "alta",
  "status": "em_atendimento"
}
```

## Testes

```bash
uv run python -m unittest -v
```

Os testes usam bancos temporários. Os testes via HTTP com reinício da API estão registrados em [TESTES.md](TESTES.md).
