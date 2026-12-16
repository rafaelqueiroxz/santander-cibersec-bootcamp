"""Exemplo inseguro, exclusivo para estudo local.

Não execute este padrão em aplicações reais. A concatenação abaixo permite que a
entrada do usuário seja interpretada como parte do comando SQL.
"""

import sqlite3


def autenticar(conexao: sqlite3.Connection, usuario: str, senha: str) -> bool:
    """Demonstração intencional de um padrão vulnerável a SQL Injection."""
    consulta = (
        "SELECT id FROM usuarios WHERE usuario = '"
        + usuario
        + "' AND senha = '"
        + senha
        + "'"
    )
    return conexao.execute(consulta).fetchone() is not None
