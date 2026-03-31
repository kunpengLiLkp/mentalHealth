# 🎯 MindCare - 心理健康AI聊天机器人 项目展示

## 📌 项目概览

**MindCare** 是一个完整的心理健康AI支持系统，结合了现代Web技术和AI模型，为用户提供24/7的心理健康支持和情绪追踪功能。

### 核心价值
- ✅ **AI驱动**：基于DeepSeek API的智能心理健康咨询
- ✅ **数据驱动**：完整的情绪追踪和统计分析
- ✅ **用户友好**：现代化的Web界面
- ✅ **隐私保护**：本地SQLite数据存储

---

## 🌟 功能演示

### 1️⃣ 智能聊天机器人

```
用户: 我最近感到很焦虑，不知道该怎么办

AI回复: 听到你最近感到焦虑，我真的很关心你的感受。焦虑是一种很常见的情绪，
很多人都会经历，你愿意和我多聊聊是什么让你感到焦虑吗？

✨ 特点：
- 实时对话，毫秒级响应
- 上下文感知，理解对话历史
- 同情心强，提供心理建议
- 支持多中文对话
```

### 2️⃣ 情绪追踪

```
一键记录当前心情：

😊 快乐  😢 悲伤  😰 焦虑  😤 愤怒  😴 平静
│    │     │      │      │
└────┴─────┴──────┴──────┘
心情强度: ▮▮▮▮▮▮▮...... 7/10

✨ 特点：
- emoji快捷选择
- 强度滑块调整（1-10）
- 可选备注说明
- 自动保存时间戳
```

### 3️⃣ 数据统计分析

```
过去7天情绪统计：

悲伤: ████  (40%)
焦虑: ███   (30%)
平静: ██    (20%)
快乐: █     (10%)

平均强度: 5.8/10
```

### 4️⃣ 对话历史管理

```
左侧对话列表：
📝 对话 2026-03-31 17:31
📝 对话 2026-03-31 17:30
📝 对话 2026-03-31 17:29
...

✨ 特点：
- 自动保存每个对话
- 点击快速查看历史
- 时间戳记录
```

---

## 💻 技术亮点

### 后端架构
```
Flask应用 (Python)
    │
    ├── Models层
    │   ├── User (用户管理)
    │   ├── Conversation + Message (对话管理)
    │   └── Mood (情绪追踪)
    │
    ├── Routes层 (RESTful API)
    │   ├── /api/chat/* (聊天接口)
    │   ├── /api/mood/* (情绪接口)
    │   └── /api/health/* (健康检查)
    │
    ├── Utils层
    │   └── ai_helper.py (DeepSeek集成)
    │
    └── Database (SQLite)
        └── mental_health.db
```

### 前端架构
```
HTML5 + CSS3 + JavaScript (Vanilla)
    │
    ├── UI层
    │   ├── 聊天消息区
    │   ├── 侧边栏对话列表
    │   ├── 情绪记录面板
    │   └── 统计仪表板
    │
    ├── 业务逻辑
    │   ├── 消息发送/接收
    │   ├── 状态管理
    │   ├── 事件处理
    │   └── DOM操作
    │
    └── API通信
        └── fetch() HTTP请求
```

### 技术栈详情

| 层级 | 技术 | 版本 |
|------|------|------|
| **后端框架** | Flask | 2.3.3 |
| **ORM/数据库** | SQLAlchemy + SQLite | 3.0.5 |
| **AI模型** | DeepSeek API | Chat |
| **HTTP通信** | OpenAI SDK, httpx | 1.52.0, 0.26.0 |
| **前端** | Vanilla JavaScript | ES6+ |
| **样式** | CSS3 + 响应式设计 | - |

---

## 📊 API文档

### 聊天API

```bash
# 启动新对话
POST /api/chat/start
{
  "user_id": 1,
  "title": "My Conversation"
}

# 发送消息
POST /api/chat/message
{
  "conversation_id": 1,
  "message": "我感到很焦虑"
}

# 获取对话列表
GET /api/chat/conversations/1

# 获取对话历史
GET /api/chat/history/1
```

### 情绪API

```bash
# 记录心情
POST /api/mood/log
{
  "user_id": 1,
  "emotion": "anxious",
  "intensity": 7,
  "notes": "工作压力很大"
}

# 获取心情历史
GET /api/mood/history/1?days=7

# 获取今天的心情
GET /api/mood/today/1

# 获取心情统计
GET /api/mood/stats/1?days=7
```

---

## 🚀 快速启动指南

### 环境要求
- Python 3.11+
- 现代浏览器（Chrome, Firefox, Safari）
- DeepSeek API密钥

### 5分钟快速开始

```bash
# 1. 克隆项目
git clone https://github.com/YOUR_USERNAME/mentalHealth.git
cd mentalHealth

# 2. 后端设置
cd backend
python -m venv venv
venv\Scripts\activate  # Windows or source venv/bin/activate
pip install -r requirements.txt

# 3. 配置API密钥
# 编辑 .env 文件，设置 DEEPSEEK_API_KEY=sk-your-key

# 4. 启动后端
python run.py  # 监听 http://localhost:5000

# 5. 新终端启动前端
cd frontend
python -m http.server 8000  # 访问 http://localhost:8000
```

### ✅ 验证安装

```bash
# 测试API连接
curl http://localhost:5000/api/health

# 应该返回类似：
# {"status": "ok"}
```

---

## 📈 项目成果

✅ **完整功能**
- 聊天对话系统
- 情绪追踪系统
- 数据分析功能
- 用户数据管理

✅ **生产级质量**
- 错误处理和日志
- 数据库约束和关系
- RESTful API设计
- CORS跨域支持

✅ **用户体验**
- 响应式设计
- 实时更新
- 直观的UI
- 快速响应

---

## 🎓 学习价值

通过这个项目，你可以学习到：

1. **Python Web开发**
   - Flask框架基础
   - RESTful API设计
   - SQLAlchemy ORM
   - 错误处理和中间件

2. **前端开发**
   - 原生JavaScript（无框架）
   - 异步编程（Promises/Async-Await）
   - DOM操作
   - CSS响应式设计

3. **AI集成**
   - 第三方API调用
   - 流式数据处理
   - 错误降级处理
   - API初始化和配置

4. **数据库**
   - SQLite使用
   - 关系设计
   - ORM映射
   - 查询优化

5. **全栈开发**
   - 前后端分离
   - 跨域通信
   - 状态管理
   - 部署流程

---

## 💡 未来扩展方向

```
Phase 1 (已完成) ✅
└── 基础聊天和情绪追踪

Phase 2 (可建议)
├── 用户认证系统
├── 数据加密存储
├── 推荐阅读内容
└── 导出数据报告

Phase 3 (未来)
├── WebSocket实时通信
├── 移动应用（React Native/Flutter）
├── 语音输入/输出
├── 社区分享功能
├── 专业心理咨询师对接
└── 机器学习情绪预测
```

---

## 🔐 安全考虑

✅ 已实施
- 环境变量管理（.env）
- CORS配置
- SQL注入防护（SQLAlchemy）
- 敏感文件.gitignore

🔒 建议加强
- 用户认证系统
- 数据加密
- 速率限制
- HTTPS部署

---

## 📞 项目信息

- **项目名称**: MindCare
- **项目类型**: 心理健康AI聊天应用
- **开源许可**: MIT/Apache 2.0（待选择）
- **主要语言**: Python, JavaScript
- **首次发布**: 2026年3月31日

---

## 🎉 致谢

感谢以下技术和资源：
- DeepSeek API - AI模型支持
- Flask社区 - Web框架
- SQLAlchemy社区 - ORM支持
- MDN Web文档 - 前端参考

---

**准备好了吗？** 立即在 GitHub 上分享这个项目！🚀

> 更多详细信息请参考 [GITHUB_GUIDE.md](GITHUB_GUIDE.md)
