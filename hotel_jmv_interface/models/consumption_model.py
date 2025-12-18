from database import get_db_connection, close_db_connection

class ConsumptionModel:
    @staticmethod
    def add_service(reserva_id, servico_id, quantidade):
        conn = get_db_connection()
        if not conn: return False
        try:
            cursor = conn.cursor()
            
            cursor.execute("SELECT preco_servico FROM servicos WHERE id_servico = %s", (servico_id,))
            res = cursor.fetchone()
            if not res: return False
            preco = res[0]

            
            
            query = """INSERT INTO consumos (id_reserva, id_servico, quantidade, preco_uni) 
                       VALUES (%s, %s, %s, %s)"""
            cursor.execute(query, (reserva_id, servico_id, quantidade, preco))
            
            conn.commit()
            return True
        finally:
            close_db_connection(conn)