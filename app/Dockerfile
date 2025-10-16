# Usar uma imagem base do Python
FROM python:3.9-slim

# Definir o diretório de trabalho
WORKDIR /app

# (BOA PRÁTICA) Instalar dependências do sistema primeiro
# 'build-essential' inclui compiladores (gcc) e outras ferramentas.
# 'libpq-dev' é um exemplo para a biblioteca psycopg2 (PostgreSQL). Adicione outras conforme necessário.
RUN apt-get update && apt-get install -y --no-install-recommends \
    build-essential \
    && rm -rf /var/lib/apt/lists/*

# Copiar os arquivos de dependências
COPY requirements.txt .

# Instalar as dependências Python
RUN pip install --no-cache-dir -r requirements.txt

# Copiar o código da aplicação
COPY . .

# Comando para executar a aplicação
CMD ["python", "app.py"]