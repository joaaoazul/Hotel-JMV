from flask import Blueprint, render_template, request, redirect, url_for, flash
from models.supplier_model import SupplierModel

supplier_bp = Blueprint('suppliers', __name__, url_prefix='/suppliers')

@supplier_bp.route('/')
def list_suppliers():
    suppliers = SupplierModel.get_all()
    return render_template('suppliers/list.html', suppliers=suppliers)

@supplier_bp.route('/add', methods=['POST'])
def add_supplier():
    if SupplierModel.create(request.form):
        flash('Fornecedor adicionado.', 'success')
    else:
        flash('Erro ao adicionar.', 'danger')
    return redirect(url_for('suppliers.list_suppliers'))

@supplier_bp.route('/delete/<int:id>')
def delete_supplier(id):
    SupplierModel.delete(id)
    flash('Fornecedor removido.', 'warning')
    return redirect(url_for('suppliers.list_suppliers'))

@supplier_bp.route('/update/<int:id>', methods=['POST'])
def update_supplier(id):
    if SupplierModel.update(id, request.form):
        flash('Fornecedor atualizado.', 'success')
    else:
        flash('Erro ao atualizar.', 'danger')
    return redirect(url_for('suppliers.list_suppliers'))