#!/usr/bin/env python
import requests
import sys

try:
    print('1. 创建新对话...', flush=True)
    resp = requests.post('http://localhost:5000/api/chat/start', json={'user_id': 3, 'title': 'Test Chat'})
    conv_id = resp.json()['conversation_id']
    print(f'✓ 新建对话ID: {conv_id}', flush=True)

    # 发送消息
    print('2. 发送消息到AI...', flush=True)
    resp = requests.post('http://localhost:5000/api/chat/message', json={
        'conversation_id': conv_id, 
        'message': '我最近感到很焦虑，不知道该怎么办'
    }, timeout=30)
    data = resp.json()
    print(f'✓ 状态码: {resp.status_code}', flush=True)
    print(f'✓ AI回复: {data["ai_response"]["content"]}', flush=True)
except Exception as e:
    print(f'✗ 错误: {type(e).__name__}: {str(e)}', flush=True)
    sys.exit(1)
