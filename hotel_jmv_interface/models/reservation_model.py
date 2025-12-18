from database import get_db_connection, close_db_connection

class ReservationModel:
    @staticmethod
    def get_all():
        conn = get_db_connection()
        if not conn: return []
        try:
            cursor = conn.cursor(dictionary=True)
            query = """
                SELECT r.id_reserva, r.data_entrada, r.data_saida, r.status, r.n_hospedes, r.id_quarto,
                       c.nome AS guest_name, q.numero AS room_number
                FROM reservas r
                JOIN clientes c ON r.id_cliente = c.id_cliente
                LEFT JOIN quartos q ON r.id_quarto = q.id_quarto
                ORDER BY r.id_reserva DESC
            """
            cursor.execute(query)
            return cursor.fetchall()
        finally:
            close_db_connection(conn)

    @staticmethod
    def get_by_id(id):
        conn = get_db_connection()
        if not conn: return None
        try:
            cursor = conn.cursor(dictionary=True)
            cursor.execute("SELECT * FROM reservas WHERE id_reserva = %s", (id,))
            return cursor.fetchone()
        finally:
            close_db_connection(conn)

    @staticmethod
    def create(data):
        conn = get_db_connection()
        if not conn: return False
        try:
            cursor = conn.cursor()
            cursor.execute("SELECT id_cliente FROM clientes WHERE email = %s", (data['email'],))
            res = cursor.fetchone()
            if res:
                guest_id = res[0]
            else:
                cursor.execute("INSERT INTO clientes (nome, email, telemovel, nif) VALUES (%s, %s, %s, %s)", 
                               (data['name'], data['email'], data['phone'], data['cc']))
                guest_id = cursor.lastrowid

            
            query = """
                INSERT INTO reservas (id_cliente, id_quarto, data_entrada, data_saida, n_hospedes, status)
                VALUES (%s, %s, %s, %s, %s, 'pending')
            """
            cursor.execute(query, (guest_id, data['room_id'], data['checkin'], data['checkout'], data['guests']))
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
            query = """
                UPDATE reservas 
                SET id_quarto = %s, data_entrada = %s, data_saida = %s, n_hospedes = %s 
                WHERE id_reserva = %s
            """
            cursor.execute(query, (data['room_id'], data['checkin'], data['checkout'], data['guests'], id))
            conn.commit()
            return True
        finally:
            close_db_connection(conn)

    @staticmethod
    def cancel(id):
        conn = get_db_connection()
        if not conn: return False
        try:
            cursor = conn.cursor()
            
            cursor.execute("UPDATE reservas SET status = 'cancelled' WHERE id_reserva = %s", (id,))
            
            cursor.execute("SELECT id_quarto FROM reservas WHERE id_reserva = %s", (id,))
            res = cursor.fetchone()
            if res and res[0]:
                
                cursor.execute("UPDATE quartos SET estado = 'available' WHERE id_quarto = %s", (res[0],))
            
            conn.commit()
            return True
        finally:
            close_db_connection(conn)

    @staticmethod
    def perform_checkin(res_id):
        conn = get_db_connection()
        if not conn: return False
        try:
            cursor = conn.cursor()
            
            cursor.execute("UPDATE reservas SET status = 'active', check_in = NOW() WHERE id_reserva = %s", (res_id,))
            cursor.execute("SELECT id_quarto FROM reservas WHERE id_reserva = %s", (res_id,))
            res = cursor.fetchone()
            if res and res[0]:
                
                cursor.execute("UPDATE quartos SET estado = 'occupied' WHERE id_quarto = %s", (res[0],))
            conn.commit()
            return True
        finally:
            close_db_connection(conn)

    @staticmethod
    def perform_checkout(res_id):
        conn = get_db_connection()
        if not conn: return False
        try:
            cursor = conn.cursor()
            
            cursor.execute("SELECT id_cliente, id_quarto FROM reservas WHERE id_reserva = %s", (res_id,))
            res = cursor.fetchone()
            
            if res:
                client_id, room_id = res
                
                
                cursor.execute("UPDATE reservas SET status = 'completed', check_out = NOW() WHERE id_reserva = %s", (res_id,))
                
                if room_id:
                    
                    cursor.execute("UPDATE quartos SET estado = 'cleaning' WHERE id_quarto = %s", (room_id,))
                
                cursor.execute("SELECT SUM(quantidade * preco_uni) FROM consumos WHERE id_reserva = %s", (res_id,))
                result_consumo = cursor.fetchone()
                valor_servicos = float(result_consumo[0]) if result_consumo and result_consumo[0] else 0.0
                
                valor_quarto = 100.00 
                valor_total = valor_quarto + valor_servicos

                
                cursor.execute("INSERT INTO faturas (id_cliente, id_reserva, valor_final, estado_pagamento) VALUES (%s, %s, %s, 'pending')", 
                               (client_id, res_id, valor_total))
            
            conn.commit()
            return True
        finally:
            close_db_connection(conn)