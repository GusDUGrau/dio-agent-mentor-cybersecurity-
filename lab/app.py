"""Login de laboratorio, VULNERAVEL de proposito. Nao use em producao.

Os dados sao ficticios e o banco existe apenas em memoria.
"""
import sqlite3


def criar_banco():
    conn = sqlite3.connect(":memory:")
    conn.execute("CREATE TABLE usuarios (usuario TEXT PRIMARY KEY, senha TEXT)")
    conn.execute("INSERT INTO usuarios VALUES ('ana', 'senha-de-teste')")
    return conn


def login(conn, usuario, senha):
    consulta = (
        "SELECT usuario FROM usuarios "
        "WHERE usuario = '" + usuario + "' AND senha = '" + senha + "'"
    )
    return conn.execute(consulta).fetchone() is not None


if __name__ == "__main__":
    banco = criar_banco()
    if login(banco, input("Usuario: "), input("Senha: ")):
        print("Acesso liberado")
    else:
        print("Acesso negado")
