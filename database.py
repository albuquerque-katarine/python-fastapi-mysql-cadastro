import mysql.connector
import os
from dotenv import load_dotenv

load_dotenv()


def conectar():
    return mysql.connector.connect(
        host=os.getenv("DB_HOST"),
        user=os.getenv("DB_USER"),
        password=os.getenv("DB_PASSWORD"),
        database=os.getenv("DB_NAME")
    )


def criar_banco():
    conexao = None
    cursor = None

    try:
        conexao = mysql.connector.connect(
            host=os.getenv("DB_HOST"),
            user=os.getenv("DB_USER"),
            password=os.getenv("DB_PASSWORD")
        )

        cursor = conexao.cursor()
        cursor.execute("CREATE DATABASE IF NOT EXISTS cadastro")

    finally:
        if cursor:
            cursor.close()
        if conexao:
            conexao.close()


def criar_tabela():
    conexao = conectar()
    cursor = conexao.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS pessoas (
            nome VARCHAR(100) NOT NULL,
            email VARCHAR(150) PRIMARY KEY
        )
    """)

    cursor.close()
    conexao.close()