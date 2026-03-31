from flask import Blueprint, jsonify

bp = Blueprint('health', __name__, url_prefix='/api')

@bp.route('/health', methods=['GET'])
def health_check():
    """Health check endpoint"""
    return jsonify({
        'success': True,
        'status': 'healthy',
        'message': 'Mental Health AI Chatbot API is running'
    }), 200

@bp.route('/info', methods=['GET'])
def app_info():
    """Get app information"""
    return jsonify({
        'success': True,
        'app': 'Mental Health AI Chatbot',
        'version': '1.0.0',
        'description': 'An AI-powered chatbot for mental health support'
    }), 200
