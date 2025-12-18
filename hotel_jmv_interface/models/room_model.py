from database import get_db_connection, close_db_connection

class RoomModel:
    @staticmethod
    def get_all_detailed():
        conn = get_db_connection()
        if not conn: return []
        try:
            cursor = conn.cursor(dictionary=True)
            query = """
                SELECT q.*, t.nome_tipo, t.capacidade_padrao
                FROM quartos q
                JOIN tipo_quarto t ON q.id_tipo = t.id_tipo
                WHERE q.ativo = 1
                ORDER BY q.numero ASC
            """
            cursor.execute(query)
            return cursor.fetchall()
        finally:
            close_db_connection(conn)

    @staticmethod
    def get_types():
        conn = get_db_connection()
        if not conn: return []
        try:
            cursor = conn.cursor(dictionary=True)
            cursor.execute("SELECT * FROM tipo_quarto WHERE ativo = 1")
            return cursor.fetchall()
        finally:
            close_db_connection(conn)

    @staticmethod
    def create(data):
        conn = get_db_connection()
        if not conn: return False
        try:
            cursor = conn.cursor()
            query = "INSERT INTO quartos (numero, andar, id_tipo, estado, ativo) VALUES (%s, %s, %s, 'disponivel', 1)"
            cursor.execute(query, (data['number'], data['floor'], data['type_id']))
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
            
            query = "UPDATE quartos SET numero=%s, andar=%s, id_tipo=%s, estado=%s WHERE id_quarto=%s"
            cursor.execute(query, (data['number'], data['floor'], data['type_id'], data['status'], id))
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
            
            cursor.execute("UPDATE quartos SET ativo = 0 WHERE id_quarto = %s", (id,))
            conn.commit()
            return True
        finally:
            close_db_connection(conn)

    @staticmethod
    def get_summary():
        conn = get_db_connection()
        if not conn: return {'disponivel': 0}
        stats = {'disponivel': 0, 'ocupado': 0, 'limpeza': 0, 'manutencao': 0}
        try:
            cursor = conn.cursor(dictionary=True)
            cursor.execute("SELECT estado, COUNT(*) as total FROM quartos WHERE ativo = 1 GROUP BY estado")
            for row in cursor.fetchall():
                st = row['estado'].lower()
                if st in stats: stats[st] = row['total']
            return stats
        finally:
            close_db_connection(conn)
