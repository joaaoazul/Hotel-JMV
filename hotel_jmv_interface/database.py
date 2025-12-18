import mysql.connector
from mysql.connector import Error
from config import Config

def get_db_connection():
    try:
        conn = mysql.connector.connect(
            host=Config.MYSQL_HOST,
            user=Config.MYSQL_USER,
            password=Config.MYSQL_PASSWORD,
            database=Config.MYSQL_DATABASE,
            port=Config.MYSQL_PORT
        )
        if conn.is_connected():
            return conn
    except Error as e:
        print(f"DATABASE ERROR: {e}")
        return None

def close_db_connection(conn):
    if conn and conn.is_connected():
        conn.close()