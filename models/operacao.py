from utils.extra import codigo_valido, data_valida

class Operacao:
    TIPOS_OPERACAO = {
        1: "Compra",
        2: "Venda"
    }

    def __init__(self, data: dict):
        self.data = data
        self.errors = []

    def validate(self, id_ignorar=None):
        self.errors = []

        data = self.data.get("data")
        ativo = self.data.get("ativo") or self.data.get("codigo")

        quantidade = self.data.get("quantidade")
        valor_unitario = str(self.data.get("valor_unitario", "")).replace(",", ".")
        tipo_operacao = self.data.get("tipo_operacao")

        if not data_valida(data):
            self.errors.append("Informe uma data válida.")

        if not codigo_valido(ativo):
            self.errors.append("O ativo deve ter quatro letras maiÃºsculas seguidas de um ou dois nÃºmeros.")

        if str(quantidade).isdigit() and int(quantidade) > 0:
            quantidade = int(quantidade)
        else:
            quantidade = 0
            self.errors.append("A quantidade deve ser um inteiro positivo.")

        if valor_unitario.replace(".", "", 1).isdigit() and float(valor_unitario) > 0:
            valor_unitario = float(valor_unitario)

            if round(valor_unitario, 2) != valor_unitario:
                self.errors.append("O valor unitário deve ter no máximo duas casas decimais.")
        else:
            valor_unitario = 0
            self.errors.append("O valor unitário deve ser um número positivo.")

        tipo_operacao = str(tipo_operacao).strip()
        if tipo_operacao.isdigit():
            tipo_operacao = int(tipo_operacao)
        else:
            tipo_operacao = 0

        if tipo_operacao not in self.TIPOS_OPERACAO:
            self.errors.append("Selecione compra ou venda.")

        if self.errors:
            return False

        valor_bruto = round(quantidade * valor_unitario, 2)
        taxas = round(valor_bruto * 0.0003, 2)

        if tipo_operacao == 1:
            valor_liquido = round(valor_bruto + taxas, 2)
        else:
            valor_liquido = round(valor_bruto - taxas, 2)
        tipo_texto = self.TIPOS_OPERACAO[tipo_operacao].lower()

        self.data.update({
            "data": data,
            "ativo": ativo,
            "quantidade": quantidade,
            "valor_unitario": valor_unitario,
            "tipo_operacao": tipo_texto,
            "valor_bruto": valor_bruto,
            "taxas": taxas,
            "valor_liquido": valor_liquido
        })


        return len(self.errors) == 0

    
    def criar_operacao(self, investidor_id):
        from dao.operacao_DAO import OperacaoDAO
        operacao_dao = OperacaoDAO()
        dados = self.data.copy()
        dados["investidor_id"] = investidor_id
        result = operacao_dao.operacao_nova(dados)
        return result

    def exibir_operacoes(self):
        from dao.operacao_DAO import OperacaoDAO
        operacao_dao = OperacaoDAO()
        investidor_id = self.data.get("investidor_id")
        return operacao_dao.listar(investidor_id)

    def exibir_detalhe(self, id_operacao:int):
        from dao.operacao_DAO import OperacaoDAO
        operacao_dao = OperacaoDAO()
        investidor_id = self.data.get("investidor_id")
        return operacao_dao.pegar_postagem_por_id(id_operacao, investidor_id)

    def atualizar_operacao(self, id_operacao:int, dados:dict):
        self.data.update(dados)

        if not self.validate():
            return False

        from dao.operacao_DAO import OperacaoDAO
        operacao_dao = OperacaoDAO()
        investidor_id = self.data.get("investidor_id")
        return operacao_dao.atualizar_dados(id_operacao, self.data, investidor_id)

    def excluir_operacao(self, id_operacao:int):
        from dao.operacao_DAO import OperacaoDAO
        operacao_dao = OperacaoDAO()
        investidor_id = self.data.get("investidor_id")
        return operacao_dao.excluir_operacao(id_operacao, investidor_id)

    def pesquisar(self, tipo, id_operacao=None, ativo=None, data_inicio=None, data_fim=None):
        from dao.operacao_DAO import OperacaoDAO
        operacao_dao = OperacaoDAO()
        investidor_id = self.data.get("investidor_id")
        return operacao_dao.pesquisar(investidor_id, tipo, id_operacao, ativo, data_inicio, data_fim)