import json
from pathlib import Path

import jsonschema
import requests

from conftest import BASE_URL

SCHEMAS_DIR = Path(__file__).parent.parent / "schemas"


def _validar_schema(arquivo_schema, resposta_json):
    schema = json.loads((SCHEMAS_DIR / arquivo_schema).read_text(encoding="utf-8"))
    jsonschema.validate(instance=resposta_json, schema=schema)


# VALIDAR SCHEMA - LISTA DE USUARIOS
def test_schema_lista_usuarios():
    response = requests.get(f"{BASE_URL}/usuarios")
    assert response.status_code == 200
    _validar_schema("usuarios_lista.json", response.json())


# VALIDAR SCHEMA - LOGIN COM SUCESSO
def test_schema_login_sucesso(admin_com_token):
    response = requests.post(
        f"{BASE_URL}/login",
        json={"email": admin_com_token["email"], "password": admin_com_token["password"]},
    )
    assert response.status_code == 200
    _validar_schema("login_sucesso.json", response.json())


# VALIDAR SCHEMA - PRODUTO POR ID
def test_schema_produto_por_id(admin_com_token):
    import random

    headers = {"Authorization": admin_com_token["token"]}
    payload = {
        "nome": f"Schema {random.randint(1, 100000)}",
        "preco": 99,
        "descricao": "schema test",
        "quantidade": 1,
    }
    criado = requests.post(f"{BASE_URL}/produtos", json=payload, headers=headers)
    produto_id = criado.json()["_id"]

    response = requests.get(f"{BASE_URL}/produtos/{produto_id}")
    assert response.status_code == 200
    _validar_schema("produto_id.json", response.json())

    requests.delete(f"{BASE_URL}/produtos/{produto_id}", headers=headers)
