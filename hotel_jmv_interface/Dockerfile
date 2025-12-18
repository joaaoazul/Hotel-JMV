# 1. Imagem Base
FROM python:3.11-slim

# 2. Variáveis de Ambiente
ENV PYTHONDONTWRITEBYTECODE 1
ENV PYTHONUNBUFFERED 1
# === A CORREÇÃO ESTÁ AQUI EM BAIXO ===
# Isto diz ao Python: "Procura módulos na pasta /code também"
ENV PYTHONPATH /code

# 3. Diretório de Trabalho
WORKDIR /code

# 4. Instalar Dependências
COPY requirements.txt /code/
RUN pip install --no-cache-dir -r requirements.txt

# 5. Copiar o Código
COPY . /code/

# 6. Comando de Execução
CMD ["gunicorn", "--bind", "0.0.0.0:80", "app:app"]