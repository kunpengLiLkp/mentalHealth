from flask import Blueprint, request, jsonify
from app import db
from app.models.mood import Mood
from app.models.user import User
from datetime import datetime, timedelta

bp = Blueprint('mood', __name__, url_prefix='/api/mood')

@bp.route('/log', methods=['POST'])
def log_mood():
    """Log user mood"""
    try:
        data = request.get_json()
        user_id = data.get('user_id', 1)
        emotion = data.get('emotion', 'neutral')
        intensity = data.get('intensity', 5)
        notes = data.get('notes', '')
        
        # Get or create user
        user = User.query.get(user_id)
        if not user:
            user = User(id=user_id, username=f'user_{user_id}', email=f'user_{user_id}@mental-health.com')
            db.session.add(user)
        
        # Create mood entry
        mood = Mood(user_id=user_id, emotion=emotion, intensity=intensity, notes=notes)
        db.session.add(mood)
        db.session.commit()
        
        return jsonify({
            'success': True,
            'mood': mood.to_dict(),
            'message': 'Mood logged successfully'
        }), 201
    
    except Exception as e:
        return jsonify({'success': False, 'error': str(e)}), 500

@bp.route('/history/<int:user_id>', methods=['GET'])
def get_mood_history(user_id):
    """Get mood history for a user"""
    try:
        days = request.args.get('days', 7, type=int)
        start_date = datetime.utcnow() - timedelta(days=days)
        
        moods = Mood.query.filter(
            Mood.user_id == user_id,
            Mood.created_at >= start_date
        ).order_by(Mood.created_at.desc()).all()
        
        return jsonify({
            'success': True,
            'moods': [mood.to_dict() for mood in moods]
        }), 200
    
    except Exception as e:
        return jsonify({'success': False, 'error': str(e)}), 500

@bp.route('/today/<int:user_id>', methods=['GET'])
def get_today_moods(user_id):
    """Get today's mood entries"""
    try:
        today = datetime.utcnow().date()
        moods = Mood.query.filter(
            Mood.user_id == user_id,
            db.func.date(Mood.created_at) == today
        ).order_by(Mood.created_at.desc()).all()
        
        return jsonify({
            'success': True,
            'moods': [mood.to_dict() for mood in moods]
        }), 200
    
    except Exception as e:
        return jsonify({'success': False, 'error': str(e)}), 500

@bp.route('/stats/<int:user_id>', methods=['GET'])
def get_mood_stats(user_id):
    """Get mood statistics"""
    try:
        days = request.args.get('days', 7, type=int)
        start_date = datetime.utcnow() - timedelta(days=days)
        
        moods = Mood.query.filter(
            Mood.user_id == user_id,
            Mood.created_at >= start_date
        ).all()
        
        # Calculate statistics
        emotion_counts = {}
        total_intensity = 0
        
        for mood in moods:
            emotion_counts[mood.emotion] = emotion_counts.get(mood.emotion, 0) + 1
            total_intensity += mood.intensity
        
        avg_intensity = total_intensity / len(moods) if moods else 0
        
        return jsonify({
            'success': True,
            'total_entries': len(moods),
            'average_intensity': round(avg_intensity, 2),
            'emotion_distribution': emotion_counts
        }), 200
    
    except Exception as e:
        return jsonify({'success': False, 'error': str(e)}), 500
