# Dockerfile para o Projeto - Desafio Técnico Backend + IA

FROM python:3.11-slim

# Metadados
LABEL maintainer="Backend Developer"
LABEL description="Desafio Técnico - API, Chatbot e Busca Semântica"

# Variáveis de ambiente
ENV PYTHONUNBUFFERED=1 \
    PYTHONDONTWRITEBYTECODE=1 \
    PIP_NO_CACHE_DIR=1 \
    PIP_DISABLE_PIP_VERSION_CHECK=1

# Diretório de trabalho
WORKDIR /app

# Instalar dependências do sistema
RUN apt-get update && apt-get install -y \
    build-essential \
    curl \
    && rm -rf /var/lib/apt/lists/*

# Copiar requirements primeiro (cache layer)
COPY requirements.txt .

# Instalar dependências Python
RUN pip install --no-cache-dir -r requirements.txt

# Copiar código do projeto
COPY . .

# Criar diretório para dados persistentes
RUN mkdir -p /app/data

# Expor porta para a API (Questão 1)
EXPOSE 8000

# Healthcheck para a API
HEALTHCHECK --interval=30s --timeout=10s --start-period=40s --retries=3 \
    CMD curl -f http://localhost:8000/health || exit 1

# Comando padrão (pode ser sobrescrito no docker-compose)
CMD ["python", "-m", "questao1.main"]
