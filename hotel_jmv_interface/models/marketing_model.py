from database import get_db_connection, close_db_connection

class MarketingModel:
    @staticmethod
    def get_all():
        conn = get_db_connection()
        try:
            cursor = conn.cursor(dictionary=True)
            cursor.execute("SELECT * FROM campanhas_marketing")
            return cursor.fetchall()
        finally:
            close_db_connection(conn)

    @staticmethod
    def create(data):
        conn = get_db_connection()
        try:
            cursor = conn.cursor()
            query = "INSERT INTO campanhas_marketing (nome, codigo, validade, desconto) VALUES (%s, %s, %s, %s)"
            cursor.execute(query, (data['nome'], data['codigo'], data['validade'], data['desconto']))
            conn.commit()
            return True
        finally:
            close_db_connection(conn)

    @staticmethod
    def delete(id):
        conn = get_db_connection()
        try:
            cursor = conn.cursor()
            cursor.execute("DELETE FROM campanhas_marketing WHERE id_camp = %s", (id,))
            conn.commit()
            return True
        finally:
            close_db_connection(conn)