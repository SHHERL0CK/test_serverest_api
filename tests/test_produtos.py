import random
import requests

from conftest import BASE_URL


# LISTAR TODOS OS PRODUTOS
def test_listar_todos_produtos():
    response = requests.get(f"{BASE_URL}/produtos")
    body = response.json()

    assert response.status_code == 200
    assert "quantidade" in body
    assert "produtos" in body
    assert isinstance(body["produtos"], list)


# CADASTRAR PRODUTO COM TOKEN DE ADMIN
def test_cadastrar_produto_com_token_admin(admin_com_token):
    payload = {
        "nome": f"Produto {random.randint(1, 100000)}",
        "preco": 100,
        "descricao": "descricao teste",
        "quantidade": 10,
    }
    headers = {"Authorization": admin_com_token["token"]}
    response = requests.post(f"{BASE_URL}/produtos", json=payload, headers=headers)
    body = response.json()

    assert response.status_code == 201
    assert body["message"] == "Cadastro realizado com sucesso"
    assert "_id" in body

    requests.delete(f"{BASE_URL}/produtos/{body['_id']}", headers=headers)


# CADASTRAR PRODUTO SEM TOKEN
def test_cadastrar_produto_sem_token():
    payload = {
        "nome": "Produto Sem Token",
        "preco": 50,
        "descricao": "teste",
        "quantidade": 5,
    }
    response = requests.post(f"{BASE_URL}/produtos", json=payload)
    body = response.json()

    assert response.status_code == 401
    assert "Token" in body["message"]


# BUSCAR PRODUTO POR ID
def test_buscar_produto_por_id(admin_com_token):
    headers = {"Authorization": admin_com_token["token"]}
    payload = {
        "nome": f"Produto Busca {random.randint(1, 100000)}",
        "preco": 200,
        "descricao": "busca por id",
        "quantidade": 3,
    }
    criado = requests.post(f"{BASE_URL}/produtos", json=payload, headers=headers)
    produto_id = criado.json()["_id"]

    response = requests.get(f"{BASE_URL}/produtos/{produto_id}")
    body = response.json()

    assert response.status_code == 200
    assert body["_id"] == produto_id
    assert body["nome"] == payload["nome"]

    requests.delete(f"{BASE_URL}/produtos/{produto_id}", headers=headers)


# VERIFICAR NOME DO PRODUTO
def test_verificar_nome_do_produto(admin_com_token):
    headers = {"Authorization": admin_com_token["token"]}
    nome_esperado = f"Produto Nome {random.randint(1, 100000)}"
    payload = {
        "nome": nome_esperado,
        "preco": 150,
        "descricao": "verificar nome",
        "quantidade": 7,
    }
    criado = requests.post(f"{BASE_URL}/produtos", json=payload, headers=headers)
    produto_id = criado.json()["_id"]

    response = requests.get(f"{BASE_URL}/produtos/{produto_id}")
    body = response.json()

    assert response.status_code == 200
    assert body["nome"] == nome_esperado

    requests.delete(f"{BASE_URL}/produtos/{produto_id}", headers=headers)


# ATUALIZAR PRODUTO
def test_atualizar_produto(admin_com_token):
    headers = {"Authorization": admin_com_token["token"]}
    payload = {
        "nome": f"Produto Original {random.randint(1, 100000)}",
        "preco": 80,
        "descricao": "original",
        "quantidade": 2,
    }
    criado = requests.post(f"{BASE_URL}/produtos", json=payload, headers=headers)
    produto_id = criado.json()["_id"]

    nome_atualizado = f"Produto Atualizado {random.randint(1, 100000)}"
    atualizado = {
        "nome": nome_atualizado,
        "preco": 120,
        "descricao": "atualizado",
        "quantidade": 5,
    }
    response = requests.put(
        f"{BASE_URL}/produtos/{produto_id}", json=atualizado, headers=headers
    )
    body = response.json()

    assert response.status_code == 200
    assert body["message"] == "Registro alterado com sucesso"

    consulta = requests.get(f"{BASE_URL}/produtos/{produto_id}")
    assert consulta.json()["nome"] == nome_atualizado
    assert consulta.json()["preco"] == 120

    requests.delete(f"{BASE_URL}/produtos/{produto_id}", headers=headers)


# EXCLUIR PRODUTO
def test_excluir_produto(admin_com_token):
    headers = {"Authorization": admin_com_token["token"]}
    payload = {
        "nome": f"Produto Delete {random.randint(1, 100000)}",
        "preco": 30,
        "descricao": "excluir",
        "quantidade": 1,
    }
    criado = requests.post(f"{BASE_URL}/produtos", json=payload, headers=headers)
    produto_id = criado.json()["_id"]

    response = requests.delete(f"{BASE_URL}/produtos/{produto_id}", headers=headers)
    body = response.json()

    assert response.status_code == 200
    assert body["message"] == "Registro excluído com sucesso"
