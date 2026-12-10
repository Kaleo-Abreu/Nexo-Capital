from datetime import date

from flask import flash, redirect, render_template, url_for, request, session
from models.operacao import Operacao
from utils.extra import codigo_valido

def home():
    investidor_id = session.get("investidor_id")
    if not investidor_id:
        return redirect(url_for("login"))

    operacao = Operacao({"investidor_id": investidor_id})
    operacoes = operacao.exibir_operacoes()
    return render_template("operacoes/index.html", operacoes=operacoes)

def cadastro():
    if session.get("investidor_id"):
        if request.method == "GET":
            return render_template("operacoes/cadastro.html")
        elif request.method == "POST":
            data = request.form.get("data")
            ativo = request.form.get("ativo")
            quantidade = request.form.get("quantidade")
            valor_unitario = request.form.get("valor_unitario")
            tipo_operacao = request.form.get("tipo_operacao")
            valor_bruto = request.form.get("valor_bruto")
            taxas = request.form.get("taxas")
            valor_liquido = request.form.get("valor_liquido")
            
            dados = {
                "data": data,
                "ativo": ativo,
                "quantidade": quantidade,
                "valor_unitario": valor_unitario,
                "tipo_operacao": tipo_operacao,
                "valor_bruto": valor_bruto,
                "taxas": taxas,
                "valor_liquido": valor_liquido
            }
            
            operacao = Operacao(dados)
            if operacao.validate():
                result = operacao.criar_operacao(session["investidor_id"])
                if result:
                    return render_template("operacoes/salvar.html")
                return render_template("operacoes/salvar.html", erros="Erro ao salvar uma operacao")
            else:
                return render_template("operacoes/salvar.html", erros=operacao.errors)
    return redirect(url_for("login"))

def listar_operacoes():
    if not session.get("investidor_id"):
        return redirect(url_for("login"))

    operacao = Operacao({"investidor_id": session["investidor_id"]})
    operacoes = operacao.exibir_operacoes()
    return render_template("operacoes/operacoes.html", operacoes=operacoes)

def detalhar_operacao(id_operacao):
    investidor_id = session.get("investidor_id")
    if not investidor_id:
        return redirect(url_for("login"))

    operacao = Operacao({"investidor_id": investidor_id})
    detalhe = operacao.exibir_detalhe(id_operacao)

    if detalhe:
        return render_template("operacoes/detalhes.html", operacao=detalhe)

    return redirect(url_for("listar_operacoes"))


def atualizar_operacao(id_operacao):
    investidor_id = session.get("investidor_id")
    if not investidor_id:
        return redirect(url_for("login"))

    operacao = Operacao({"investidor_id": investidor_id})

    if request.method == "GET":
        detalhe = operacao.exibir_detalhe(id_operacao)
        if not detalhe:
            return redirect(url_for("listar_operacoes"))
        return render_template("operacoes/editar.html", operacao=detalhe)

    dados = {
        "data": request.form.get("data"),
        "ativo": request.form.get("ativo"),
        "quantidade": request.form.get("quantidade"),
        "valor_unitario": request.form.get("valor_unitario"),
        "tipo_operacao": request.form.get("tipo_operacao")
    }

    result = operacao.atualizar_operacao(id_operacao, dados)
    if result:
        return redirect(url_for("detalhe_operacao", id_operacao=id_operacao))

    detalhe = operacao.exibir_detalhe(id_operacao)
    return render_template("operacoes/editar.html",operacao=detalhe,dados=dados,erros=operacao.errors or ["Falha ao atualizar a operacao."])

def excluir_operacao(id_operacao):
    investidor_id = session.get("investidor_id")
    if not investidor_id:
        return redirect(url_for("login"))

    operacao = Operacao({"investidor_id": investidor_id})
    excluir = operacao.excluir_operacao(id_operacao)
    if not excluir:
        flash("Nao foi possivel excluir a operacao.", "erro")
        return redirect(url_for("listar_operacoes"))

    flash("Operacao excluida com sucesso.", "sucesso")
    return redirect(url_for("listar_operacoes"))


def pesquisar():
    if not session.get("investidor_id"):
        return redirect(url_for("login"))

    return render_template("operacoes/pesquisar.html")


def resultado_pesquisa():
    investidor_id = session.get("investidor_id")
    if not investidor_id:
        return redirect(url_for("login"))

    tipo = request.args.get("tipo_pesquisa")
    if not tipo:
        return render_template("operacoes/resultado.html", resultado=[], filtros={})

    id_operacao = request.args.get("id_operacao", "").strip()
    ativo = request.args.get("ativo", "").strip().upper()
    data_inicio = request.args.get("data_inicio", "").strip()
    data_fim = request.args.get("data_fim", "").strip()

    filtros = {
        "tipo_pesquisa": tipo,
        "id_operacao": id_operacao,
        "ativo": ativo,
        "data_inicio": data_inicio,
        "data_fim": data_fim,
    }

    erros = []

    if tipo == "id":
        if not id_operacao.isdigit() or int(id_operacao) <= 0:
            erros.append("Informe um ID válido.")
    elif tipo == "ativo":
        if not codigo_valido(ativo):
            erros.append("Informe um código de ativo válido, como PETR4.")
    elif tipo == "periodo":
        if not data_inicio or not data_fim:
            erros.append("Informe a data inicial e a data final.")
        else:
            try:
                inicio = date.fromisoformat(data_inicio)
                fim = date.fromisoformat(data_fim)

                if inicio > fim:
                    erros.append("A data inicial não pode ser posterior à data final.")
            except ValueError:
                erros.append("Informe datas válidas.")
    else:
        erros.append("Selecione um tipo de pesquisa.")

    if erros:
        return render_template("operacoes/pesquisar.html", filtros=filtros, erros=erros)

    operacao = Operacao({"investidor_id": investidor_id})
    resultados = operacao.pesquisar(
        tipo,
        id_operacao=int(id_operacao) if tipo == "id" else None,
        ativo=ativo if tipo == "ativo" else None,
        data_inicio=data_inicio if tipo == "periodo" else None,
        data_fim=data_fim if tipo == "periodo" else None,
    )

    return render_template("operacoes/resultado.html", resultado=resultados, filtros=filtros)
