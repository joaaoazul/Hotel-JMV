from flask import Blueprint, render_template, request, redirect, url_for, flash
from models.extra_models import CorporateModel, ShiftModel, LoyaltyModel
from models.guest_model import GuestModel

extra_bp = Blueprint('extra', __name__)


@extra_bp.route('/corporate')
def list_corporate():
    contracts = CorporateModel.get_all()
    return render_template('extra/corporate.html', contracts=contracts)

@extra_bp.route('/corporate/add', methods=['POST'])
def add_corporate():
    CorporateModel.create(request.form)
    return redirect(url_for('extra.list_corporate'))

@extra_bp.route('/corporate/delete/<int:id>')
def delete_corporate(id):
    CorporateModel.delete(id)
    return redirect(url_for('extra.list_corporate'))


@extra_bp.route('/shifts')
def list_shifts():
    shifts = ShiftModel.get_all()
    return render_template('extra/shifts.html', shifts=shifts)

@extra_bp.route('/shifts/add', methods=['POST'])
def add_shift():
    ShiftModel.create(request.form)
    return redirect(url_for('extra.list_shifts'))

@extra_bp.route('/shifts/delete/<int:id>')
def delete_shift(id):
    ShiftModel.delete(id)
    return redirect(url_for('extra.list_shifts'))

@extra_bp.route('/loyalty')
def list_loyalty():
    programs = LoyaltyModel.get_all()
    guests = GuestModel.get_all() 
    return render_template('extra/loyalty.html', programs=programs, guests=guests)

@extra_bp.route('/loyalty/add_points', methods=['POST'])
def add_points():
    LoyaltyModel.add_points(request.form['guest_id'], request.form['points'])
    flash('Pontos adicionados!', 'success')
    return redirect(url_for('extra.list_loyalty'))

@extra_bp.route('/corporate/update/<int:id>', methods=['POST'])
def update_corporate(id):
    CorporateModel.update(id, request.form)
    flash('Contrato atualizado.', 'success')
    return redirect(url_for('extra.list_corporate'))

@extra_bp.route('/loyalty/update/<int:id>', methods=['POST'])
def update_loyalty(id):
    LoyaltyModel.update(id, request.form)
    flash('Dados de fidelidade atualizados.', 'success')
    return redirect(url_for('extra.list_loyalty'))