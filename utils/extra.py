import re
from datetime import date

def email_valido(email):
    return bool(re.match(r"^[\w.+-]+@[\w-]+\.[\w.-]+$", email))

def username_valido(username: str) -> bool:
    # Retorna False se estiver vazio ou contiver qualquer espaço (espaço comum, tab, enter)
    if not username or any(caractere.isspace() for caractere in username):
        return False
    return True

def codigo_valido(codigo):
    if not isinstance(codigo, str):
        return False

    return re.fullmatch(r"[A-Z]{4}\d{1,2}", codigo) is not None


def data_valida(data):
    if not isinstance(data, str):
        return False

    try:
        data_convertida = date.fromisoformat(data)
        return data_convertida <= date.today()
    except ValueError:
        return False