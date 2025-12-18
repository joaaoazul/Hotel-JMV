from database import get_db_connection, close_db_connection

class ServiceModel:
    @staticmethod
    def get_all():
        conn = get_db_connection()
        if not conn: return []
        try:
            cursor = conn.cursor(dictionary=True)
            cursor.execute("SELECT * FROM servicos WHERE ativo = 1")
            return cursor.fetchall()
        finally:
            close_db_connection(conn)

    @staticmethod
    def create(data):
        conn = get_db_connection()
        if not conn: return False
        try:
            cursor = conn.cursor()
            query = "INSERT INTO servicos (nome_servico, preco_servico, ativo) VALUES (%s, %s, 1)"
            cursor.execute(query, (data['name'], data['price']))
            conn.commit()
            return True
        finally:
            close_db_connection(conn)

    @staticmethod
    def update(id, data):
        conn = get_db_connection()
        if not conn: return False
        try:
            cursor = conn.cursor()
            query = "UPDATE servicos SET nome_servico = %s, preco_servico = %s WHERE id_servico = %s"
            cursor.execute(query, (data['name'], data['price'], id))
            conn.commit()
            return True
        finally:
            close_db_connection(conn)

    @staticmethod
    def delete(id):
        conn = get_db_connection()
        if not conn: return False
        try:
            cursor = conn.cursor()
            
            cursor.execute("UPDATE servicos SET ativo = 0 WHERE id_servico = %s", (id,))
            conn.commit()
            return True
        finally:
            close_db_connection(conn)
