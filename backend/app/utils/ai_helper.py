import os
from openai import OpenAI

# 使用 DeepSeek API (OpenAI 兼容)
api_key = os.getenv('DEEPSEEK_API_KEY')
if not api_key or api_key.startswith('your_') or api_key == 'your_deepseek_api_key_here':
    api_key = None

try:
    client = OpenAI(
        api_key=api_key,
        base_url="https://api.deepseek.com"
    ) if api_key else None
except Exception as e:
    print(f"Warning: Failed to initialize DeepSeek client: {e}")
    client = None

SYSTEM_PROMPT = """你是一个富有同情心的心理健康支持助手。你的角色是：
1. 认真倾听用户的问题和顾虑
2. 提供同情和支持性的回应
3. 提供心理健康建议和应对策略
4. 在需要时建议用户寻求专业心理咨询
5. 保持会话温暖、非评判性和支持性

重要提示：你不是持证心理咨询师，不能诊断精神健康状况。如果用户表达自杀意念或严重心理健康危机，请强烈建议他们立即寻求专业帮助。

请用户的语言（中文或其他）进行回应。"""

def get_ai_response(user_message, conversation_history=None):
    """
    Get response from DeepSeek API
    
    Args:
        user_message: The user's message
        conversation_history: Previous messages for context (list of dicts with 'role' and 'content')
    
    Returns:
        Assistant's response text
    """
    if not client:
        return "I'm unable to respond at the moment because the AI service is not properly configured. Please set your DEEPSEEK_API_KEY in the .env file."
    
    try:
        messages = [
            {"role": "system", "content": SYSTEM_PROMPT}
        ]
        
        # Add conversation history
        if conversation_history:
            messages.extend(conversation_history)
        
        # Add current user message
        messages.append({"role": "user", "content": user_message})
        
        response = client.chat.completions.create(
            model="deepseek-chat",
            messages=messages,
            temperature=0.7,
            max_tokens=500
        )
        
        return response.choices[0].message.content
    
    except Exception as e:
        return f"Sorry, I encountered an error: {str(e)}"

def analyze_emotion(user_message):
    """
    Analyze the emotion in user's message
    
    Args:
        user_message: The user's message
    
    Returns:
        Dictionary with emotion and intensity
    """
    if not client:
        return {"emotion": "neutral", "intensity": 5}
    
    try:
        response = client.chat.completions.create(
            model="deepseek-chat",
            messages=[
                {
                    "role": "system",
                    "content": "你是一个情感分析专家。分析以下用户消息的主要情感。以JSON格式回应，包含'emotion'（情感类型）和'intensity'（强度1-10）字段。"
                },
                {"role": "user", "content": user_message}
            ],
            temperature=0.3,
            max_tokens=100
        )
        
        # Parse the response
        import json
        content = response.choices[0].message.content
        analysis = json.loads(content)
        return analysis
    
    except Exception as e:
        return {"emotion": "neutral", "intensity": 5}
