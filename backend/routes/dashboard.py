from flask import Blueprint, current_app, jsonify, send_from_directory, request

dashboard_bp = Blueprint('dashboard', __name__)

@dashboard_bp.route('/dashboard')
def dashboard_index():
    return send_from_directory('../frontend/dashboard', 'dashboard.html')

@dashboard_bp.route('/dashboard/dashboard.css')
def dashboard_css():
    return send_from_directory('../frontend/dashboard', 'dashboard.css')