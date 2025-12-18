from database import get_db_connection, close_db_connection

class EventModel:
    @staticmethod
    def get_all():
        conn = get_db_connection()
        if not conn: return []
        try:
            cursor = conn.cursor(dictionary=True)
            
            
            query = """
                SELECT e.*, s.nome AS nome_espaco 
                FROM eventos_hotel e
                LEFT JOIN eventos_espacos s ON e.id_espaco = s.id_espaco
                WHERE e.status != 'cancelado'
                ORDER BY e.data_inicio DESC
            """
            cursor.execute(query)
            return cursor.fetchall()
        finally:
            close_db_connection(conn)

    @staticmethod
    def get_spaces():
        conn = get_db_connection()
        try:
            cursor = conn.cursor(dictionary=True)
            cursor.execute("SELECT * FROM eventos_espacos WHERE ativo = 1")
            return cursor.fetchall()
        finally:
            close_db_connection(conn)

    @staticmethod
    def create(data):
        conn = get_db_connection()
        try:
            cursor = conn.cursor()
            
            query = """INSERT INTO eventos_hotel 
                       (nome, id_espaco, data_inicio, data_fim, status) 
                       VALUES (%s, %s, %s, %s, 'agendado')"""
            cursor.execute(query, (data['name'], data['space_id'], data['start'], data['end']))
            conn.commit()
            return True
        finally:
            close_db_connection(conn)

    @staticmethod
    def delete(id):
        conn = get_db_connection()
        try:
            cursor = conn.cursor()
            
            cursor.execute("UPDATE eventos_hotel SET status = 'cancelado' WHERE id_evento = %s", (id,))
            conn.commit()
            return True
        finally:
            close_db_connection(conn)

    @staticmethod
    def update(id, data):
        conn = get_db_connection()
        try:
            cursor = conn.cursor()
            query = """UPDATE eventos_hotel 
                       SET nome=%s, data_inicio=%s, data_fim=%s, status=%s 
                       WHERE id_evento=%s"""
            cursor.execute(query, (data['name'], data['start'], data['end'], data['status'], id))
            conn.commit()
            return True
        finally:
            close_db_connection(conn)