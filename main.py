from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, EmailStr
from mysql.connector import Error
from database import conectar, criar_banco, criar_tabela

app = FastAPI()

criar_banco()
criar_tabela()


class Pessoa(BaseModel):
    nome: str
    email: EmailStr


@app.get("/")
def inicio():
    return {"mensagem": "API Funcionando!"}


@app.post("/pessoas")
def cadastrar(pessoa: Pessoa):
    conexao = None
    cursor = None

    try:
        conexao = conectar()
        cursor = conexao.cursor()

        sql = "INSERT INTO pessoas (nome, email) VALUES (%s, %s)"

        cursor.execute(sql, (pessoa.nome, pessoa.email))
        conexao.commit()

        return {"mensagem": "Cadastro realizado com sucesso!"}

    except Error as erro:
        if conexao:
            conexao.rollback()

        raise HTTPException(status_code=500, detail=str(erro))

    finally:
        if cursor:
            cursor.close()
        if conexao:
            conexao.close()


@app.get("/pessoas")
def listar():
    conexao = None
    cursor = None

    try:
        conexao = conectar()
        cursor = conexao.cursor(dictionary=True)

        sql = "SELECT nome, email FROM pessoas ORDER BY nome DESC"

        cursor.execute(sql)
        pessoas = cursor.fetchall()

        return pessoas

    except Error as erro:
        raise HTTPException(status_code=500, detail=str(erro))

    finally:
        if cursor:
            cursor.close()
        if conexao:
            conexao.close()

@app.get("/pessoas/{email}")
def listar_por_email(email):
    conexao = None
    cursor = None

    try:
        conexao = conectar()
        cursor = conexao.cursor(dictionary=True)

        sql = "SELECT nome, email FROM pessoas WHERE email = %s"

        cursor.execute(sql, (email,))
        pessoas = cursor.fetchall()

        return pessoas

    except Error as erro:
        raise HTTPException(status_code=500, detail=str(erro))

    finally:
        if cursor:
            cursor.close()
        if conexao:
            conexao.close()

@app.put("/pessoas/{email}")
def editar(pessoa: Pessoa, email):
    conexao = None
    cursor = None
    try:
        conexao = conectar()
        cursor = conexao.cursor()
        sql = "UPDATE pessoas SET nome = %s, email = %s WHERE email = %s"
        cursor.execute(sql, (pessoa.nome, pessoa.email, email))
        conexao.commit()

        return {"mensagem": "Edição realizado com sucesso!"}

    except Error as erro:
        raise HTTPException(status_code=500, detail=erro)

    finally:
        if cursor:
            cursor.close()
        if conexao:
            conexao.close()

@app.delete("/pessoas/{email}")
def remover(email):
    conexao = None
    cursor = None
    try:
        conexao = conectar()
        cursor = conexao.cursor()
        sql="DELETE FROM pessoas WHERE email = %s"
        cursor.execute(sql, (email,))
        conexao.commit()

        return {"mensagem":"Exclusão realizada com sucesso!"}

    except Error as erro:
        raise HTTPException(status_code=500,detail=erro)

    finally:
        if cursor:
           cursor.close()
        if conexao:
           conexao.close()

