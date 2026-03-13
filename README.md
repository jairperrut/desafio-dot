# Desafio Backend

Projeto com 3 aplicações Python:

**Questão 1** - API REST de biblioteca com FastAPI  
**Questão 2** - Chatbot com Langchain e OpenAI  
**Questão 3** - Busca semântica com FAISS

## Rodando com Docker

Pré-requisitos: Docker e Docker Compose

```bash
# Build dos containers
docker compose build

```

## Questão 1 - API de Biblioteca

API REST para gerenciar livros.

```bash
# Rodar
docker compose up questao1-api

# Acessar
http://localhost:8000/docs
```

Endpoints:
- `GET /` - Info da API
- `POST /livros` - Criar livro
- `GET /livros` - Listar livros
- `GET /livros/buscar?titulo=nome` - Buscar por título/autor
- `GET /livros/{id}` - Buscar por ID

Exemplo:
```bash
curl -X POST http://localhost:8000/livros \
  -H "Content-Type: application/json" \
  -d '{"titulo":"Test","autor":"Author","data_publicacao":"2024-01-01","resumo":"Test book"}'
```

## Questão 2 - Chatbot

Chatbot especializado em Python usando OpenAI.

Configurar chave da API:
```bash
cp .env.example .env
# Adicionar OPENAI_API_KEY no .env
```

Rodar:
```bash
docker compose run --rm questao2-chatbot
```

## Questão 3 - Busca Semântica

Sistema de busca semântica com FAISS.

```bash
docker compose run --rm questao3-busca
```

## Testes

Rodar todos os testes:
```bash
docker compose run --rm questao1-api pytest questao1/tests/ -v
docker compose run --rm questao2-chatbot pytest questao2/tests/ -v
docker compose run --rm questao3-busca pytest questao3/tests/ -v
```
