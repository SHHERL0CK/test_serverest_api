import requests

from conftest import BASE_URL


# LOGIN COM CREDENCIAIS CORRETAS
def test_login_credenciais_corretas(admin_com_token):
    response = requests.post(
        f"{BASE_URL}/login",
        json={"email": admin_com_token["email"], "password": admin_com_token["password"]},
    )
    body = response.json()

    assert response.status_code == 200
    assert body["message"] == "Login realizado com sucesso"
    assert "authorization" in body
    assert body["authorization"].startswith("Bearer ")


# LOGIN COM SENHA ERRADA
def test_login_senha_errada(admin_com_token):
    response = requests.post(
        f"{BASE_URL}/login",
        json={"email": admin_com_token["email"], "password": "senha_errada"},
    )
    body = response.json()

    assert response.status_code == 401
    assert body["message"] == "Email e/ou senha inválidos"


# LOGIN COM EMAIL INEXISTENTE
def test_login_email_inexistente():
    response = requests.post(
        f"{BASE_URL}/login",
        json={"email": "naoexiste@gmail.com", "password": "fazol"},
    )
    body = response.json()

    assert response.status_code == 401
    assert body["message"] == "Email e/ou senha inválidos"


# LOGIN COM CAMPOS VAZIOS
def test_login_campos_vazios():
    response = requests.post(f"{BASE_URL}/login", json={})
    body = response.json()

    assert response.status_code == 400
    assert "email" in body
    assert "password" in body
