import sqlite3
from pathlib import Path

import click
from flask import current_app, g


def obter_banco():
    """Abre uma conexão por requisição."""
    if "banco" not in g:
        g.banco = sqlite3.connect(current_app.config["DATABASE"])
        g.banco.row_factory = sqlite3.Row
    return g.banco


def fechar_banco(erro=None):
    banco = g.pop("banco", None)
    if banco is not None:
        banco.close()


def inicializar_banco():
    """Cria as tabelas que faltam, sem apagar registros existentes."""
    Path(current_app.config["DATABASE"]).parent.mkdir(parents=True, exist_ok=True)
    esquema = Path(__file__).with_name("schema.sql").read_text(encoding="utf-8")
    obter_banco().executescript(esquema)


@click.command("init-db")
def comando_init_db():
    """Inicializa o banco SQLite."""
    inicializar_banco()
    click.echo("Banco inicializado.")


def registrar(app):
    app.teardown_appcontext(fechar_banco)
    app.cli.add_command(comando_init_db)
