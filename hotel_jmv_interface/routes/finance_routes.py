from flask import Blueprint, render_template, request, redirect, url_for, flash
from models.finance_model import FinanceModel

finance_bp = Blueprint('finance', __name__, url_prefix='/financial')

@finance_bp.route('/')
def dashboard():
    invoices = FinanceModel.get_invoices()
    return render_template('financial/invoices.html', invoices=invoices)

@finance_bp.route('/pay/<int:id>', methods=['POST'])
def pay_invoice(id):
    if FinanceModel.pay_invoice(id, request.form['amount'], request.form['method']):
        flash('Payment Registered.', 'success')
    return redirect(url_for('finance.dashboard'))

@finance_bp.route('/invoice/<int:id>')
def view_invoice(id):
    data = FinanceModel.get_invoice_details(id)
    if not data:
        flash('Fatura não encontrada.', 'danger')
        return redirect(url_for('finance.dashboard'))
    return render_template('financial/invoice_print.html', data=data)