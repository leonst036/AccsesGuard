import os
from flask import Flask, send_from_directory, jsonify
from routes.login import login_bp
from routes.dashboard import dashboard_bp
from auth.reqAuth import reqAuth_bp, public
import dotenv

dotenv.load_dotenv()

app = Flask(__name__)


# Register routes from other files
app.register_blueprint(login_bp)
app.register_blueprint(dashboard_bp)
app.register_blueprint(reqAuth_bp)



@app.route('/')
def home():
    return send_from_directory('../frontend/index', 'index.html')

@app.route('/health')
def health():
    return jsonify({'status': 'ok'})

@app.route('/global/css/global.css')
@public
def send_global_css():
    return send_from_directory('../frontend/global/css', 'global.css')

@app.route('/global/js/checkLogin.js')
@public
def send_check_login_js():
    return send_from_directory('../frontend/global/js', 'checkLogin.js')

if __name__ == '__main__':
    app.run(debug=True, host=os.getenv("bind_ip"))  # TODO: Change this in production