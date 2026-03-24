import os

class Config:
    SECRET_KEY = os.environ.get('SECRET_KEY') or 'key_v5_crud_master'
    MYSQL_HOST = '127.0.0.1'
    MYSQL_USER = 'root'
    MYSQL_PASSWORD = '' 
    MYSQL_DATABASE = 'hotel' 
    MYSQL_PORT = 3306
