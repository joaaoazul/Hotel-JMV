from flask import Blueprint, render_template, request, redirect, url_for, flash
from models.incident_model import IncidentModel
from models.room_model import RoomModel

inc_bp = Blueprint('incidents', __name__, url_prefix='/incidents')

@inc_bp.route('/')
def list_incidents():
    incidents = IncidentModel.get_all()
    rooms = RoomModel.get_all_detailed() 
    return render_template('incidents/list.html', incidents=incidents, rooms=rooms)

@inc_bp.route('/add', methods=['POST'])
def add_incident():
    IncidentModel.create(request.form)
    flash('Incidente reportado.', 'warning')
    return redirect(url_for('incidents.list_incidents'))

@inc_bp.route('/resolve/<int:id>')
def resolve_incident(id):
    IncidentModel.resolve(id)
    flash('Incidente resolvido.', 'success')
    return redirect(url_for('incidents.list_incidents'))