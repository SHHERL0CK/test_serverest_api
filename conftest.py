import time

import pytest
import requests
import random

# serverest.dev e compassuol.serverest.dev sao a mesma API; compassuol estava
# retornando 201 no cadastro sem persistir o usuario (falha no ambiente UOL).
BASE_URL = "https://serverest.dev"
REQUEST_TIMEOUT = 30


@pytest.fixture
def email_dinamico():
    return f"naruto{random.randint(1, 1000000)}@gmail.com"


@pytest.fixture
def admin_com_token(email_dinamico):
    """Cria usuario admin, faz login e retorna token. Limpa ao final."""
    payload = {
        "nome": "Admin Teste",
        "email": email_dinamico,
        "password": "senha123",
        "administrador": "true",
    }
    response = requests.post(
        f"{BASE_URL}/usuarios", json=payload, timeout=REQUEST_TIMEOUT
    )
    assert response.status_code == 201
    usuario_id = response.json()["_id"]

    token = None
    for _ in range(5):
        login = requests.post(
            f"{BASE_URL}/login",
            json={"email": email_dinamico, "password": "senha123"},
            timeout=REQUEST_TIMEOUT,
        )
        if login.status_code == 200:
            token = login.json()["authorization"]
            break
        time.sleep(1)

    assert token is not None, "Nao foi possivel obter token apos criar admin"

    yield {"email": email_dinamico, "password": "senha123", "token": token, "id": usuario_id}

    requests.delete(f"{BASE_URL}/usuarios/{usuario_id}", timeout=REQUEST_TIMEOUT)
