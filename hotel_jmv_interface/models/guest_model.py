from database import get_db_connection, close_db_connection

class GuestModel:
    @staticmethod
    def get_all():
        conn = get_db_connection()
        if not conn: return []
        try:
            cursor = conn.cursor(dictionary=True)
            cursor.execute("SELECT * FROM clientes WHERE ativo = 1 ORDER BY id_cliente DESC")
            return cursor.fetchall()
        finally:
            close_db_connection(conn)

    @staticmethod
    def get_by_id(id):
        conn = get_db_connection()
        if not conn: return None
        try:
            cursor = conn.cursor(dictionary=True)
            cursor.execute("SELECT * FROM clientes WHERE id_cliente = %s", (id,))
            return cursor.fetchone()
        finally:
            close_db_connection(conn)

    @staticmethod
    def create(data):
        conn = get_db_connection()
        if not conn: return False
        try:
            cursor = conn.cursor()
            query = "INSERT INTO clientes (nome, email, telemovel, nif) VALUES (%s, %s, %s, %s)"
            cursor.execute(query, (data['name'], data['email'], data['phone'], data['nif']))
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
            query = "UPDATE clientes SET nome=%s, email=%s, telemovel=%s, nif=%s WHERE id_cliente=%s"
            cursor.execute(query, (data['name'], data['email'], data['phone'], data['nif'], id))
            conn.commit()
            return True
        finally:
            close_db_connection(conn)

    @staticmethod
    def delete(guest_id):
        conn = get_db_connection()
        if not conn: return False
        try:
            cursor = conn.cursor()
            cursor.execute("UPDATE clientes SET ativo = 0 WHERE id_cliente = %s", (guest_id,))
            conn.commit()
            return True
        finally:
            close_db_connection(conn)
