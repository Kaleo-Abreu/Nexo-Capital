from flask import flash, redirect, render_template, url_for, request, session
from models.investidor import Investidor
from werkzeug.security import check_password_hash

def cadastro():
    if request.method == "GET":
        return render_template("cadastro.html")
    elif request.method == "POST":
        data = {
            "username": request.form.get("username", ""),
            "email": request.form.get("email", ""),
            "senha": request.form.get("senha", ""),
        }
        novo_investidor = Investidor(data)
        if novo_investidor.validate():
            result = novo_investidor.save()
            if result:
                return redirect(url_for('index'))
            return render_template("cadastro.html", error="Erro ao salvar o investidor")
        else:
            return render_template("cadastro.html", errors=novo_investidor.erros)
    


def login():
    if request.method == "GET":
        return render_template("login.html")
    elif request.method == "POST":
        username = request.form.get('username')
        senha = request.form.get('senha')
        data = {
            'username': username,
            'senha': senha
        }
        investidor = Investidor(data)
        if investidor.investidor_existe_no_banco():
            if investidor.verificar_senha():
                session["username"] = username
                registro = investidor.pegar_id_por_username()
                session["investidor_id"] = registro["id"] if registro else None
                session["usuario"] = {"nome": username}
                return redirect(url_for("index_operacao"))
            else:
                return render_template("login.html", error=["Senha incorreta"])

        else:
            return render_template("login.html", error=["Investidor não existe"])    

        
def logout():
    session.pop('username', None)
    session.pop('investidor_id', None)
    session.pop('usuario', None)
    return redirect(url_for('index'))
