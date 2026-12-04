import sqlite3

def criar_banco():
    conexao = sqlite3.connect(":memory:")
    cursor = conexao.cursor()
    cursor.execute("""
        CREATE TABLE usuarios (
            id INTEGER PRIMARY KEY,
            usuario TEXT NOT NULL,
            senha TEXT NOT NULL
        )
    """)
    cursor.execute(
        "INSERT INTO usuarios (usuario, senha) VALUES (?, ?)",
        ("aluno", "senha123")
    )
    conexao.commit()
    return conexao

def login(conexao, usuario, senha):
    # CORREÇÃO: os valores são enviados separadamente do comando SQL.
    consulta = (
        "SELECT id, usuario FROM usuarios "
        "WHERE usuario = ? AND senha = ?"
    )
    cursor = conexao.cursor()
    cursor.execute(consulta, (usuario, senha))
    return cursor.fetchone()

def main():
    conexao = criar_banco()
    print("=== Login didático seguro (SQLite em memória) ===")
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