from flask import Blueprint,  jsonify, send_from_directory

login_bp = Blueprint('login', __name__)

@login_bp.route('/login')
def login_page():
    return send_from_directory('../frontend/login', 'login.html')

@login_bp.route('/login/login.css')
def login_page_css():
    return send_from_directory('../frontend/login', 'login.css')

@login_bp.route('/login/login.js')
def login_page_js():
    return (send_from_directory('../frontend/login', 'login.js'))

@login_bp.route('/api/auth/login')
def login():  # TODO: Implement acctual login logic!!
    username = 'admin'
    password = '123'
    return jsonify({
        "username": username,
        "password": password
    }), 200