from flask import Blueprint, render_template, request, redirect, url_for, flash
from models.event_model import EventModel

event_bp = Blueprint('events', __name__, url_prefix='/events')

@event_bp.route('/')
def list_events():
    events = EventModel.get_all()
    return render_template('events/list.html', events=events)

@event_bp.route('/add', methods=['POST'])
def add_event():
    EventModel.create(request.form)
    return redirect(url_for('events.list_events'))

@event_bp.route('/delete/<int:id>')
def delete_event(id):
    EventModel.delete(id)
    return redirect(url_for('events.list_events'))

@event_bp.route('/update/<int:id>', methods=['POST'])
def update_event(id):
    EventModel.update(id, request.form)
    flash('Evento atualizado.', 'success')
    return redirect(url_for('events.list_events'))