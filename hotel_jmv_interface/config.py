import os
class Config:
    SECRET_KEY = os.environ.get('SECRET_KEY') or 'chave-secreta'
    # As variáveis TÊM de ser MYSQL_... para bater certo com o database.py
    MYSQL_HOST = os.environ.get('DATABASE_HOST', 'db')
    MYSQL_USER = os.environ.get('DATABASE_USER', 'root')
    MYSQL_PASSWORD = os.environ.get('DATABASE_PASS', '')
    MYSQL_DATABASE = os.environ.get('DATABASE_NAME', 'hotel_jmv') # Nome real
    MYSQL_PORT = 3306