from flask import Flask
from flask_cors import CORS
from flask_sqlalchemy import SQLAlchemy
import os
from config import config

db = SQLAlchemy()

def create_app(config_name='development'):
    """Application factory"""
    app = Flask(__name__)
    
    # Load configuration
    app.config.from_object(config[config_name])
    
    # Initialize extensions
    db.init_app(app)
    CORS(app)
    
    # Create database tables
    with app.app_context():
        # Import models to register them with SQLAlchemy
        from app.models import User, Conversation, Message, Mood
        db.create_all()
        
        # Register blueprints
        from app.routes import chat, mood, health
        app.register_blueprint(chat.bp)
        app.register_blueprint(mood.bp)
        app.register_blueprint(health.bp)
    
    return app
