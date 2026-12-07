# Registro de testes — Semana 03

**Estudante:** Arthur Rebouças do Carmo

## 1. Roteiro manual pela Swagger UI

**Situação:** pendente de execução manual. O ambiente de preparação não conseguiu instalar Flask e Flasgger por falha de resolução DNS do PyPI. Por isso, não foram observadas respostas HTTP reais e nenhum cenário manual é declarado aprovado.

Após instalar as dependências com `uv sync`, inicie um servidor novo e abra `/apidocs/`. Em cada operação, clique em **Try it out**, preencha os campos e clique em **Execute**. Registre o código e o corpo exibidos em **Server response**. Não reinicie o servidor durante o roteiro.

**Data da execução manual:** a preencher.

**ID A (primeiro cadastro):** a preencher com o ID retornado.

**ID B (segundo cadastro):** a preencher com o ID retornado.

Use os IDs retornados nas requisições. Nos passos 8 e 10, utilize o ID A após sua exclusão.

| Passo | Operação executada (roteiro) | Resultado esperado | Status e resultado observados | Situação |
| --- | --- | --- | --- | --- |
| 1 | GET `/chamados` | 200; `[]`. | A preencher. | Pendente |
| 2 | POST `/chamados` (A e B) | 201 nas duas requisições; IDs inteiros distintos; ambos com status `aberto` e dados enviados. | A preencher para A e B. | Pendente |
| 3 | GET `/chamados` | 200; array contendo A e B. | A preencher. | Pendente |
| 4 | GET `/chamados/{id}` (A e B) | 200 em ambas; dados correspondentes a cada ID. | A preencher para A e B. | Pendente |
| 5 | PUT `/chamados/{id}` (A) | 200; mesmo ID A e todos os cinco campos atualizados. | A preencher. | Pendente |
| 6 | GET `/chamados/{id}` (A e B) | 200 em ambas; A atualizado e B preservado. | A preencher para A e B. | Pendente |
| 7 | DELETE `/chamados/{id}` (A) | 204; corpo vazio. | A preencher. | Pendente |
| 8 | GET `/chamados/{id}` (A excluído) | 404; `{"mensagem":"Chamado não encontrado"}`. | A preencher. | Pendente |
| 9 | GET `/chamados` | 200; apenas B. | A preencher. | Pendente |
| 10 | PUT e DELETE `/chamados/{id}` (A excluído); GET `/chamados` para conferir | 404 nas duas operações, com mensagem JSON; GET 200 contendo apenas B, inalterado. | A preencher para PUT, DELETE e GET. | Pendente |

Substitua “A preencher” pelos resultados efetivamente observados e “Pendente” por “Sucesso” ou “Falha” conforme a comparação com o esperado. Se houver falha, registre o resultado original, a correção e o resultado da nova execução. Se reiniciar o servidor, repita o roteiro desde o passo 1 e utilize os novos IDs.

### JSON a enviar no passo 2 — cadastro A

```json
{
  "titulo": "Impressora sem conexão",
  "descricao": "A impressora não aparece na rede.",
  "solicitante": "Ana",
  "prioridade": "media"
}
```

### JSON a enviar no passo 2 — cadastro B

```json
{
  "titulo": "Monitor com defeito",
  "descricao": "O monitor não liga.",
  "solicitante": "João",
  "prioridade": "alta"
}
```

### JSON a enviar nos passos 5 e 10 — atualização

```json
{
  "titulo": "Impressora em manutenção",
  "descricao": "Equipe verificando a rede.",
  "solicitante": "Ana",
  "prioridade": "alta",
  "status": "em_atendimento"
}
```

Se enviar valores diferentes na Swagger UI, atualize os JSON acima para refletir o que foi efetivamente utilizado.

### Correções e novas execuções manuais

A preencher somente se houver falhas durante a execução.

## 2. Verificações complementares realizadas na preparação

Comando executado: `python -m unittest -v test_chamados`.

| Teste | Resultado observado | Situação |
| --- | --- | --- |
| CRUD do armazenamento em memória | Todas as asserções aprovadas, incluindo preservação do segundo registro e operações com ID inexistente. | Sucesso |
| ID não reutilizado após exclusão | Asserções aprovadas; novo chamado com ID distinto dos anteriores. | Sucesso |
| Proteção do ID e status inicial | Asserções aprovadas; cadastro define status aberto e atualização preserva ID. | Sucesso |

Resultado: 3 testes executados, todos aprovados (`OK`). Esses testes verificam a lógica Python, não a camada HTTP.

Verificação de sintaxe: `python -m py_compile app.py chamados.py test_app.py test_chamados.py` — sucesso. Os seis blocos YAML da documentação foram analisados com PyYAML sem erros de sintaxe e contêm tags e respostas.

A tentativa de `uv sync` falhou por indisponibilidade de resolução DNS de `pypi.org`. Os testes HTTP em `test_app.py` e a geração efetiva da especificação pelo Flasgger ainda precisam ser executados após instalar as dependências. A execução manual exigida no item 1 também continua pendente.
