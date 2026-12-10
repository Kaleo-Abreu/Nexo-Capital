import os

from dotenv import load_dotenv
from flask import Flask

from database.sqlitedb import SQLiteDB
from routes.home import rota_inicial
from routes.login_router import registrar_rotas_login
from routes.operacao_router import registrar_rotas_operacoes

load_dotenv()

app = Flask(__name__)
app.secret_key = os.getenv("SECRET_KEY", "nexo-capital-dev-key-altere-em-producao")

db = SQLiteDB()
db.conectar()
db.executar_script_sql(SQLiteDB.SCHEMA_FILE)

rota_inicial(app)
registrar_rotas_login(app)
registrar_rotas_operacoes(app)


if __name__ == "__main__":
    debug = os.getenv("FLASK_DEBUG", "False").lower() in ("1", "true", "yes", "sim")
    app.run(debug=debug)
