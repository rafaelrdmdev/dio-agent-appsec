"""
app_vulneravel.py  --  LABORATORIO (codigo PROPOSITALMENTE vulneravel)

Um login simples que monta a consulta SQL CONCATENANDO o que a pessoa digitou.
Esse e o erro classico que abre a porta para SQL Injection.

Serve para o DIO Agent (especializado em AppSec) analisar a falha.
NAO use este padrao em producao. A correcao esta em app_seguro.py.

Como rodar (ambiente de laboratorio, na sua maquina):
    python3 app_vulneravel.py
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
    # >>> PONTO VULNERAVEL <<<
    # A entrada do usuario e colada direto na query. Se alguem digitar
    # caracteres de SQL, eles viram COMANDO, nao dado. Isso e SQL Injection.
    query = (
        "SELECT * FROM usuarios "
        f"WHERE usuario = '{usuario}' AND senha = '{senha}'"
    )
    print("[SQL executado]:", query)
    cur.execute(query)
    return cur.fetchone()


if __name__ == "__main__":
    con = criar_banco()
    usuario = input("Usuario: ")
    senha = input("Senha: ")
    if login(con, usuario, senha):
        print("Login AUTORIZADO.")
    else:
        print("Login negado.")
