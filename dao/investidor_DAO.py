from database.sqlitedb import SQLiteDB
from werkzeug.security import check_password_hash

class InvestidorDAO:
    def __init__(self):
        self.db = SQLiteDB()

    def criar_usuario(self, data:dict):
        self.db.conectar()
        query = "INSERT INTO investidor (username, email, senha) VALUES (?, ?, ?)"
        username = data.get("username")
        email = data.get("email")
        senha = data.get("senha")
        params = (username, email, senha)
        result = self.db.executar(query, params)
        self.db.desconectar()
        return result


    def verificar_email(self, email):
        self.db.conectar()
        query = "SELECT 1 FROM investidor WHERE email = ? LIMIT 1"
        result = self.db.consultar(query, (email,))
        self.db.desconectar()
        return bool(result)

    def verificar_username(self, username):
        self.db.conectar()
        query = "SELECT 1 FROM investidor WHERE username = ? LIMIT 1"
        result = self.db.consultar(query, (username,))
        self.db.desconectar()
        return bool(result)

    def comparar_senha(self, username, senha):
        if not username or not senha:
            return False
        self.db.conectar()
        query = "SELECT senha FROM investidor WHERE username = ? LIMIT 1"
        result = self.db.consultar(query, (username,))
        self.db.desconectar()
        return bool(result) and check_password_hash(result[0]["senha"], senha)

    def buscar_username(self, username):
        self.db.conectar()
        query = "SELECT * FROM investidor WHERE username = ? LIMIT 1"
        result = self.db.consultar(query, (username,))
        self.db.desconectar()
        return result[0] if result else None

    def buscar_investidor_id(self, id):
        self.db.conectar()
        query = "SELECT * FROM investidor WHERE id = ? LIMIT 1"
        result = self.db.consultar(query, (id,))
        self.db.desconectar()
        return result[0] if result else None
    
