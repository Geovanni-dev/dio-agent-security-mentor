"""
Laboratório de SQL Injection para o desafio "Especializando o DIO Agent".

Mini-app Flask com uma tela de login. A versão original concatenava a
entrada do usuário direto na query SQL (vulnerável de propósito, ver
histórico/README); esta versão já usa consulta parametrizada.
Uso: somente neste laboratório local, nunca em produção.
"""

import sqlite3

from flask import Flask, request

app = Flask(__name__)
DB_PATH = "lab/users.db"


def get_connection():
    return sqlite3.connect(DB_PATH)


def init_db():
    conn = get_connection()
    conn.execute(
        "CREATE TABLE IF NOT EXISTS users (id INTEGER PRIMARY KEY, "
        "username TEXT, password TEXT)"
    )
    conn.execute("DELETE FROM users")
    conn.execute(
        "INSERT INTO users (username, password) VALUES ('admin', 'troque-123')"
    )
    conn.execute(
        "INSERT INTO users (username, password) VALUES ('estudante', 'dio2026')"
    )
    conn.commit()
    conn.close()


@app.route("/login", methods=["POST"])
def login():
    username = request.form.get("username", "")
    password = request.form.get("password", "")

    # CORRIGIDO: consulta parametrizada. username/password viajam como dados
    # para o driver do banco, nunca como parte do texto do comando SQL, então
    # não há como "fechar" aspas e injetar lógica SQL por essa entrada.
    query = "SELECT id, username FROM users WHERE username = ? AND password = ?"

    conn = get_connection()
    cursor = conn.execute(query, (username, password))
    row = cursor.fetchone()
    conn.close()

    if row:
        return {"status": "ok", "user_id": row[0], "username": row[1]}
    return {"status": "erro", "mensagem": "usuário ou senha inválidos"}, 401


if __name__ == "__main__":
    init_db()
    app.run(debug=True, port=5000)
