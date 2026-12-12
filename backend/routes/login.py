import os
from datetime import datetime, timezone
from flask import Blueprint, jsonify, send_from_directory, request
import database.DatabaseManager
import jwt
import dotenv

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

@login_bp.route('/api/auth/login', methods=['POST'])
def login():
    username = request.args.get('username')
    password = request.args.get('password')
    try:
        # Create DB connection
        db_manager = database.DatabaseManager.DatabaseManager()
        db_manager.connect()
    except Exception as error:
        print(f"Error: {error}")
        return jsonify({'error': str(error)}), 401

    # Create jwt token
    dotenv.load_dotenv()
    payload = {
        'username': username,
        'password': password,
        'created_at': datetime.now(timezone.utc).isoformat()
    }

    secret_key = os.getenv('SECRET_KEY')
    if secret_key is None:
        secret_key = "ChangeME!!!!!!!!!!!!"
        print("No Secret Key Found in .env . CHANGE IT IMMEDIATELY!!!!")
        print("No Secret Key Found in .env . CHANGE IT IMMEDIATELY!!!!")
        print("No Secret Key Found in .env . CHANGE IT IMMEDIATELY!!!!")
        print("No Secret Key Found in .env . CHANGE IT IMMEDIATELY!!!!")

    token = jwt.encode(payload, secret_key, algorithm='HS256')

    return jsonify({'token': token}), 200