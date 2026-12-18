from flask import Blueprint, jsonify

health_bp = Blueprint('health', __name__)

# Global system health route e. g. for docker health check
@health_bp.route('/health')
def health():
    return jsonify({'status': 'ok'})

@health_bp.route('/api/health/<service>')
def health_service(service):
    return