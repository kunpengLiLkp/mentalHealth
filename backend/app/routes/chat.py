from flask import Blueprint, request, jsonify
from app import db
from app.models.conversation import Conversation, Message
from app.models.user import User
from app.utils.ai_helper import get_ai_response
from datetime import datetime

bp = Blueprint('chat', __name__, url_prefix='/api/chat')

@bp.route('/start', methods=['POST'])
def start_conversation():
    """Start a new conversation"""
    try:
        data = request.get_json()
        user_id = data.get('user_id', 1)
        title = data.get('title', 'New Conversation')
        
        # Get or create user
        user = User.query.get(user_id)
        if not user:
            user = User(id=user_id, username=f'user_{user_id}', email=f'user_{user_id}@mental-health.com')
            db.session.add(user)
        
        # Create new conversation
        conversation = Conversation(user_id=user_id, title=title)
        db.session.add(conversation)
        db.session.commit()
        
        return jsonify({
            'success': True,
            'conversation_id': conversation.id,
            'message': 'Conversation started'
        }), 201
    
    except Exception as e:
        return jsonify({'success': False, 'error': str(e)}), 500

@bp.route('/message', methods=['POST'])
def send_message():
    """Send a message and get AI response"""
    try:
        data = request.get_json()
        conversation_id = data.get('conversation_id')
        user_message = data.get('message')
        
        if not conversation_id or not user_message:
            return jsonify({'success': False, 'error': 'Missing required fields'}), 400
        
        # Get conversation
        conversation = Conversation.query.get(conversation_id)
        if not conversation:
            return jsonify({'success': False, 'error': 'Conversation not found'}), 404
        
        # Save user message
        user_msg = Message(conversation_id=conversation_id, role='user', content=user_message)
        db.session.add(user_msg)
        db.session.commit()
        
        # Get conversation history (last 10 messages)
        history = Message.query.filter_by(conversation_id=conversation_id).order_by(
            Message.created_at.desc()
        ).limit(10).all()
        
        # Prepare message history for AI
        conversation_history = [
            {'role': msg.role, 'content': msg.content}
            for msg in reversed(history[:-1])  # Exclude the current message
        ]
        
        # Get AI response
        ai_response = get_ai_response(user_message, conversation_history)
        
        # Save AI response
        ai_msg = Message(conversation_id=conversation_id, role='assistant', content=ai_response)
        db.session.add(ai_msg)
        db.session.commit()
        
        # Update conversation timestamp
        conversation.updated_at = datetime.utcnow()
        db.session.commit()
        
        return jsonify({
            'success': True,
            'user_message': {
                'id': user_msg.id,
                'role': 'user',
                'content': user_message,
                'created_at': user_msg.created_at.isoformat()
            },
            'ai_response': {
                'id': ai_msg.id,
                'role': 'assistant',
                'content': ai_response,
                'created_at': ai_msg.created_at.isoformat()
            }
        }), 200
    
    except Exception as e:
        return jsonify({'success': False, 'error': str(e)}), 500

@bp.route('/history/<int:conversation_id>', methods=['GET'])
def get_conversation_history(conversation_id):
    """Get conversation history"""
    try:
        conversation = Conversation.query.get(conversation_id)
        if not conversation:
            return jsonify({'success': False, 'error': 'Conversation not found'}), 404
        
        messages = Message.query.filter_by(conversation_id=conversation_id).order_by(
            Message.created_at.asc()
        ).all()
        
        return jsonify({
            'success': True,
            'conversation': conversation.to_dict(),
            'messages': [msg.to_dict() for msg in messages]
        }), 200
    
    except Exception as e:
        return jsonify({'success': False, 'error': str(e)}), 500

@bp.route('/conversations/<int:user_id>', methods=['GET'])
def get_user_conversations(user_id):
    """Get all conversations for a user"""
    try:
        conversations = Conversation.query.filter_by(user_id=user_id).order_by(
            Conversation.updated_at.desc()
        ).all()
        
        return jsonify({
            'success': True,
            'conversations': [conv.to_dict() for conv in conversations]
        }), 200
    
    except Exception as e:
        return jsonify({'success': False, 'error': str(e)}), 500
