# API de chamados de suporte — Semana 03

**Estudante:** Arthur Rebouças do Carmo

## Objetivo

Completar o CRUD de chamados de suporte com Python e Flask, documentar a API com Flasgger (Swagger 2.0) e testar suas operações pela Swagger UI. Os registros são armazenados em um dicionário Python, em memória, e desaparecem quando o servidor é reiniciado. Um contador independente garante IDs inteiros únicos durante a execução, mesmo após exclusões.

## Requisitos e instalação

- Python 3.10 ou superior;
- uv ([instruções de instalação](https://docs.astral.sh/uv/getting-started/installation/)).

Na pasta do projeto, execute:

```bash
uv sync
```

Flask e Flasgger estão declarados em `pyproject.toml`. O comando acima instala as dependências e gera ou atualiza o `uv.lock` para esta versão. O arquivo de lock da Semana 02 não deve ser considerado atualizado até executar esse comando. Após a instalação, mantenha o `uv.lock` atualizado no repositório.

## Execução

```bash
uv run flask --app app run --host=0.0.0.0 --port=5000
```

Acesse:

- API: <http://localhost:5000/>
- Swagger UI: <http://localhost:5000/apidocs/>
- Especificação Swagger 2.0 em JSON: <http://localhost:5000/apispec_1.json>

No GitHub Codespaces, abra a porta 5000 na aba **Ports** e acrescente `/apidocs/` à URL encaminhada para acessar a documentação. Não reinicie o servidor durante o roteiro de testes manuais.

## Endpoints

| Método | Rota | Descrição | Status HTTP |
| --- | --- | --- | --- |
| GET | `/` | Verifica o funcionamento da API | 200 |
| POST | `/chamados` | Cadastra um chamado com status inicial `aberto` | 201 |
| GET | `/chamados` | Lista os chamados, ou `[]` se estiver vazia | 200 |
| GET | `/chamados/{id}` | Consulta um chamado | 200 ou 404 |
| PUT | `/chamados/{id}` | Atualiza os cinco campos editáveis, sem alterar o ID | 200 ou 404 |
| DELETE | `/chamados/{id}` | Exclui um chamado; sucesso sem corpo | 204 ou 404 |

As operações retornam JSON (`application/json`), exceto o DELETE bem-sucedido, que retorna HTTP 204 sem corpo. Para um identificador inteiro não encontrado, a API retorna HTTP 404 e `{"mensagem":"Chamado não encontrado"}`. A validação completa de entradas não faz parte desta etapa.

## Exemplos de uso na Swagger UI

Abra `/apidocs/`, expanda a operação desejada, clique em **Try it out**, preencha o corpo ou o ID quando necessário e clique em **Execute**.

### Cadastro — POST /chamados

```json
{
  "titulo": "Impressora sem conexão",
  "descricao": "A impressora não aparece na rede.",
  "solicitante": "Ana",
  "prioridade": "media"
}
```

Resposta esperada: HTTP 201, com os campos enviados, ID inteiro gerado e status `aberto`.

### Atualização — PUT /chamados/{id}

Informe o ID retornado pelo cadastro. Envie todos os cinco campos editáveis:

```json
{
  "titulo": "Impressora em manutenção",
  "descricao": "Equipe verificando a rede.",
  "solicitante": "Ana",
  "prioridade": "alta",
  "status": "em_atendimento"
}
```

Resposta esperada: HTTP 200 com o mesmo ID e os dados atualizados. A atualização não cria um novo registro.

### Consulta e exclusão

Informe um ID existente nas operações GET ou DELETE. Após excluir um chamado, a consulta ao seu ID deve retornar HTTP 404. A listagem deve preservar os outros registros.

## Testes

O roteiro manual com os dez cenários, corpos JSON e campos para os resultados observados está em [TESTES.md](TESTES.md). Execute-o pela Swagger UI antes de criar a tag de entrega.

Testes automatizados complementares:

```bash
uv run python -m unittest -v
```

- `test_chamados.py`: regras do armazenamento em memória, incluindo a não reutilização de IDs.
- `test_app.py`: operações HTTP e contrato de documentação Swagger.

É possível executar apenas os testes da lógica de armazenamento sem dependências externas:

```bash
python -m unittest -v test_chamados
```

Os testes automatizados não substituem o roteiro manual exigido pela atividade.

Para encerrar o servidor, pressione `Ctrl+C`.
