from flask import Blueprint, render_template, request, redirect, url_for, flash
from models.admin_model import AdminModel

admin_bp = Blueprint('admin', __name__, url_prefix='/admin')

@admin_bp.route('/staff')
def list_staff():
    employees = AdminModel.get_all_staff()
    return render_template('admin/staff.html', employees=employees)

@admin_bp.route('/staff/add', methods=['POST'])
def add_staff():
    if AdminModel.add_staff(request.form):
        flash('Staff added.', 'success')
    return redirect(url_for('admin.list_staff'))

@admin_bp.route('/staff/delete/<int:id>')
def delete_staff(id):
    AdminModel.delete_staff(id)
    return redirect(url_for('admin.list_staff'))
