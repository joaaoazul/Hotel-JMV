from flask import Blueprint, render_template, request, redirect, url_for, flash
from models.reservation_model import ReservationModel
from models.room_model import RoomModel
from models.service_model import ServiceModel      
from models.consumption_model import ConsumptionModel 

res_bp = Blueprint('reservations', __name__, url_prefix='/reservations')

@res_bp.route('/')
def list_reservations():
    reservations = ReservationModel.get_all()
    rooms = RoomModel.get_all_detailed()
    services = ServiceModel.get_all()  
    return render_template('reservations/list.html', reservations=reservations, rooms=rooms, services=services)

@res_bp.route('/add_service', methods=['POST'])  
def add_service():
    res_id = request.form.get('reserva_id')
    svc_id = request.form.get('service_id')
    qty = request.form.get('quantity')
    
    if ConsumptionModel.add_service(res_id, svc_id, qty):
        flash('Serviço adicionado com sucesso.', 'success')
    else:
        flash('Erro ao adicionar serviço.', 'danger')
    return redirect(url_for('reservations.list_reservations'))


@res_bp.route('/new', methods=['GET', 'POST'])
def new_reservation():
    
    if request.method == 'POST':
        if ReservationModel.create(request.form):
            flash('Reservation created!', 'success')
            return redirect(url_for('reservations.list_reservations'))
        flash('Error.', 'danger')
    rooms = RoomModel.get_all_detailed()
    return render_template('reservations/create.html', rooms=rooms)
    
@res_bp.route('/checkin/<int:id>')
def checkin(id):
    if ReservationModel.perform_checkin(id):
        flash('Check-in confirmed.', 'success')
    return redirect(url_for('reservations.list_reservations'))

@res_bp.route('/checkout/<int:id>')
def checkout(id):
    if ReservationModel.perform_checkout(id):
        flash('Check-out complete. Invoice created.', 'info')
    return redirect(url_for('reservations.list_reservations'))
    
@res_bp.route('/update/<int:id>', methods=['POST'])
def update_reservation(id):
    if ReservationModel.update(id, request.form):
        flash('Reservation updated.', 'success')
    else:
        flash('Update failed.', 'danger')
    return redirect(url_for('reservations.list_reservations'))

@res_bp.route('/cancel/<int:id>')
def cancel_reservation(id):
    if ReservationModel.cancel(id):
        flash('Reservation cancelled.', 'warning')
    else:
        flash('Cancellation failed.', 'danger')
    return redirect(url_for('reservations.list_reservations'))