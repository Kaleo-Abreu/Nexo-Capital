from database.sqlitedb import SQLiteDB

class OperacaoDAO:
    def __init__(self):
        self.db = SQLiteDB()

    def operacao_nova(self, dados:dict):
        self.db.conectar()
        query = "INSERT INTO operacao (investidor_id, data, ativo, quantidade, valor_unitario, tipo_operacao, valor_bruto, taxas, valor_liquido) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)"
        investidor_id = dados.get("investidor_id")
        data = dados.get("data")
        ativo = dados.get("ativo")
        quantidade = dados.get("quantidade")
        valor_unitario = dados.get("valor_unitario")
        tipo_operacao = dados.get("tipo_operacao")
        valor_bruto = dados.get("valor_bruto")
        taxas = dados.get("taxas")
        valor_liquido = dados.get("valor_liquido")
        params = (investidor_id, data, ativo, quantidade, valor_unitario, tipo_operacao, valor_bruto, taxas, valor_liquido)
        result = self.db.executar(query, params)
        self.db.desconectar()
        return result

    def listar(self, investidor_id):
        self.db.conectar()
        query = "SELECT * FROM operacao WHERE investidor_id = ? ORDER BY data DESC"
        result = self.db.consultar(query, (investidor_id,))
        self.db.desconectar()
        return result or []

    def pegar_postagem_por_id(self, id_operacao:int, investidor_id: int):
        self.db.conectar()
        query = "SELECT * FROM operacao WHERE id = ? AND investidor_id = ?"
        result = self.db.consultar(query, (id_operacao, investidor_id))
        self.db.desconectar()
        return result[0] if result else None

    def atualizar_dados(self, id_operacao:int, dados:dict, investidor_id: int):
        self.db.conectar()
        query = "UPDATE operacao SET data = ?, ativo = ?, quantidade = ?, valor_unitario = ?, tipo_operacao = ?, valor_bruto = ?, taxas = ?, valor_liquido = ? WHERE id = ? AND investidor_id = ?"
        params = (
            dados.get("data"),
            dados.get("ativo"),
            dados.get("quantidade"),
            dados.get("valor_unitario"),
            dados.get("tipo_operacao"),
            dados.get("valor_bruto"),
            dados.get("taxas"),
            dados.get("valor_liquido"),
            id_operacao,
            investidor_id
            )
        result = self.db.executar(query, params)
        self.db.desconectar()
        return result

    def excluir_operacao(self, id_opercao, investidor_id):
        self.db.conectar()
        query = "DELETE FROM operacao WHERE id = ? AND investidor_id = ?"
        params = (id_opercao, investidor_id)
        result = self.db.executar(query, params)
        self.db.desconectar()
        return result

    def pesquisar(self, investidor_id, tipo, id_operacao=None, ativo=None, data_inicio=None, data_fim=None):
        self.db.conectar()

        if tipo == "id":
            query = "SELECT * FROM operacao WHERE id = ? AND investidor_id = ?"
            params = (id_operacao, investidor_id)
        elif tipo == "ativo":
            query = "SELECT * FROM operacao WHERE UPPER(ativo) = UPPER(?) AND investidor_id = ? ORDER BY data DESC, id DESC"
            params = (ativo, investidor_id)
        else:
            query = "SELECT * FROM operacao WHERE data BETWEEN ? AND ? AND investidor_id = ? ORDER BY data DESC, id DESC"
            params = (data_inicio, data_fim, investidor_id)

        result = self.db.consultar(query, params)
        self.db.desconectar()
        return result or []