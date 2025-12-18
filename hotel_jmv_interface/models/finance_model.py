from database import get_db_connection, close_db_connection

class FinanceModel:
    @staticmethod
    def get_invoices():
        conn = get_db_connection()
        if not conn: return []
        try:
            cursor = conn.cursor(dictionary=True)
            query = """
                SELECT f.id_fatura, f.data_emissao, f.valor_final, f.estado_pagamento,
                       c.nome AS client_name
                FROM faturas f
                JOIN clientes c ON f.id_cliente = c.id_cliente
                ORDER BY f.id_fatura DESC
            """
            cursor.execute(query)
            return cursor.fetchall()
        finally:
            close_db_connection(conn)

    @staticmethod
    def pay_invoice(invoice_id, amount, method):
        conn = get_db_connection()
        if not conn: return False
        try:
            cursor = conn.cursor()
            cursor.execute("INSERT INTO pagamentos (id_fatura, valor_pag, metodo) VALUES (%s, %s, %s)", 
                           (invoice_id, amount, method))
            cursor.execute("UPDATE faturas SET estado_pagamento = 'pago' WHERE id_fatura = %s", (invoice_id,))
            conn.commit()
            return True
        finally:
            close_db_connection(conn)

    @staticmethod
    def get_invoice_details(invoice_id):
        conn = get_db_connection()
        try:
            cursor = conn.cursor(dictionary=True)
            
            
            query_head = """
                SELECT f.*, c.nome, c.nif, c.email, c.telemovel, 
                       r.data_entrada, r.data_saida, q.numero as quarto
                FROM faturas f
                JOIN clientes c ON f.id_cliente = c.id_cliente
                LEFT JOIN reservas r ON f.id_reserva = r.id_reserva
                LEFT JOIN quartos q ON r.id_quarto = q.id_quarto
                WHERE f.id_fatura = %s
            """
            cursor.execute(query_head, (invoice_id,))
            invoice = cursor.fetchone()
            
            if not invoice: return None

            
            query_items = """
                SELECT s.nome_servico, c.quantidade, c.preco_uni, (c.quantidade * c.preco_uni) as total
                FROM consumos c
                JOIN servicos s ON c.id_servico = s.id_servico
                WHERE c.id_reserva = %s
            """
            cursor.execute(query_items, (invoice['id_reserva'],))
            items = cursor.fetchall()
            
            return {'invoice': invoice, 'items': items}
        finally:
            close_db_connection(conn)