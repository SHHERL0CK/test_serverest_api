import requests

from conftest import BASE_URL


# LISTAR TODOS OS USUARIOS
def test_listar_todos_usuarios():
    response = requests.get(f"{BASE_URL}/usuarios")
    body = response.json()

    assert response.status_code == 200
    assert "quantidade" in body
    assert "usuarios" in body
    assert isinstance(body["usuarios"], list)


# CRIAR USUARIO VALIDO
def test_cadastrar_usuario_valido(email_dinamico):
    payload = {
        "nome": "renam do sul",
        "email": email_dinamico,
        "password": "fazol",
        "administrador": "true",
    }
    response = requests.post(f"{BASE_URL}/usuarios", json=payload)
    body = response.json()

    assert response.status_code == 201
    assert body["message"] == "Cadastro realizado com sucesso"
    assert "_id" in body

    requests.delete(f"{BASE_URL}/usuarios/{body['_id']}")


# VERIFICAR EMAIL DUPLICADO
def test_cadastrar_email_duplicado(email_dinamico):
    payload = {
        "nome": "renam do sul",
        "email": email_dinamico,
        "password": "fazol",
        "administrador": "true",
    }

    response1 = requests.post(f"{BASE_URL}/usuarios", json=payload)
    assert response1.status_code == 201
    usuario_id = response1.json()["_id"]

    response2 = requests.post(f"{BASE_URL}/usuarios", json=payload)
    assert response2.status_code == 400
    assert response2.json()["message"] == "Este email já está sendo usado"

    requests.delete(f"{BASE_URL}/usuarios/{usuario_id}")


# CADASTRAR COM CAMPOS FALTANDO
def test_cadastrar_campos_faltando():
    response = requests.post(f"{BASE_URL}/usuarios", json={"nome": "sem campos"})
    body = response.json()

    assert response.status_code == 400
    assert "email" in body
    assert "password" in body
    assert "administrador" in body


# BUSCAR USUARIO POR ID
def test_buscar_usuario_por_id(email_dinamico):
    payload = {
        "nome": "Usuario Busca",
        "email": email_dinamico,
        "password": "fazol",
        "administrador": "false",
    }
    criado = requests.post(f"{BASE_URL}/usuarios", json=payload)
    usuario_id = criado.json()["_id"]

    response = requests.get(f"{BASE_URL}/usuarios/{usuario_id}")
    body = response.json()

    assert response.status_code == 200
    assert body["_id"] == usuario_id
    assert body["email"] == email_dinamico

    requests.delete(f"{BASE_URL}/usuarios/{usuario_id}")


# VERIFICAR NOME DO USUARIO
def test_verificar_nome_do_usuario(email_dinamico):
    nome_esperado = "renam do sul"
    payload = {
        "nome": nome_esperado,
        "email": email_dinamico,
        "password": "fazol",
        "administrador": "false",
    }
    criado = requests.post(f"{BASE_URL}/usuarios", json=payload)
    usuario_id = criado.json()["_id"]

    response = requests.get(f"{BASE_URL}/usuarios/{usuario_id}")
    body = response.json()

    assert response.status_code == 200
    assert body["nome"] == nome_esperado

    requests.delete(f"{BASE_URL}/usuarios/{usuario_id}")


# VERIFICAR EMAIL DO USUARIO
def test_verificar_email_do_usuario(email_dinamico):
    payload = {
        "nome": "Teste Email",
        "email": email_dinamico,
        "password": "fazol",
        "administrador": "false",
    }
    criado = requests.post(f"{BASE_URL}/usuarios", json=payload)
    usuario_id = criado.json()["_id"]

    response = requests.get(f"{BASE_URL}/usuarios/{usuario_id}")
    body = response.json()

    assert response.status_code == 200
    assert body["email"] == email_dinamico
    assert body["email"] != ""

    requests.delete(f"{BASE_URL}/usuarios/{usuario_id}")


# VERIFICAR STATUS DE ADMIN DO USUARIO
def test_verificar_status_admin_do_usuario(email_dinamico):
    payload = {
        "nome": "Admin Check",
        "email": email_dinamico,
        "password": "fazol",
        "administrador": "true",
    }
    criado = requests.post(f"{BASE_URL}/usuarios", json=payload)
    usuario_id = criado.json()["_id"]

    response = requests.get(f"{BASE_URL}/usuarios/{usuario_id}")
    body = response.json()

    assert response.status_code == 200
    assert body["administrador"] == "true"

    requests.delete(f"{BASE_URL}/usuarios/{usuario_id}")


# ATUALIZAR USUARIO
def test_atualizar_usuario(email_dinamico):
    payload = {
        "nome": "Nome Original",
        "email": email_dinamico,
        "password": "fazol",
        "administrador": "false",
    }
    criado = requests.post(f"{BASE_URL}/usuarios", json=payload)
    usuario_id = criado.json()["_id"]

    atualizado = {
        "nome": "renam do sul123",
        "email": email_dinamico,
        "password": "fazol",
        "administrador": "true",
    }
    response = requests.put(f"{BASE_URL}/usuarios/{usuario_id}", json=atualizado)
    body = response.json()

    assert response.status_code == 200
    assert body["message"] == "Registro alterado com sucesso"

    consulta = requests.get(f"{BASE_URL}/usuarios/{usuario_id}")
    assert consulta.json()["nome"] == "renam do sul123"
    assert consulta.json()["administrador"] == "true"

    requests.delete(f"{BASE_URL}/usuarios/{usuario_id}")


# EXCLUIR USUARIO
def test_excluir_usuario(email_dinamico):
    payload = {
        "nome": "Usuario Delete",
        "email": email_dinamico,
        "password": "fazol",
        "administrador": "false",
    }
    criado = requests.post(f"{BASE_URL}/usuarios", json=payload)
    usuario_id = criado.json()["_id"]

    response = requests.delete(f"{BASE_URL}/usuarios/{usuario_id}")
    body = response.json()

    assert response.status_code == 200
    assert body["message"] == "Registro excluído com sucesso"
