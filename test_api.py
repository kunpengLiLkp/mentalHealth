#!/usr/bin/env python
import os
import sys
sys.path.insert(0, r'C:\Users\li\Desktop\mentalHealth\backend')

from dotenv import load_dotenv
from openai import OpenAI

# 加载.env文件
load_dotenv(r'C:\Users\li\Desktop\mentalHealth\backend\.env')

api_key = os.getenv('DEEPSEEK_API_KEY')
print(f'API Key 存在: {bool(api_key)}')
print(f'API Key (前20字): {api_key[:20] if api_key else "None"}')

try:
    client = OpenAI(api_key=api_key, base_url='https://api.deepseek.com')
    print('✓ 客户端初始化成功')
    
    response = client.chat.completions.create(
        model='deepseek-chat',
        messages=[{'role': 'user', 'content': '你好，请说句话'}],
        max_tokens=100
    )
    print('✓ API 调用成功')
    print(f'回复: {response.choices[0].message.content}')
except Exception as e:
    print(f'✗ API 调用失败: {type(e).__name__}')
    print(f'错误信息: {str(e)[:200]}')
