from app import db
from datetime import datetime

class Mood(db.Model):
    """Mood tracking model"""
    __tablename__ = 'moods'
    
    id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.Integer, db.ForeignKey('users.id'), nullable=False)
    emotion = db.Column(db.String(50), nullable=False)  # happy, sad, anxious, angry, calm, etc.
    intensity = db.Column(db.Integer, nullable=False)  # 1-10
    notes = db.Column(db.Text)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    
    def to_dict(self):
        return {
            'id': self.id,
            'user_id': self.user_id,
            'emotion': self.emotion,
            'intensity': self.intensity,
            'notes': self.notes,
            'created_at': self.created_at.isoformat()
        }
