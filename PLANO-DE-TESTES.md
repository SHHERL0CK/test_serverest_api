# Plano de Testes - ServeRest API

## Objetivo da suíte

Validar o comportamento dos endpoints de **Usuários**, **Login** e **Produtos** da API ServeRest (`https://compassuol.serverest.dev/`), garantindo respostas corretas de status code e estrutura para cenários de sucesso e de erro.

## Estratégia

| Aspecto | Decisão |
|---------|---------|
| Tipo de teste | Testes de API (caixa-preta), funcionais |
| Camada | Integração — requisições HTTP reais contra o ambiente público |
| Ferramentas | Python 3, Pytest, Requests |
| Dados | Emails e nomes dinâmicos (`random`) para evitar conflitos |
| Limpeza | Cada teste que cria dado exclui ao final (independência) |
| Autenticação | Fixture `admin_com_token` cria admin, faz login e devolve o Bearer token |

## Escopo

### Coberto

- **Usuários:** listar, cadastrar (válido, email duplicado, campos faltando), buscar por ID, atualizar, excluir
- **Login:** credenciais corretas, senha errada, email inexistente, campos vazios
- **Produtos:** listar, cadastrar (com e sem token admin), buscar por ID, atualizar, excluir
- **Extra:** validação de JSON Schema em 3 endpoints

### Fora do escopo

| Recurso | Motivo |
|---------|--------|
| Carrinhos (`/carrinhos`) | Foco do desafio em Usuários, Login e Produtos |
| Testes de carga/performance | Ambiente compartilhado, fora do objetivo funcional |
| Testes de contrato com múltiplos content-types | API usa apenas `application/json` |
| Fluxos completos de compra | Dependem de carrinhos, não priorizados nesta fase |

## Cenários por endpoint

### POST /login

- [x] Credenciais corretas → 200 + token Bearer
- [x] Senha incorreta → 401
- [x] Email inexistente → 401
- [x] Campos vazios → 400

### GET /usuarios

- [x] Listar todos → 200 + `quantidade` e `usuarios`

### POST /usuarios

- [x] Cadastro válido → 201 + `_id`
- [x] Email duplicado → 400
- [x] Campos obrigatórios faltando → 400

### GET /usuarios/{_id}

- [x] ID válido → 200 + dados do usuário
- [x] Verificar nome, email e flag administrador

### PUT /usuarios/{_id}

- [x] Atualização válida → 200

### DELETE /usuarios/{_id}

- [x] Exclusão válida → 200

### GET /produtos

- [x] Listar todos → 200 + `quantidade` e `produtos`

### POST /produtos

- [x] Com token admin → 201
- [x] Sem token → 401

### GET /produtos/{_id}

- [x] ID válido → 200
- [x] Verificar nome do produto

### PUT /produtos/{_id}

- [x] Atualização com token → 200

### DELETE /produtos/{_id}

- [x] Exclusão com token → 200

## Critérios de qualidade (teste pronto)

1. **Nome descritivo** — função `test_<acao>_<contexto>` em português
2. **Independência** — não depende da ordem de execução; cria e limpa seus próprios dados
3. **Assert específico** — valida `status_code` e campos relevantes do body
4. **Arrange-Act-Assert** — preparação, requisição e verificação claras
5. **Sem hardcode frágil** — IDs fixos evitados; emails dinâmicos via fixture

## Histórico de atualizações

| Data | Alteração |
|------|-----------|
| Semana 3 | Suíte inicial de Usuários (10 testes) |
| Bootcamp | Login, Produtos, JSON Schema, CI e documentação de cobertura |
