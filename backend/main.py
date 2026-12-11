from flask import Flask, send_from_directory
from routes.login import login_bp

app = Flask(__name__)

# Register routes from other files
app.register_blueprint(login_bp)

@app.route('/')
def home():
    return send_from_directory('../frontend/index', 'index.html')

@app.route('/global/css/global.css')
def send_global_css():
    return send_from_directory('../frontend/global/css', 'global.css')

@app.route('/global/js/checkLogin.js')
def send_checkLogin_js():
    return send_from_directory('../frontend/global/js', 'checkLogin.js')

if __name__ == '__main__':
    app.run(debug=True)  # TODO: Change this in production