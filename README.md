# 心理健康AI聊天机器人 - MindCare

一个功能完整的心理健康支持AI聊天机器人，提供实时聊天、情绪追踪、数据分析等功能。

## 功能特性

### 🤖 AI聊天功能
- 实时AI对话支持（基于DeepSeek模型）
- 智能心理健康咨询
- 对话历史保存与管理
- 多轮对话上下文理解

### 📊 情绪追踪功能
- 快速心情记录（emoji快捷选择）
- 心情强度打分（1-10）
- 详细备注功能
- 7天情绪趋势分析
- 情绪分布统计

### 💾 数据管理
- SQLite数据库存储
- 用户数据持久化
- 对话记录完整保存
- 心情日志查询

### 🎨 用户界面
- 现代化的聊天界面
- 响应式设计（桌面和移动端）
- 实时消息更新
- 侧边栏快速操作
- 统计面板展示

![alt text](images/example.png)

## 项目结构

```
mentalHealth/
├── backend/
│   ├── app/
│   │   ├── models/        # 数据库模型
│   │   │   ├── user.py    # 用户模型
│   │   │   ├── conversation.py  # 对话与消息模型
│   │   │   └── mood.py    # 心情追踪模型
│   │   ├── routes/        # API路由
│   │   │   ├── chat.py    # 聊天API
│   │   │   ├── mood.py    # 心情API
│   │   │   └── health.py  # 健康检查API
│   │   ├── utils/         # 工具函数
│   │   │   └── ai_helper.py     # AI模型集成
│   │   └── __init__.py    # Flask应用工厂
│   ├── run.py             # 应用入口
│   ├── config.py          # 配置管理
│   ├── requirements.txt    # Python依赖
│   ├── .env.example       # 环境变量示例
│   └── .gitignore         # Git忽略文件
├── frontend/
│   ├── index.html         # HTML模板
│   ├── styles.css         # 样式表
│   └── script.js          # 前端逻辑
├── README.md              # 项目说明
└── .gitignore             # 项目级忽略文件
```

## 安装与配置

### 前置要求
- Python 3.8+
- DeepSeek API密钥（获取链接：https://platform.deepseek.com/api/keys）

### 后端安装

1. **安装依赖**
```bash
cd backend
pip install -r requirements.txt
```

2. **配置环境变量**
```bash
# 复制环境变量示例文件
cp .env.example .env

# 编辑 .env 文件，填入你的配置
# 必需配置：
# - DEEPSEEK_API_KEY: 你的DeepSeek API密钥
# - SECRET_KEY: Flask应用密钥（可自定义）
```

3. **启动后端服务**
```bash
python run.py
```

后端将在 `http://localhost:5000` 启动

### 前端配置

1. **启动前端**
- 使用任何HTTP服务器打开 `frontend/index.html`
- 或使用Python简单服务器：
```bash
cd frontend
python -m http.server 8000
```

2. **访问应用**
- 打开浏览器访问 `http://localhost:8000`

## API文档

### 聊天API

#### 启动对话
```
POST /api/chat/start
请求体: {
  "user_id": 1,
  "title": "对话标题"
}
```

#### 发送消息
```
POST /api/chat/message
请求体: {
  "conversation_id": 1,
  "message": "用户消息内容"
}
```

#### 获取对话历史
```
GET /api/chat/history/<conversation_id>
```

#### 获取用户对话列表
```
GET /api/chat/conversations/<user_id>
```

### 心情API

#### 记录心情
```
POST /api/mood/log
请求体: {
  "user_id": 1,
  "emotion": "happy",
  "intensity": 7,
  "notes": "今天心情不错"
}
```

#### 获取心情历史
```
GET /api/mood/history/<user_id>?days=7
```

#### 获取今日心情
```
GET /api/mood/today/<user_id>
```

#### 获取心情统计
```
GET /api/mood/stats/<user_id>?days=7
```

### 健康检查API

#### 应用状态
```
GET /api/health
```

#### 应用信息
```
GET /api/info
```

## 使用说明

### 开始聊天
1. 点击"新建对话"按钮创建新的对话
2. 在输入框输入你的想法或问题
3. 按 Shift+Enter 或点击"发送"按钮
4. AI助手将给出回应

### 記錄心情
1. 点击左侧浮动的心情emoji按钮（😊😢😰😌😠）
2. 调整心情强度滑块（1-10）
3. 可选：添加详细备注
4. 点击"保存"按钮

### 查看统计
1. 点击右上角"📊 数据统计"按钮
2. 查看最近7天的心情统计数据
3. 了解你的情绪趋势和分布

## 配置说明

### 环境变量（.env）

| 变量名 | 说明 | 示例 |
|--------|------|------|
| FLASK_ENV | Flask环境 | development / production |
| FLASK_APP | Flask应用模块 | run.py |
| DATABASE_URL | 数据库URL | sqlite:///mental_health.db |
| DEEPSEEK_API_KEY | DeepSeek API密钥 | sk-... |
| SECRET_KEY | Flask密钥 | your-secret-key |
| DEBUG | 调试模式 | True / False |

### 修改AI行为

在 `backend/app/utils/ai_helper.py` 中修改 `SYSTEM_PROMPT` 来自定义AI助手的性格和行为。

## 开发指南

### 添加新的API端点

1. 在 `backend/app/routes/` 目录创建新文件
2. 使用Flask Blueprint定义路由
3. 在 `backend/app/__init__.py` 中注册Blueprint

### 修改数据库模型

1. 在 `backend/app/models/` 中编辑或创建模型
2. 重新运行 `python run.py` 会自动创建/更新表
3. 对于生产环境，使用Flask-Migrate进行版本控制

### 前端自定义

1. 修改 `frontend/styles.css` 调整样式
2. 修改 `frontend/script.js` 调整交互逻辑
3. 修改 `frontend/index.html` 调整页面结构

## 安全建议

⚠️ **生产环境部署前的必要措施**:

1. **更改SECRET_KEY**：在 `.env` 中设置强随机密钥
2. **启用HTTPS**：使用SSL/TLS加密
3. **API密钥管理**：
   - 不要提交 `.env` 文件到版本控制
   - 使用密钥管理服务
   - 定期轮换API密钥
4. **数据库**：
   - 使用PostgreSQL而不是SQLite
   - 启用备份
   - 加密敏感数据
5. **CORS配置**：修改 `backend/app/__init__.py` 中的CORS设置
6. **输入验证**：添加表单验证和SQL注入防护
7. **日志和监控**：实现完整的日志记录和监控

## 故障排除

### 后端无法启动
```
检查Python版本: python --version
检查依赖安装: pip list | grep Flask
检查端口占用: lsof -i :5000 (Mac/Linux)
```
 
### DeepSeek API错误
```
验证API密钥是否正确
检查API额度和使用限制
确认网络连接正常
检查是否能访问 https://api.deepseek.com
```

### 前后端通信失败
```
检查CORS配置
验证API_BASE_URL是否正确
检查浏览器控制台错误信息
```

## 技术栈

### 后端
- **框架**: Flask 2.3.3
- **数据库**: SQLAlchemy + SQLite
- **AI**: DeepSeek Chat
- **跨域**: Flask-CORS

### 前端
- **HTML5**: 语义化标签
- **CSS3**: 现代样式和响应式设计
- **JavaScript**: 原生ES6+

## 许可证

MIT License

## 贡献指南

欢迎提交Issue和Pull Request！

## 联系方式

如有问题或建议，请创建GitHub Issue。

---

**注意**: 这是一个AI支持工具，不能替代专业的心理咨询。如果你或你认识的人有心理健康危机，请立即寻求专业帮助。
