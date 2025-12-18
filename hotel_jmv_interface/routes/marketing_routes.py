from flask import Blueprint, render_template, request, redirect, url_for, flash
from models.marketing_model import MarketingModel

mkt_bp = Blueprint('marketing', __name__, url_prefix='/marketing')

@mkt_bp.route('/')
def list_campaigns():
    campaigns = MarketingModel.get_all()
    return render_template('marketing/list.html', campaigns=campaigns)

@mkt_bp.route('/add', methods=['POST'])
def add_campaign():
    MarketingModel.create(request.form)
    flash('Campanha criada.', 'success')
    return redirect(url_for('marketing.list_campaigns'))

@mkt_bp.route('/delete/<int:id>')
def delete_campaign(id):
    MarketingModel.delete(id)
    flash('Campanha removida.', 'warning')
    return redirect(url_for('marketing.list_campaigns'))