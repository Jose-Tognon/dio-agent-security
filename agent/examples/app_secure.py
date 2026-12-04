import hashlib
import hmac
import secrets
import sqlite3


_SCRYPT_N = 2**14
_SCRYPT_R = 8
_SCRYPT_P = 1
_HASH_SIZE = 32


def _derivar_hash_senha(senha: str, salt: bytes) -> bytes:
    return hashlib.scrypt(
        senha.encode("utf-8"),
        salt=salt,
        n=_SCRYPT_N,
        r=_SCRYPT_R,
        p=_SCRYPT_P,
        dklen=_HASH_SIZE,
    )


def _criar_hash_senha(senha: str) -> tuple[bytes, bytes]:
    salt = secrets.token_bytes(16)
    return salt, _derivar_hash_senha(senha, salt)


def criar_banco():
    conexao = sqlite3.connect(":memory:")
    cursor = conexao.cursor()
    cursor.execute("""
        CREATE TABLE usuarios (
            id INTEGER PRIMARY KEY,
            usuario TEXT NOT NULL UNIQUE,
            senha_salt BLOB NOT NULL,
            senha_hash BLOB NOT NULL
        )
    """)
    salt, senha_hash = _criar_hash_senha("senha123")
    cursor.execute(
        "INSERT INTO usuarios (usuario, senha_salt, senha_hash) VALUES (?, ?, ?)",
        ("aluno", salt, senha_hash),
    )
    conexao.commit()
    return conexao


def login(conexao, usuario: str, senha: str):
    cursor = conexao.cursor()
    cursor.execute(
        "SELECT id, usuario, senha_salt, senha_hash FROM usuarios WHERE usuario = ?",
        (usuario,),
    )
    resultado = cursor.fetchone()
    if resultado is None:
        return None

    salt, senha_hash_salva = resultado[2], resultado[3]
    senha_hash_informada = _derivar_hash_senha(senha, salt)
    if not hmac.compare_digest(senha_hash_informada, senha_hash_salva):
        return None

    return resultado[0], resultado[1]


def main():
    conexao = criar_banco()
    print("=== Login didático corrigido (SQLite em memória) ===")
    usuario = input("Usuário: ")
    senha = input("Senha: ")
    resultado = login(conexao, usuario, senha)
    if resultado:
        print(f"Login aceito para: {resultado[1]}")
    else:
        print("Credenciais inválidas.")
    conexao.close()


if __name__ == "__main__":
    main()

