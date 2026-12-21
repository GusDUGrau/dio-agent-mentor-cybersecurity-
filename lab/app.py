"""Login de laboratorio corrigido (sem SQL Injection e sem senha em texto puro).

Os dados sao ficticios e o banco existe apenas em memoria.
"""
import getpass
import hashlib
import hmac
import secrets
import sqlite3


def gerar_hash_senha(senha: str, salt: bytes | None = None) -> tuple[str, str]:
    if salt is None:
        salt = secrets.token_bytes(16)
    hash_bytes = hashlib.scrypt(
        senha.encode("utf-8"),
        salt=salt,
        n=2**14,
        r=8,
        p=1,
    )
    return salt.hex(), hash_bytes.hex()


def verificar_senha(senha: str, salt_hex: str, hash_esperado_hex: str) -> bool:
    _, hash_calculado_hex = gerar_hash_senha(senha, bytes.fromhex(salt_hex))
    return hmac.compare_digest(hash_calculado_hex, hash_esperado_hex)


def criar_banco():
    conn = sqlite3.connect(":memory:")
    conn.execute(
        "CREATE TABLE usuarios ("
        "usuario TEXT PRIMARY KEY, "
        "salt TEXT NOT NULL, "
        "senha_hash TEXT NOT NULL)"
    )
    salt, senha_hash = gerar_hash_senha("senha-de-teste")
    conn.execute(
        "INSERT INTO usuarios (usuario, salt, senha_hash) VALUES (?, ?, ?)",
        ("ana", salt, senha_hash),
    )
    return conn


def login(conn, usuario: str, senha: str) -> bool:
    if not usuario or not senha:
        return False

    linha = conn.execute(
        "SELECT salt, senha_hash FROM usuarios WHERE usuario = ?",
        (usuario,),
    ).fetchone()

    if linha is None:
        return False

    salt_hex, senha_hash_hex = linha
    return verificar_senha(senha, salt_hex, senha_hash_hex)


if __name__ == "__main__":
    banco = criar_banco()
    if login(banco, input("Usuario: "), getpass.getpass("Senha: ")):
        print("Acesso liberado")
    else:
        print("Acesso negado")
