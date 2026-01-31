# Linear Algebra API

API RESTful desenvolvida em Python utilizando FastAPI para execução de operações fundamentais e avançadas de Álgebra Linear, com foco acadêmico, educacional e científico. O projeto foi concebido para aplicar conceitos matemáticos de forma rigorosa, mantendo boas práticas de engenharia de software, com separação clara entre domínio matemático e camada de interface web.

## Objetivo do Projeto

Fornecer uma API confiável e bem documentada para cálculos de Álgebra Linear, permitindo que aplicações externas realizem operações matemáticas com validação formal, clareza de erros e resultados determinísticos.

## Contexto Acadêmico

O projeto aplica conceitos fundamentais de matrizes, vetores, sistemas lineares, álgebra matricial, modelagem matemática e arquitetura em camadas. É indicado para estudo acadêmico, portfólio técnico, base para TCC e apoio ao ensino de Álgebra Linear em cursos de Ciência da Computação, Engenharia e Matemática.

## Arquitetura do Projeto

A aplicação é organizada em camadas, separando responsabilidades entre API HTTP, serviços de coordenação e domínio matemático puro.

Estrutura de diretórios:

app/
├── main.py  
 ├── api/
│ └── v1/
│ ├── matrices.py
│ ├── vectors.py
│ └── systems.py
├── domain/
│ ├── matrix.py
│ └── vector.py
├── services/
│ └── linear_algebra.py
├── schemas/
│ └── matrix.py
└── errors/
└── math_errors.py

## Escopo Funcional

Matrizes: soma, subtração, multiplicação, transposta, determinante, inversa (quando existente) e traço.  
Vetores: soma, produto escalar e norma.  
Sistemas lineares: resolução pelo método de Gauss e validação de sistemas impossíveis ou indeterminados.

## Requisitos Funcionais

A API deve aceitar e retornar dados no formato JSON. Deve validar dimensões de matrizes e vetores, impedir operações matematicamente inválidas, permitir cálculo de inversa apenas quando o determinante for diferente de zero, retornar erros explícitos para sistemas inválidos e fornecer respostas determinísticas e previsíveis.

## Requisitos Não Funcionais

A aplicação deve ser desenvolvida em Python 3.10 ou superior, utilizando FastAPI e Uvicorn como servidor ASGI. Deve fornecer documentação automática via OpenAPI (Swagger), manter separação clara entre domínio matemático e camada web e permitir reutilização e testes do código.

## Formato dos Dados

Matriz:
{
"rows": [
[1, 2],
[3, 4]
]
}

Sistema Linear:
{
"A": [[2, 1], [5, 3]],
"b": [1, 2]
}

## Tratamento de Erros Matemáticos

A API deve retornar mensagens claras para erros matemáticos como dimensões incompatíveis, matriz singular e sistema sem solução. Exemplo de erro:

{
"error": "Matrix is singular (determinant = 0)"
}

## Versionamento da API

A API deve utilizar versionamento via URL no formato /api/v1/.

## Checklist de Conformidade

- **Estrutura do projeto organizada em camadas:** Done — `app/` contém `api/`, `models/`, `core/` e `tests/`. (Próximo: extrair `domain/` para separar domínio matemático se desejar.)
- **Versionamento da API:** Done — endpoints disponíveis em `/v1` e também expostos sob a rota compatível `/api/v1` para interoperabilidade.
- **Operações básicas com matrizes:** Done — implementado `POST /v1/matrix/multiply`, `POST /v1/matrix/add`, `POST /v1/matrix/subtract`, `POST /v1/matrix/transpose`, `POST /v1/matrix/trace`, `POST /v1/matrix/determinant`, `POST /v1/matrix/inverse`.
- **Operações básicas com vetores:** Done — implementado `POST /v1/vector/dot`, `POST /v1/vector/add`, `POST /v1/vector/subtract`, `POST /v1/vector/norm`, `POST /v1/vector/scale`.
- **Resolução de sistemas lineares:** Done — implementado solver `POST /v1/system/solve` com detecção de soluções únicas, infinitas e inconsistentes.
- **Validações matemáticas corretas:** Done — validações dimensionais e tolerância numérica (`epsilon`) presentes; próxima iteração: parametrizar/afinar tolerâncias conforme objetivo de precisão.
- **Tratamento de erros explícito:** Done — `app/core/errors.py` introduz `APIError`/`BadRequestError`/`MathError` com handler que retorna JSON padronizado (`{"error":"...","code":"..."}`). (Próximo: ampliar códigos e mapear exceções internas.)
- **Documentação disponível em /docs:** Done — FastAPI gera OpenAPI/Swagger; modelos atualizados com exemplos e respostas de erro registradas. (Próximo: adicionar exemplos de resposta no OpenAPI e atualizar README com curl exemplos.)

## Execução do Projeto

Para iniciar o servidor de desenvolvimento (duas opções):

- Usando `uvicorn` diretamente:

```sh
uvicorn app:app --reload
```

- Usando o launcher Python (`main.py`):

```sh
python main.py
```

A aplicação estará disponível em http://127.0.0.1:8000 e a documentação em http://127.0.0.1:8000/docs.

## Developer setup

Recomendado: use um ambiente virtual Python (venv). Exemplo (Windows PowerShell):

```powershell
python -m venv venv
./venv/Scripts/Activate.ps1
pip install -r requirements.txt
```

Se preferir instalar dependências de desenvolvimento (pytest):

```powershell
pip install -r requirements.txt pytest httpx
```

Rodar testes locais:

```powershell
F:/work-projects/Ez-api/linear-algebra-api/venv/Scripts/python.exe -m pytest -q
```

## Estado atual (implementado)

Esta seção resume o que já foi implementado neste repositório até o momento. Mantivemos o escopo original do README e adicionamos as implementações iniciais para facilitar desenvolvimento e testes.

- Endpoints de status e saúde:
  - `GET /` — retorna `{"status": "API rodando", "version": "1.0.0"}`
  - `GET /health` — retorna `{"ok": true}`
- Endpoints de Álgebra Linear (namespace `/v1`):
  - `POST /v1/matrix/multiply` — multiplicação de matrizes; valida dimensões e retorna `{"result": [[...]]}`
  - `POST /v1/matrix/add` — soma de matrizes; retorna `{"result": [[...]]}`
  - `POST /v1/matrix/subtract` — subtração de matrizes; retorna `{"result": [[...]]}`
  - `POST /v1/matrix/transpose` — transposta; retorna `{"result": [[...]]}`
  - `POST /v1/matrix/trace` — traço (matrizes quadradas); retorna `{"value": <number>}`
  - `POST /v1/matrix/determinant` — determinante (matrizes quadradas); retorna `{"value": <number>}`
  - `POST /v1/matrix/inverse` — inversa (matrizes quadradas e não singulares); retorna `{"result": [[...]]}`
  - `POST /v1/vector/dot` — produto escalar de vetores; valida comprimento e retorna `{"dot": <number>}`
  - `POST /v1/system/solve` — resolve Ax=b; retorna `{"x": [...]}` ou erros (`NO_SOLUTION`, `INFINITE_SOLUTIONS`).
- Tratamento de erros padronizado:
  - `app/core/errors.py` fornece `APIError` e derivadas (`BadRequestError`, `MathError`) e um handler que retorna um JSON consistente: `{ "error": "msg", "code": "ERROR_CODE", ... }`.
- OpenAPI / documentação:
  - Modelos Pydantic enriquecidos com exemplos para aparecerem no Swagger UI (`/docs`).
  - Responses de erro registrados nos endpoints para aparecer no OpenAPI.
- Infraestrutura e qualidade:
  - Migração para Lifespan handlers (remove warnings de `on_event`).
  - CORS configurado (origens locais de desenvolvimento).
  - Testes automatizados com `pytest` e `fastapi.testclient` cobrindo endpoints e cenários de erro (comandos abaixo).

## Testes e verificação rápida

Com o ambiente virtual ativo, instale as dependências e rode a suíte de testes:

```powershell
pip install -r requirements.txt  # ou pip install fastapi "uvicorn[standard]" pytest httpx
F:/work-projects/Ez-api/linear-algebra-api/venv/Scripts/python.exe -m pytest -q
```

Expectativa: a suíte inicial cobre `/`, `/health`, `matrix/multiply` e `vector/dot` e deve passar com sucesso no estado atual.

### Novos testes adicionados

- **Arquivo:** `tests/test_vectors.py` — cobre os endpoints de vetor: `POST /v1/vector/add`, `POST /v1/vector/subtract`, `POST /v1/vector/norm`, `POST /v1/vector/scale` (inclui casos de sucesso e validação/erro).

- **Executar apenas os testes de vetor:**

```powershell
F:/work-projects/Ez-api/linear-algebra-api/venv/Scripts/python.exe -m pytest tests/test_vectors.py -q
```

- **Executar toda a suíte de testes:**

```powershell
F:/work-projects/Ez-api/linear-algebra-api/venv/Scripts/python.exe -m pytest -q
```

## Exemplos de uso (curl)

- Status / Health

```sh
curl http://127.0.0.1:8000/
curl http://127.0.0.1:8000/health
```

- Multiplicação de matrizes

```sh
curl -X POST http://127.0.0.1:8000/v1/matrix/multiply \
  -H "Content-Type: application/json" \
  -d '{"a": [[1,2],[3,4]], "b": [[5,6],[7,8]]}'
```

- Soma de matrizes

```sh
curl -X POST http://127.0.0.1:8000/v1/matrix/add \
  -H "Content-Type: application/json" \
  -d '{"a": [[1,2],[3,4]], "b": [[5,6],[7,8]]}'
```

- Produto escalar de vetores

```sh
curl -X POST http://127.0.0.1:8000/v1/vector/dot \
  -H "Content-Type: application/json" \
  -d '{"a": [1,3,-5], "b": [4,-2,-1]}'
```

- Resolver sistema linear Ax=b

```sh
curl -X POST http://127.0.0.1:8000/v1/system/solve \
  -H "Content-Type: application/json" \
  -d '{"A": [[2,1],[5,3]], "b": [1,2]}'
```

## Códigos de erro e respostas

Erros retornam JSON padronizado: `{ "error": "mensagem", "code": "CÓDIGO_ERRO", "details": ... }`.

Principais códigos já usados:

- `DIMENSION_MISMATCH` — dimensões incompatíveis para a operação.
- `INVALID_SHAPE` — linhas de tamanhos diferentes em uma matriz.
- `EMPTY_MATRIX` — matriz vazia ou mal formada.
- `NOT_SQUARE` — operação exige matriz quadrada.
- `SINGULAR_MATRIX` — matriz singular (não invertível) — usada na inversa.
- `NO_SOLUTION` — sistema inconsistente (sem solução).
- `INFINITE_SOLUTIONS` — sistema consistente com infinitas soluções.

Exemplo de resposta de erro:

```json
{
  "error": "System has infinitely many solutions",
  "code": "INFINITE_SOLUTIONS"
}
```

## Extensões Futuras

Autovalores e autovetores, decomposição LU e QR, suporte a números complexos, integração com bibliotecas simbólicas e exportação de resultados em LaTeX.

## Referências

Lay, David C. — Linear Algebra and Its Applications  
Strang, Gilbert — Introduction to Linear Algebra  
Documentação oficial do FastAPI

## Considerações Finais

Este projeto prioriza rigor matemático, clareza arquitetural e utilidade acadêmica, evitando soluções simplistas ou meramente comerciais.
