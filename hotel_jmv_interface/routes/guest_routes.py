from flask import Blueprint, render_template, request, redirect, url_for, flash
from models.guest_model import GuestModel

guest_bp = Blueprint('guests', __name__, url_prefix='/guests')

@guest_bp.route('/')
def list_guests():
    guests = GuestModel.get_all()
    return render_template('guests/list.html', guests=guests)

@guest_bp.route('/add', methods=['POST'])
def add_guest():
    if GuestModel.create(request.form):
        flash('Guest added.', 'success')
    else:
        flash('Error.', 'danger')
    return redirect(url_for('guests.list_guests'))

@guest_bp.route('/update/<int:id>', methods=['POST'])
def update_guest(id):
    if GuestModel.update(id, request.form):
        flash('Guest profile updated.', 'success')
    else:
        flash('Error updating guest.', 'danger')
    return redirect(url_for('guests.list_guests'))

@guest_bp.route('/delete/<int:id>')
def delete_guest(id):
    GuestModel.delete(id)
    flash('Guest deleted.', 'warning')
    return redirect(url_for('guests.list_guests'))
