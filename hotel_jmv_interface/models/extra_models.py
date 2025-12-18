from database import get_db_connection, close_db_connection

class CorporateModel:
    @staticmethod
    def get_all():
        conn = get_db_connection()
        try:
            cursor = conn.cursor(dictionary=True)
            cursor.execute("SELECT * FROM contratos_corporativos")
            return cursor.fetchall()
        finally:
            close_db_connection(conn)

    @staticmethod
    def create(data):
        conn = get_db_connection()
        try:
            cursor = conn.cursor()
            query = "INSERT INTO contratos_corporativos (empresa, inicio_vigencia, fim_vigencia, desconto_padrao) VALUES (%s, %s, %s, %s)"
            cursor.execute(query, (data['empresa'], data['inicio'], data['fim'], data['desconto']))
            conn.commit()
            return True
        finally:
            close_db_connection(conn)

    @staticmethod
    def delete(id):
        conn = get_db_connection()
        try:
            cursor = conn.cursor()
            cursor.execute("DELETE FROM contratos_corporativos WHERE id_contrato = %s", (id,))
            conn.commit()
            return True
        finally:
            close_db_connection(conn)

    @staticmethod
    def update(id, data):
        conn = get_db_connection()
        try:
            cursor = conn.cursor()
            query = "UPDATE contratos_corporativos SET empresa=%s, inicio_vigencia=%s, fim_vigencia=%s, desconto_padrao=%s WHERE id_contrato=%s"
            cursor.execute(query, (data['empresa'], data['inicio'], data['fim'], data['desconto'], id))
            conn.commit()
            return True
        finally:
            close_db_connection(conn)

class ShiftModel:
    @staticmethod
    def get_all():
        conn = get_db_connection()
        try:
            cursor = conn.cursor(dictionary=True)
            cursor.execute("SELECT * FROM turnos_funcionarios WHERE ativo = 1")
            return cursor.fetchall()
        finally:
            close_db_connection(conn)

    @staticmethod
    def create(data):
        conn = get_db_connection()
        try:
            cursor = conn.cursor()
            query = "INSERT INTO turnos_funcionarios (nome_turno, hora_inicio, hora_fim, ativo) VALUES (%s, %s, %s, 1)"
            cursor.execute(query, (data['nome'], data['inicio'], data['fim']))
            conn.commit()
            return True
        finally:
            close_db_connection(conn)

    @staticmethod
    def delete(id):
        conn = get_db_connection()
        try:
            cursor = conn.cursor()
            cursor.execute("UPDATE turnos_funcionarios SET ativo = 0 WHERE id_turno = %s", (id,))
            conn.commit()
            return True
        finally:
            close_db_connection(conn)

class LoyaltyModel:
    @staticmethod
    def update(id, data):
        conn = get_db_connection()
        try:
            cursor = conn.cursor()
            query = "UPDATE programa_fidelidade SET pontos=%s, nivel=%s WHERE id_fidelidade=%s"
            cursor.execute(query, (data['pontos'], data['nivel'], id))
            conn.commit()
            return True
        finally:
            close_db_connection(conn)
    @staticmethod
    def get_all():
        conn = get_db_connection()
        try:
            cursor = conn.cursor(dictionary=True)
            query = """SELECT f.*, c.nome, c.email 
                       FROM programa_fidelidade f 
                       JOIN clientes c ON f.id_cliente = c.id_cliente 
                       WHERE f.ativo = 1"""
            cursor.execute(query)
            return cursor.fetchall()
        finally:
            close_db_connection(conn)

    @staticmethod
    def add_points(cliente_id, pontos):
        conn = get_db_connection()
        try:
            cursor = conn.cursor()
            
            cursor.execute("SELECT id_fidelidade FROM programa_fidelidade WHERE id_cliente = %s", (cliente_id,))
            exists = cursor.fetchone()
            
            if exists:
                cursor.execute("UPDATE programa_fidelidade SET pontos = pontos + %s WHERE id_cliente = %s", (pontos, cliente_id))
            else:
                cursor.execute("INSERT INTO programa_fidelidade (id_cliente, pontos, nivel, ativo) VALUES (%s, %s, 'Blue', 1)", (cliente_id, pontos))
            conn.commit()
            return True
        finally:
            close_db_connection(conn)