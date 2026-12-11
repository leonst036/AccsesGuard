from flask import Blueprint,  jsonify

login_bp = Blueprint('login', __name__)

@login_bp.route('/api/auth/login')
def login():
    def login():  # TODO: Implement acctual login logic!!
        username = 'admin'
        password = '123'
        return jsonify({
            "username": username,
            "password": password
        }), 200