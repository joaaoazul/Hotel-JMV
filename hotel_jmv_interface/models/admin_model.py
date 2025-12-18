from database import get_db_connection, close_db_connection

class AdminModel:
    @staticmethod
    def get_all_staff():
        conn = get_db_connection()
        if not conn: return []
        try:
            cursor = conn.cursor(dictionary=True)
            cursor.execute("SELECT * FROM funcionarios WHERE ativo = 1")
            return cursor.fetchall()
        finally:
            close_db_connection(conn)

    @staticmethod
    def add_staff(data):
        conn = get_db_connection()
        if not conn: return False
        try:
            cursor = conn.cursor()
            query = "INSERT INTO funcionarios (nome, email, cargo, ativo) VALUES (%s, %s, %s, 1)"
            cursor.execute(query, (data['name'], data['email'], data['role']))
            conn.commit()
            return True
        finally:
            close_db_connection(conn)

    @staticmethod
    def delete_staff(id):
        conn = get_db_connection()
        if not conn: return False
        try:
            cursor = conn.cursor()
            cursor.execute("UPDATE funcionarios SET ativo = 0 WHERE id_func = %s", (id,))
            conn.commit()
            return True
        finally:
            close_db_connection(conn)
