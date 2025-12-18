from database import get_db_connection, close_db_connection

class SupplierModel:
    @staticmethod
    def get_all():
        conn = get_db_connection()
        if not conn: return []
        try:
            cursor = conn.cursor(dictionary=True)
            cursor.execute("SELECT * FROM fornecedores WHERE ativo = 1 ORDER BY id_fornecedor DESC")
            return cursor.fetchall()
        finally:
            close_db_connection(conn)

    @staticmethod
    def create(data):
        conn = get_db_connection()
        try:
            cursor = conn.cursor()
            query = "INSERT INTO fornecedores (nome, email, empresa, ativo) VALUES (%s, %s, %s, 1)"
            cursor.execute(query, (data['nome'], data['email'], data['empresa']))
            conn.commit()
            return True
        finally:
            close_db_connection(conn)

    @staticmethod
    def delete(id):
        conn = get_db_connection()
        try:
            cursor = conn.cursor()
            cursor.execute("UPDATE fornecedores SET ativo = 0 WHERE id_fornecedor = %s", (id,))
            conn.commit()
            return True
        finally:
            close_db_connection(conn)

    @staticmethod
    def update(id, data):
        conn = get_db_connection()
        try:
            cursor = conn.cursor()
            cursor.execute("UPDATE fornecedores SET nome=%s, email=%s, empresa=%s WHERE id_fornecedor=%s", 
                           (data['nome'], data['email'], data['empresa'], id))
            conn.commit()
            return True
        finally:
            close_db_connection(conn)