"""Operações de chamados no SQLite, com SQL parametrizado."""

# Maior inteiro aceito pelo SQLite; IDs acima disso não existem.
MAIOR_ID = 2**63 - 1


def consultar(banco, id):
    if id > MAIOR_ID:
        return None
    linha = banco.execute(
        "SELECT id, titulo, descricao, solicitante, prioridade, status "
        "FROM chamados WHERE id = ?",
        (id,),
    ).fetchone()
    return dict(linha) if linha is not None else None


def listar(banco):
    linhas = banco.execute(
        "SELECT id, titulo, descricao, solicitante, prioridade, status "
        "FROM chamados ORDER BY id"
    ).fetchall()
    return [dict(linha) for linha in linhas]


def cadastrar(banco, dados):
    with banco:  # confirma (commit) ou desfaz em caso de erro
        cursor = banco.execute(
            "INSERT INTO chamados (titulo, descricao, solicitante, prioridade, status) "
            "VALUES (?, ?, ?, ?, ?)",
            (dados["titulo"], dados["descricao"], dados["solicitante"],
             dados["prioridade"], "aberto"),
        )
    return consultar(banco, cursor.lastrowid)


def atualizar(banco, id, dados):
    if id > MAIOR_ID:
        return None
    with banco:
        cursor = banco.execute(
            "UPDATE chamados SET titulo = ?, descricao = ?, solicitante = ?, "
            "prioridade = ?, status = ? WHERE id = ?",
            (dados["titulo"], dados["descricao"], dados["solicitante"],
             dados["prioridade"], dados["status"], id),
        )
    return consultar(banco, id) if cursor.rowcount else None


def excluir(banco, id):
    if id > MAIOR_ID:
        return False
    with banco:
        cursor = banco.execute("DELETE FROM chamados WHERE id = ?", (id,))
    return cursor.rowcount > 0
