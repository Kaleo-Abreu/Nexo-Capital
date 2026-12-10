from flask import Flask, redirect, url_for, session
from controller.operacao_controller import (
    home,
    cadastro,
    listar_operacoes,
    detalhar_operacao,
    atualizar_operacao,
    excluir_operacao,
    pesquisar,
    resultado_pesquisa,
)

def registrar_rotas_operacoes(app: Flask) -> None:
    app.add_url_rule("/home_operacao", view_func=home, endpoint="index_operacao", methods=["GET"])
    app.add_url_rule("/operacoes/cadastrar", view_func=cadastro, endpoint="cadastro_operacao", methods=["GET", "POST"])
    app.add_url_rule("/operacoes", view_func=listar_operacoes, endpoint="listar_operacoes", methods=["GET"])
    app.add_url_rule("/operacoes/detalhes/<int:id_operacao>", view_func=detalhar_operacao, endpoint="detalhe_operacao", methods=["GET"])
    app.add_url_rule("/operacoes/editar/<int:id_operacao>", view_func=atualizar_operacao, endpoint="atualizar_operacao", methods=["GET", "POST"])
    app.add_url_rule("/operacoes/excluir/<int:id_operacao>", view_func=excluir_operacao, endpoint="excluir_operacao", methods=["POST"])
    app.add_url_rule("/operacoes/pesquisar", view_func=pesquisar, endpoint="pesquisar_operacoes", methods=["GET"])
    app.add_url_rule("/operacoes/resultado", view_func=resultado_pesquisa, endpoint="resultado_pesquisa", methods=["GET"])
