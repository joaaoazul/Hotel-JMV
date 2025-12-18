from flask import Blueprint, render_template
from models.room_model import RoomModel
from database import get_db_connection, close_db_connection

main_bp = Blueprint('main', __name__)

@main_bp.route('/')
def dashboard():
    
    stats = RoomModel.get_summary()
    
    
    conn = get_db_connection()
    db_status = False
    recent_reservations = []
    pending_invoices = []
    
    if conn:
        db_status = True
        cursor = conn.cursor(dictionary=True)
        
        
        cursor.execute("""
            SELECT r.id_reserva, c.nome, r.data_entrada, r.status 
            FROM reservas r 
            JOIN clientes c ON r.id_cliente = c.id_cliente 
            ORDER BY r.id_reserva DESC LIMIT 5
        """)
        recent_reservations = cursor.fetchall()
        
        
        cursor.execute("""
            SELECT f.id_fatura, c.nome, f.valor_final 
            FROM faturas f 
            JOIN clientes c ON f.id_cliente = c.id_cliente 
            WHERE f.estado_pagamento != 'pago' 
            ORDER BY f.data_emissao DESC LIMIT 5
        """)
        pending_invoices = cursor.fetchall()
        
        conn.close()
        
    return render_template('index.html', stats=stats, db_status=db_status, 
                           reservations=recent_reservations, invoices=pending_invoices)