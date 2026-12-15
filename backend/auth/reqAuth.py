import dotenv
import os
from utils.redirect import redirect
import jwt
from flask import Blueprint, current_app, g, jsonify, request

dotenv.load_dotenv()

base_url = os.getenv('BASE_URL')

reqAuth_bp = Blueprint('reqAuth', __name__)


def get_auth_token():
    auth_header = request.headers.get("Authorization", "")
    scheme, _, token = auth_header.partition(" ")
    if scheme.lower() == "bearer" and token:
        return token
    return request.cookies.get("token")


def public(func):
    func._is_public = True
    return func

# Check every request for jwt key
@reqAuth_bp.before_app_request
def check_auth():
    # allow preflight for browser
    if request.method == 'OPTIONS':
        return

    # check if route contains @public parm and allow connection
    if request.endpoint:
        view_func = current_app.view_functions.get(request.endpoint)
        if view_func and getattr(view_func, "_is_public", False):
            return # skip auth

    token = get_auth_token()
    if not token:
        return redirect(base_url, '/login'), 401

    try:
        # decode token
        payload = jwt.decode(
            token,
            os.getenv("JWT_SECRET_KEY"),
            algorithms=['HS256'],
            options={'require': ['exp', 'sub']}
        )
        g.user = payload
    except jwt.ExpiredSignatureError:
        return jsonify({'error': 'Signature expired. Please log in again.'}), 401
    except jwt.InvalidTokenError:
        return jsonify({'error': 'Invalid token. Please log in again.'}), 401