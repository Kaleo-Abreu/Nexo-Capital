from flask import Flask
from controller import home

def rota_inicial(app: Flask) -> None:
     app.add_url_rule("/", endpoint="index",view_func=home.index, methods = ["GET"])

