import os
from datetime import datetime, timedelta, timezone
from flask import Blueprint, current_app, jsonify, make_response, send_from_directory, request
import database.DatabaseManager
import jwt
import dotenv
import bcrypt
from auth.reqAuth import get_auth_token, public

login_bp = Blueprint('login', __name__)


def _jwt_secret():
    dotenv.load_dotenv()
    return os.getenv('JWT_SECRET_KEY')


@login_bp.route('/login')
@public
def login_page():
    return send_from_directory('../frontend/login', 'login.html')

@login_bp.route('/login/login.css')
@public
def login_page_css():
    return send_from_directory('../frontend/login', 'login.css')

@login_bp.route('/login/login.js')
@public
def login_page_js():
    return (send_from_directory('../frontend/login', 'login.js'))

@login_bp.route('/api/auth/login', methods=['POST'])
@public
def login():
    data = request.get_json(silent=True)
    if not isinstance(data, dict):
        return jsonify({'error': 'A JSON object is required'}), 400

    email = data.get('email', data.get('username'))
    password = data.get('password')
    if not isinstance(email, str) or not isinstance(password, str):
        return jsonify({'error': 'Email and password are required'}), 400

    email = email.strip().lower()
    password_bytes = password.encode('utf-8')
    if not email or len(email) > 254 or not password_bytes or len(password_bytes) > 72:
        return jsonify({'error': 'Invalid email or password'}), 400

    secret_key = _jwt_secret()
    if not secret_key:
        current_app.logger.error('JWT_SECRET_KEY is not configured')
        return jsonify({'error': 'Authentication is not configured'}), 500

    db_manager = database.DatabaseManager.DatabaseManager()
    try:
        db_manager.connect()
        user = db_manager.find_user_by_email(email)
    except Exception:
        current_app.logger.exception('Unable to look up login account')
        return jsonify({'error': 'Authentication service is unavailable'}), 503
    finally:
        db_manager.close()

    if not user or not isinstance(user.get('password_hash'), str):
        return jsonify({'error': 'Invalid email or password'}), 401

    try:
        password_matches = bcrypt.checkpw(
            password_bytes,
            user['password_hash'].encode('utf-8')
        )
    except (ValueError, TypeError):
        current_app.logger.error('Stored password hash is invalid for a login account')
        return jsonify({'error': 'Invalid email or password'}), 401

    if not password_matches:
        return jsonify({'error': 'Invalid email or password'}), 401

    now = datetime.now(timezone.utc)
    token = jwt.encode({
        'sub': email,
        'iat': now,
        'exp': now + timedelta(hours=1),
    }, secret_key, algorithm='HS256')
    response = make_response(jsonify({'token': token}), 200)
    response.set_cookie(
        'token',
        token,
        max_age=3600,
        httponly=True,
        secure=request.is_secure,
        samesite='Lax',
        path='/'
    )
    return response


@login_bp.route('/api/auth/me', methods=['GET'])
@public
def current_user():
    token = get_auth_token()
    secret_key = _jwt_secret()
    if not secret_key:
        current_app.logger.error('JWT_SECRET_KEY is not configured')
        return jsonify({'error': 'Authentication is not configured'}), 500
    if not token:
        return jsonify({'error': 'Authentication required'}), 401

    try:
        payload = jwt.decode(
            token,
            secret_key,
            algorithms=['HS256'],
            options={'require': ['exp', 'sub']}
        )
    except jwt.InvalidTokenError:
        return jsonify({'error': 'Authentication required'}), 401

    return jsonify({'email': payload['sub']}), 200
