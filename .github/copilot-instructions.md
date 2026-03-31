# 心理健康AI聊天机器人 - 开发指南

## 项目概述

MindCare是一个完整的心理健康AI支持系统，包含Python Flask后端、SQLite数据库和HTML/CSS/JavaScript前端。项目实现了以下核心功能：
- AI驱动的心理健康聊天
- 情绪追踪和分析
- 对话历史管理
- 用户数据持久化

## 启动步骤

### 1. 后端启动 (Python Flask)

1. 打开终端，进入backend目录
2. 创建虚拟环境（可选但推荐）：
   ```bash
   python -m venv venv
   # Windows
   venv\Scripts\activate
   # Mac/Linux
   source venv/bin/activate
   ```

3. 安装依赖：
   ```bash
   pip install -r requirements.txt
   ```

4. 配置环境变量：
   - 复制 `.env.example` 为 `.env`
   - 编辑 `.env` 文件，填入DeepSeek API密钥：
     ```
     DEEPSEEK_API_KEY=sk-your-actual-api-key
     ```

5. 启动后端服务：
   ```bash
   python run.py
   ```
   - 服务将在 `http://localhost:5000` 运行
   - 自动创建SQLite数据库 `mental_health.db`

### 2. 前端启动 (HTML/CSS/JavaScript)

1. 打开新的终端窗口
2. 进入frontend目录：
   ```bash
   cd frontend
   ```

3. 启动HTTP服务器：
   ```bash
   # Python 3
   python -m http.server 8000
   
   # 或使用其他服务器
   # Node.js: npx http-server
   # Ruby: ruby -run -ehttpd . -p8000
   ```

4. 打开浏览器访问：
   ```
   http://localhost:8000
   ```

## 核心功能模块

### 后端模块

#### 数据模型 (`backend/app/models/`)
- **User**: 用户信息管理
- **Conversation**: 对话管理
- **Message**: 消息记录
- **Mood**: 心情日志

#### API路由 (`backend/app/routes/`)
- **chat.py**: 聊天管理（启动、发送消息、历史查询）
- **mood.py**: 心情记录和统计
- **health.py**: 应用健康检查

#### 工具函数 (`backend/app/utils/`)
- **ai_helper.py**: DeepSeek API集成、情感分析

### 前端模块

#### HTML结构 (`frontend/index.html`)
- 主聊天界面
- 对话历史侧栏
- 心情记录面板
- 统计数据展示
- 响应式布局

#### 样式 (`frontend/styles.css`)
- 现代化UI设计
- CSS变量主题系统
- 响应式媒体查询
- 平滑动画和过渡

#### 交互逻辑 (`frontend/script.js`)
- 消息发送和接收
- API通信管理
- DOM操作和事件处理
- 实时UI更新

## 开发工作流

### 修改AI行为

编辑 `backend/app/utils/ai_helper.py` 中的 `SYSTEM_PROMPT` 变量：

```python
SYSTEM_PROMPT = """你是一个富有同情心的心理健康支持助手...
# 修改这里的提示词来改变AI的性格和回应方式
"""
```

### 添加新的API端点

1. 在 `backend/app/routes/` 创建新文件或编辑现有文件
2. 定义Flask路由和处理函数
3. 在 `backend/app/__init__.py` 中注册Blueprint

示例：
```python
@bp.route('/new-endpoint', methods=['POST'])
def new_endpoint():
    data = request.get_json()
    # 处理逻辑
    return jsonify({'success': True})
```

### 修改数据库模型

1. 编辑 `backend/app/models/` 中的模型文件
2. 重新运行后端，SQLAlchemy会自动创建/更新表
3. 对于生产环境，应使用数据库迁移工具（Flask-Migrate）

### 自定义前端样式

修改 `frontend/styles.css` 中的CSS变量：

```css
:root {
    --primary-color: #6366f1;     /* 主色调 */
    --secondary-color: #8b5cf6;   /* 辅助色 */
    /* 更多颜色定义... */
}
```

## 环境管理

### 虚拟环境

创建并激活虚拟环境可以隔离项目依赖：

```bash
# 创建
python -m venv venv

# 激活 (Windows)
venv\Scripts\activate

# 激活 (Mac/Linux)
source venv/bin/activate

# 去激活
deactivate
```

### 依赖管理

更新依赖列表：
```bash
pip freeze > backend/requirements.txt
```

## 调试和日志

### Python调试
- 在 `backend/run.py` 中设置 `debug=True`
- 使用 `print()` 或Python debugger (`pdb`)
- 查看Flask开发服务器的控制台输出

### 前端调试
- 打开浏览器开发者工具 (F12)
- 检查Console标签页的错误信息
- 使用Network标签查看API请求
- 在script.js中添加 `console.log()` 来追踪逻辑

### API测试
使用curl或Postman测试API端点：

```bash
# 启动对话
curl -X POST http://localhost:5000/api/chat/start \
  -H "Content-Type: application/json" \
  -d '{"user_id": 1, "title": "Test"}'

# 记录心情
curl -X POST http://localhost:5000/api/mood/log \
  -H "Content-Type: application/json" \
  -d '{"user_id": 1, "emotion": "happy", "intensity": 7}'
```

## 常见任务

### 清空数据库
```bash
# 删除SQLite文件
rm backend/mental_health.db  # Mac/Linux
del backend\mental_health.db  # Windows

# 重新启动后端，会自动创建新数据库
python run.py
```

### 修改服务器端口
编辑 `backend/run.py` 的最后一行：
```python
app.run(debug=True, host='0.0.0.0', port=5000)  # 改5000为其他端口
```

### 部署到生产环境

1. **后端**：使用生产级WSGI服务器（如Gunicorn）
   ```bash
   pip install gunicorn
   gunicorn -w 4 -b 0.0.0.0:5000 run:app
   ```

2. **前端**：部署到静态网站托管（如GitHub Pages、Vercel等）

3. **数据库**：迁移到PostgreSQL或其他生产数据库

4. **API密钥**：使用环境变量或秘钥管理服务

## 项目文件说明

| 文件/目录 | 说明 |
|----------|------|
| backend/run.py | 后端应用入口 |
| backend/config.py | 配置管理（开发/测试/生产） |
| backend/requirements.txt | Python依赖列表 |
| backend/.env.example | 环境变量模板 |
| backend/app/__init__.py | Flask应用工厂 |
| backend/app/models/ | SQLAlchemy数据模型 |
| backend/app/routes/ | Flask蓝图路由 |
| backend/app/utils/ | 工具函数和辅助模块 |
| frontend/index.html | HTML主页面 |
| frontend/styles.css | CSS样式表 |
| frontend/script.js | JavaScript交互逻辑 |
| README.md | 项目文档 |

## 扩展功能建议

- [ ] 用户认证和登录系统
- [ ] 支持更多AI模型选择
- [ ] WebSocket实现实时聊天
- [ ] 语音输入/输出功能
- [ ] 导出对话和报告
- [ ] 推荐阅读和资源内容
- [ ] 社区分享和讨论
- [ ] 移动应用版本（React Native / Flutter）

## 获取帮助

- 查看README.md获取详细的API文档
- 检查浏览器和后端的日志输出
- 验证DeepSeek API密钥和网络连接
- 检查Python和依赖版本兼容性
