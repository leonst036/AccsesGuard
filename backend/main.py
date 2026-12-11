from flask import Flask, send_from_directory, jsonify

app = Flask(__name__)
@app.route('/')
def home():
    return send_from_directory('../frontend/index', 'index.html')

@app.route('/global/css/global.css')
def send_global_css():
    return send_from_directory('../frontend/global/css', 'global.css')

@app.route('/global/js/checkLogin.js')
def send_checkLogin_js():
    return send_from_directory('../frontend/global/js', 'checkLogin.js')

@app.route('/api/auth/login', methods=['POST'])
def login():    # TODO: Implement acctual login logic!!
    username = 'admin'
    password = '123'
    return jsonify({
        "username": username,
        "password": password
    }), 200

if __name__ == '__main__':
    app.run(debug=True) # TODO: Change this in production