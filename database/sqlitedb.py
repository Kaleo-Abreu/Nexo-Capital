import sqlite3
from pathlib import Path


class SQLiteDB:
    PROJECT_ROOT = Path(__file__).resolve().parent.parent
    DB_FILE = PROJECT_ROOT / "forum.db"
    SCHEMA_FILE = Path(__file__).resolve().parent / "scripts" / "criar_tabela.sql"

    def __init__(self):
        self.db_name = self.DB_FILE
        self.conn = None
        self.cursor = None

    def conectar(self):
        """Abre a conexao com o banco de dados."""
        try:
            self.conn = sqlite3.connect(self.db_name)
            self.conn.row_factory = sqlite3.Row
            self.cursor = self.conn.cursor()
            self.cursor.execute("PRAGMA foreign_keys = ON")
        except sqlite3.Error as error:
            print(f"Erro ao conectar: {error}")
            self.conn = None
            self.cursor = None

    def desconectar(self):
        """Fecha a conexao com o banco de dados."""
        if self.conn:
            self.conn.close()
            self.conn = None
            self.cursor = None

    def executar(self, query, params=()):
        """Executa comandos INSERT, UPDATE, DELETE com commit."""
        try:
            self.cursor.execute(query, params)
            self.conn.commit()
            return self.cursor.rowcount
        except sqlite3.Error as error:
            if self.conn:
                self.conn.rollback()
            print(f"Erro ao executar: {error}")
            return 0

    def consultar(self, query, params=()):
        """Executa consultas SELECT e retorna os resultados."""
        try:
            self.cursor.execute(query, params)
            return self.cursor.fetchall()
        except sqlite3.Error as error:
            print(f"Erro ao consultar: {error}")
            return None

    def executar_script_sql(self, sql_file):
        """Executa um arquivo SQL em um banco de dados SQLite."""
        with open(sql_file, "r", encoding="utf-8") as arquivo:
            script_sql = arquivo.read()
        try:
            self.cursor.executescript(script_sql)
            self.conn.commit()
            print("Script executado com sucesso!")
        except sqlite3.Error as error:
            if self.conn:
                self.conn.rollback()
            print(f"Erro ao executar o script: {error}")
