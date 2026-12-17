"""
app_seguro.py  --  versao CORRIGIDA do login.

A diferenca esta em uma linha: a consulta agora e PARAMETRIZADA.
Os dados digitados vao separados do comando SQL (placeholders "?"),
entao nao ha como a entrada virar codigo. SQL Injection mitigado.

Observacao de defesa em profundidade: em um sistema real, a senha
nunca deveria ser guardada em texto puro. O certo e guardar um HASH
(ex.: bcrypt/argon2) e comparar o hash. Aqui foi mantido simples so
para focar na correcao do SQL Injection.

Como rodar:
    python3 app_seguro.py
"""
import sqlite3


def criar_banco():
    con = sqlite3.connect(":memory:")
    cur = con.cursor()
    cur.execute("CREATE TABLE usuarios (id INTEGER, usuario TEXT, senha TEXT)")
    cur.execute("INSERT INTO usuarios VALUES (1, 'rafael', 'senha_secreta')")
    con.commit()
    return con


def login(con, usuario, senha):
    cur = con.cursor()
    # >>> CORRECAO <<<
    # Consulta parametrizada: "?" sao espacos reservados para DADOS.
    # A biblioteca trata a entrada como valor, nunca como comando SQL.
    query = "SELECT * FROM usuarios WHERE usuario = ? AND senha = ?"
    cur.execute(query, (usuario, senha))
    return cur.fetchone()


if __name__ == "__main__":
    con = criar_banco()
    usuario = input("Usuario: ")
    senha = input("Senha: ")
    if login(con, usuario, senha):
        print("Login AUTORIZADO.")
    else:
        print("Login negado.")
