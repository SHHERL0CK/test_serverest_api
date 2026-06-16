# Bug Report #01 — Senha exposta em texto claro no GET de usuário

**Severidade:** Alta  
**Endpoint:** `GET /usuarios/{_id}`  
**Ambiente:** https://compassuol.serverest.dev/

## Descrição

Ao consultar um usuário por ID, a API retorna o campo `password` em texto claro no corpo da resposta JSON.

## Passos para reproduzir

1. Cadastrar um usuário via `POST /usuarios`:
   ```json
   {
     "nome": "Teste Bug",
     "email": "bug@teste.com",
     "password": "minhasenha123",
     "administrador": "false"
   }
   ```
2. Anotar o `_id` retornado na resposta.
3. Consultar o usuário via `GET /usuarios/{_id}`.

## Resultado esperado

A senha **não** deveria ser retornada na resposta (campo omitido ou mascarado), seguindo boas práticas de segurança de APIs.

## Resultado obtido

A resposta inclui a senha em texto claro:

```json
{
  "nome": "Teste Bug",
  "email": "bug@teste.com",
  "password": "minhasenha123",
  "administrador": "false",
  "_id": "xxxxxxxxxxxxxxxx"
}
```

## Evidências

- Status code: `200`
- Campo sensível `password` visível no body
- Reproduzido em múltiplas execuções dos testes automatizados (`test_buscar_usuario_por_id`)

## Impacto

Exposição de credenciais de usuários para qualquer cliente que consulte o endpoint, representando risco de segurança em ambiente real.

---

> Copie este conteúdo para uma **Issue** no GitHub do seu repositório conforme solicitado no desafio.
