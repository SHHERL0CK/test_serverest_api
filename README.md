# Desafio Semana 3 + Bootcamp — Testes de API ServeRest

Suíte de testes automatizados em **Python + Pytest + Requests** para a API [ServeRest](https://compassuol.serverest.dev/).

> **Nota sobre a URL da API:** o desafio indica `compassuol.serverest.dev`, mas esse ambiente estava retornando `201` no cadastro sem persistir o usuário (login e busca por ID falhavam). Os testes usam `https://serverest.dev`, que é a mesma API ServeRest oficial e estável.

## Pré-requisitos

- Python 3.10+
- pip

## Como rodar

```bash
# Instalar dependências
pip install -r requirements.txt

# Executar todos os testes
python -m pytest -v

# Executar apenas usuários
python -m pytest tests/test_usuarios.py -v

# Executar apenas login
python -m pytest tests/test_login.py -v

# Executar apenas produtos
python -m pytest tests/test_produtos.py -v
```

## Estrutura do projeto

```
.
├── conftest.py              # Fixtures compartilhadas (email dinâmico, admin + token)
├── PLANO-DE-TESTES.md       # Planejamento da suíte
├── requirements.txt
├── schemas/                 # JSON Schemas (desafio extra)
├── tests/
│   ├── test_usuarios.py     # 10 testes — CRUD de usuários
│   ├── test_login.py        # 4 testes — autenticação
│   ├── test_produtos.py     # 7 testes — CRUD de produtos
│   └── test_schemas.py      # 3 testes — validação de estrutura (extra)
├── docs/
│   └── bug-report-01-senha-exposta.md
└── .github/workflows/tests.yml  # CI automático (extra)
```

## Cenários cobertos

| Módulo   | Testes | Cenários |
|----------|--------|----------|
| Usuários | 10     | listar, cadastrar válido, email duplicado, campos faltando, buscar por ID, verificar nome/email/admin, atualizar, excluir |
| Login    | 4      | credenciais corretas, senha errada, email inexistente, campos vazios |
| Produtos | 7      | listar, cadastrar com/sem token, buscar por ID, verificar nome, atualizar, excluir |
| Schemas  | 3      | estrutura de lista de usuários, login e produto por ID |

**Total: 24 testes**

## Análise de cobertura

Metodologia baseada no artigo [Como verificar a cobertura de testes de APIs REST](https://medium.com/revista-dtar/como-verificar-a-cobertura-de-testes-da-api-rest-9e2f745564b) (Revista DTAR).

### Path Coverage (endpoints / URIs)

A API ServeRest possui **16 endpoints** (URIs distintas):

| Endpoint | Coberto? |
|----------|----------|
| POST /login | Sim |
| GET /usuarios | Sim |
| POST /usuarios | Sim |
| GET /usuarios/{_id} | Sim |
| PUT /usuarios/{_id} | Sim |
| DELETE /usuarios/{_id} | Sim |
| GET /produtos | Sim |
| POST /produtos | Sim |
| GET /produtos/{_id} | Sim |
| PUT /produtos/{_id} | Sim |
| DELETE /produtos/{_id} | Sim |
| GET /carrinhos | Não |
| POST /carrinhos | Não |
| GET /carrinhos/{_id} | Não |
| DELETE /carrinhos/concluir-compra | Não |
| DELETE /carrinhos/cancelar-compra | Não |

**Path Coverage: 11 / 16 = 68,75%**

### Operator Coverage (métodos HTTP)

Total de **16 operações** na API. A suíte cobre **11 operações**.

**Operator Coverage: 11 / 16 = 68,75%**

### Status Code Coverage

| Operação | Status testados |
|----------|-----------------|
| POST /login | 200, 400, 401 |
| POST /usuarios | 201, 400 |
| GET /usuarios | 200 |
| GET /usuarios/{_id} | 200 |
| PUT /usuarios/{_id} | 200 |
| DELETE /usuarios/{_id} | 200 |
| POST /produtos | 201, 401 |
| GET /produtos | 200 |
| GET /produtos/{_id} | 200 |
| PUT /produtos/{_id} | 200 |
| DELETE /produtos/{_id} | 200 |

**Status Code Coverage estimada: ~60%** (cenários de erro adicionais como ID inválido e token expirado ficaram de fora)

### Cobertura total consolidada

| Critério | Percentual |
|----------|------------|
| Path Coverage | **68,75%** |
| Operator Coverage | **68,75%** |
| Status Code Coverage | **~60%** |

### Cenários fora do escopo e motivos

| Cenário | Motivo |
|---------|--------|
| Carrinhos (todos os endpoints) | Escopo do desafio focou em Usuários, Login e Produtos |
| ID inválido em GET/PUT/DELETE | Prioridade nos fluxos felizes e erros de negócio |
| Token expirado | Requer manipulação de tempo; ambiente compartilhado |
| Exclusão de usuário com carrinho ativo | Depende de fluxo de carrinhos |
| Testes de content-type XML | API documentada apenas com JSON |

## Bug encontrado

Durante os testes, identificamos que `GET /usuarios/{_id}` retorna a **senha em texto claro**. Detalhes em [`docs/bug-report-01-senha-exposta.md`](docs/bug-report-01-senha-exposta.md) — abra uma Issue no GitHub com esse conteúdo.

## Desafios extras implementados

- **Extra 1:** JSON Schema em 3 endpoints (`tests/test_schemas.py`)
- **Extra 2:** GitHub Actions (`.github/workflows/tests.yml`)

## Referências

- [ServeRest API](https://compassuol.serverest.dev/)
- [Pytest + Requests — Medium](https://laerciosantanna.medium.com/mastering-restful-api-testing-with-pytest-56d22460a9c4)
- [Test Smells — bootcamp-calculadora](https://github.com/juniorschmitz/bootcamp-calculadora-test-smells)
