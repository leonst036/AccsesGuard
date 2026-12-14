import os
from flask import Flask, send_from_directory, jsonify, request, g
from routes.login import login_bp
from routes.dashboard import dashboard_bp
import jwt

app = Flask(__name__)

def public(func):
    func._is_public = True
    return func

# Register routes from other files
app.register_blueprint(login_bp)
app.register_blueprint(dashboard_bp)

# Check every request for jwt key
@app.before_request
def check_auth():
    # allow preflight for browser
    if request.method == 'OPTIONS':
        return

    # check if route contains @public parm and allow connection
    if request.endpoint:
        view_func = app.view_functions.get(request.endpoint)
        if view_func and getattr(view_func, "_is_public", False):
            return # skip auth

    # read the jwt token from header
    auth_header = request.headers.get("Authorization", "")
    if not auth_header.startswith("Bearer "):
        return 401

    token = auth_header.split(" ", 1)[1]

    try:
        # decode token
        payload = jwt.decode(token, os.getenv("JWT_SECRET_KEY"))
        g.user = payload
    except jwt.ExpiredSignatureError:
        return jsonify({'error': 'Signature expired. Please log in again.'}), 401
    except jwt.InvalidTokenError:
        return jsonify({'error': 'Invalid token. Please log in again.'}), 401


@app.route('/')
def home():
    return send_from_directory('../frontend/index', 'index.html')

@app.route('/health')
def health():
    return jsonify({'status': 'ok'})

@app.route('/global/css/global.css')
def send_global_css():
    return send_from_directory('../frontend/global/css', 'global.css')

@app.route('/global/js/checkLogin.js')
def send_checkLogin_js():
    return send_from_directory('../frontend/global/js', 'checkLogin.js')

if __name__ == '__main__':
    app.run(debug=True)  # TODO: Change this in production