from flask import Blueprint, render_template, request, redirect, url_for, flash
from models.service_model import ServiceModel

service_bp = Blueprint('services', __name__, url_prefix='/services')

@service_bp.route('/')
def list_services():
    services = ServiceModel.get_all()
    return render_template('services/list.html', services=services)

@service_bp.route('/add', methods=['POST'])
def add_service():
    if ServiceModel.create(request.form):
        flash('Service added.', 'success')
    else:
        flash('Error adding service.', 'danger')
    return redirect(url_for('services.list_services'))

@service_bp.route('/update/<int:id>', methods=['POST'])
def update_service(id):
    if ServiceModel.update(id, request.form):
        flash('Service updated.', 'success')
    else:
        flash('Error updating service.', 'danger')
    return redirect(url_for('services.list_services'))

@service_bp.route('/delete/<int:id>')
def delete_service(id):
    if ServiceModel.delete(id):
        flash('Service deleted.', 'warning')
    return redirect(url_for('services.list_services'))
