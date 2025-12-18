from database import get_db_connection, close_db_connection

class IncidentModel:
    @staticmethod
    def get_all():
        conn = get_db_connection()
        try:
            cursor = conn.cursor(dictionary=True)
            query = """SELECT i.*, q.numero as quarto 
                       FROM incidentes i 
                       LEFT JOIN quartos q ON i.id_quarto = q.id_quarto 
                       ORDER BY i.status ASC"""
            cursor.execute(query)
            return cursor.fetchall()
        finally:
            close_db_connection(conn)

    @staticmethod
    def create(data):
        conn = get_db_connection()
        try:
            cursor = conn.cursor()
            
            
            room_id = data['room_id'] if data['room_id'] else None
            
            
            query = "INSERT INTO incidentes (id_quarto, tipo, status) VALUES (%s, %s, 'aberto')"
            cursor.execute(query, (room_id, data['type']))
            
            
            
            if room_id:
                cursor.execute("UPDATE quartos SET estado = 'manutencao' WHERE id_quarto = %s", (room_id,))
                
            conn.commit()
            return True
        finally:
            close_db_connection(conn)

    @staticmethod
    def resolve(id):
        conn = get_db_connection()
        try:
            cursor = conn.cursor()
            
            
            cursor.execute("UPDATE incidentes SET status = 'resolvido' WHERE id_incidente = %s", (id,))
            
            
            cursor.execute("SELECT id_quarto FROM incidentes WHERE id_incidente = %s", (id,))
            res = cursor.fetchone()
            
            if res and res[0]:
                room_id = res[0]
                
                
                
                cursor.execute("SELECT COUNT(*) FROM incidentes WHERE id_quarto = %s AND status = 'aberto'", (room_id,))
                count_result = cursor.fetchone()
                count = count_result[0] if count_result else 0
                
                
                if count == 0:
                    cursor.execute("UPDATE quartos SET estado = 'disponivel' WHERE id_quarto = %s", (room_id,))
            
            conn.commit()
            return True
        finally:
            close_db_connection(conn)