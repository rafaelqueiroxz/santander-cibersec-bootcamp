"""Login de demonstração com consulta SQL parametrizada.

Projeto educacional local. Em produção, senhas devem ser armazenadas com hash
adaptativo e salt; este exemplo mantém texto simples apenas para evidenciar a
diferença entre concatenação e parâmetros SQL.
"""

import sqlite3
import sys


def criar_banco() -> sqlite3.Connection:
    conexao = sqlite3.connect(":memory:")
    conexao.execute(
        "CREATE TABLE usuarios (id INTEGER PRIMARY KEY, usuario TEXT UNIQUE, senha TEXT)"
    )
    conexao.execute(
        "INSERT INTO usuarios (usuario, senha) VALUES (?, ?)",
        ("ana", "senha-segura"),
    )
    conexao.commit()
    return conexao


def autenticar(conexao: sqlite3.Connection, usuario: str, senha: str) -> bool:
    """Autentica sem permitir que a entrada altere a estrutura da consulta."""
    consulta = "SELECT id FROM usuarios WHERE usuario = ? AND senha = ?"
    return conexao.execute(consulta, (usuario, senha)).fetchone() is not None


def main() -> int:
    if len(sys.argv) != 3:
        print("Uso: python app.py <usuario> <senha>")
        return 2

    with criar_banco() as conexao:
        autenticado = autenticar(conexao, sys.argv[1], sys.argv[2])

    print("Login autorizado." if autenticado else "Credenciais inválidas.")
    return 0 if autenticado else 1


if __name__ == "__main__":
    raise SystemExit(main())
