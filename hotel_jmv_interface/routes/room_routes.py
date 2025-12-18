from flask import Blueprint, render_template, request, redirect, url_for, flash
from models.room_model import RoomModel

room_bp = Blueprint('rooms', __name__, url_prefix='/rooms')

@room_bp.route('/')
def list_rooms():
    rooms = RoomModel.get_all_detailed()
    types = RoomModel.get_types()
    return render_template('rooms/list.html', rooms=rooms, types=types)

@room_bp.route('/add', methods=['POST'])
def add_room():
    if RoomModel.create(request.form):
        flash('Room added.', 'success')
    else:
        flash('Error.', 'danger')
    return redirect(url_for('rooms.list_rooms'))

@room_bp.route('/update/<int:id>', methods=['POST'])
def update_room(id):
    if RoomModel.update(id, request.form):
        flash('Room details updated.', 'success')
    else:
        flash('Error updating room.', 'danger')
    return redirect(url_for('rooms.list_rooms'))

@room_bp.route('/delete/<int:id>')
def delete_room(id):
    RoomModel.delete(id)
    flash('Room removed.', 'warning')
    return redirect(url_for('rooms.list_rooms'))
