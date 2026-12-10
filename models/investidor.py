from utils.extra import email_valido, username_valido
from werkzeug.security import generate_password_hash, check_password_hash

class Investidor:
    def __init__(self, data: dict):
        self.data = data
        self.erros = []

    def validate(self):
        self.erros = []

        username = (self.data.get("username") or "").strip()
        email = (self.data.get("email") or "").strip()
        self.data["username"] = username
        self.data["email"] = email
        senha = self.data.get("senha") or ""

        if not username:
            self.erros.append("O username é obrigatório.")
        elif not username_valido(username):
            self.erros.append("Digite o username sem espaços.")
        elif len(username) < 3 or len(username) > 30:
            self.erros.append("O username deve ter entre 3 e 30 caracteres.")
        else:
            from dao.investidor_DAO import InvestidorDAO
            investidor_dao = InvestidorDAO()
            if investidor_dao.verificar_username(username):
                self.erros.append("Esse username já existe")

        if not senha:
            self.erros.append("A senha é obrigatória.")
        elif len(senha) < 8 or len(senha) > 300:
            self.erros.append("A senha deve ter no mínimo 8 caracteres.")

        if not email:
            self.erros.append("O email é obrigatório.")
        elif not email_valido(email):
            self.erros.append("Formato de email inválido.")
        else:
            from dao.investidor_DAO import InvestidorDAO
            investidor_dao = InvestidorDAO()
            if investidor_dao.verificar_email(email):
                self.erros.append("Esse email já existe.")

        return len(self.erros) == 0

    def save(self):
        from dao.investidor_DAO import InvestidorDAO
        investidor_dao = InvestidorDAO()
        dados = self.data.copy()
        dados['senha'] = generate_password_hash(dados['senha'])
        result = investidor_dao.criar_usuario(dados)
        return result        

    def investidor_existe_no_banco(self):
        from dao.investidor_DAO import InvestidorDAO
        investidor_dao = InvestidorDAO()
        username = self.data.get("username")
        return investidor_dao.buscar_username(username)

    def verificar_senha(self):
        from dao.investidor_DAO import InvestidorDAO
        investidor_dao = InvestidorDAO()
        username = self.data.get("username")
        senha = self.data.get("senha")
        return investidor_dao.comparar_senha(username, senha)

    def pegar_id_por_username(self):
        from dao.investidor_DAO import InvestidorDAO
        investidor_dao = InvestidorDAO()
        username = self.data.get("username")
        return investidor_dao.buscar_username(username)
