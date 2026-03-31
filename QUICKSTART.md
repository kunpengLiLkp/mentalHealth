# 🚀 MindCare 快速开始指南

## 📋 前置环境检查

- ✅ Python 3.11+ 已安装
- ✅ Node.js 或 Python HTTP服务器
- ✅ DeepSeek API密钥（[获取传送门](https://platform.deepseek.com)）
- ✅ 终端/命令行工具

---

## 🎯 分钟快速启动

### 方式 A: 使用 Python HTTP 服务器（推荐新手）

```bash
# 1. 打开第一个终端 - 启动后端
cd C:\Users\li\Desktop\mentalHealth\backend
python -m venv venv
venv\Scripts\activate
pip install -r requirements.txt

# 编辑 .env 文件，设置你的 DeepSeek API 密钥
# DEEPSEEK_API_KEY=sk-your-actual-key-here

python run.py
# 输出: Running on http://127.0.0.1:5000

# 2. 打开第二个终端 - 启动前端
cd C:\Users\li\Desktop\mentalHealth\frontend
python -m http.server 8000
# 输出: Serving HTTP on :: port 8000

# 3. 打开浏览器
# 访问: http://localhost:8000
```

### 方式 B: 使用 Node.js HTTP 服务器

```bash
# 2. 启动前端（可选使用http-server）
cd frontend
npx http-server -p 8000
# 或
npm install -g http-server
http-server -p 8000
```

---

## 🔧 完整安装步骤

### 步骤 1: 克隆项目（如果从GitHub克隆）

```bash
git clone https://github.com/YOUR_USERNAME/mentalHealth.git
cd mentalHealth
```

### 步骤 2: 后端配置

```bash
cd backend

# 创建虚拟环境
python -m venv venv

# 激活虚拟环境
# Windows:
venv\Scripts\activate
# Mac/Linux:
source venv/bin/activate

# 安装依赖
pip install -r requirements.txt

# 创建 .env 文件（如果不存在）
# 方式 1: 从 .env.example 复制
cp .env.example .env
# 或
copy .env.example .env

# 方式 2: 手动创建并编辑 .env
# 添加以下内容到 .env:
# FLASK_ENV=development
# FLASK_APP=run.py
# SECRET_KEY=your-secret-key-here
# DATABASE_URL=sqlite:///mental_health.db
# DEEPSEEK_API_KEY=sk-your-actual-deepseek-api-key-here
```

### 步骤 3: 获取 DeepSeek API 密钥

1. 访问 https://platform.deepseek.com
2. 注册或登录账户
3. 进入 API Keys 管理
4. 创建新的API密钥
5. 复制密钥值（格式：sk-...）
6. 粘贴到 `.env` 文件中的 `DEEPSEEK_API_KEY`

### 步骤 4: 启动应用

```bash
# 终端 1: 启动后端
cd backend
# 确保已激活虚拟环境
python run.py

# 输出应该显示:
# * Running on http://127.0.0.1:5000
# * Debug mode: on
```

```bash
# 终端 2: 启动前端
cd frontend
python -m http.server 8000

# 或如果安装了 Node.js:
npx http-server -p 8000
```

### 步骤 5: 访问应用

打开浏览器，访问：
```
http://localhost:8000
```

---

## ✨ 首次使用指南

### 1. 开始聊天

```
1. 点击 "新对话" 按钮
2. 开始输入你的问题或感受
3. 按 Enter 或点击 "发送" 按钮
4. 等待 AI 回复
5. 继续对话...
```

### 2. 记录心情

```
1. 点击 "记录心情" 按钮
2. 选择当前的情绪（😊😢😰😤😴）
3. 调整强度滑块（1-10）
4. 可选：添加备注说明
5. 点击 "保存" 记录
```

### 3. 查看统计

```
1. 点击 "统计分析" 按钮
2. 查看过往7天的情绪趋势
3. 分析情绪分布和平均强度
```

---

## 🐛 常见问题解决

### 问题 1: "找不到 Python"

**解决方案:**
```bash
# 检查 Python 安装
python --version

# 如果无法找到，使用完整路径
C:\Users\li\miniforge3\envs\mentalHealth\python --version
```

### 问题 2: "模块找不到" (ModuleNotFoundError)

**解决方案:**
```bash
# 确保虚拟环境已激活
venv\Scripts\activate

# 重新安装依赖
pip install -r requirements.txt
```

### 问题 3: "连接被拒绝"

**解决方案:**
```bash
# 确认后端正在运行
# 检查是否有错误信息

# 查看后端是否在 5000 端口运行
netstat -ano | findstr :5000  # Windows
lsof -i :5000                  # Mac/Linux

# 如果端口被占用，停止其他进程或更改端口
# 在 run.py 中修改端口号
```

### 问题 4: "API 密钥无效"

**解决方案:**
```bash
# 1. 检查 .env 文件是否存在和正确
# 2. 确认密钥格式：sk-开头，长度40+字符
# 3. 访问 https://platform.deepseek.com 确认密钥有效期和配额
# 4. 重启后端应用
python run.py
```

### 问题 5: "数据库锁定"

**解决方案:**
```bash
# 删除数据库文件并重新创建
rm backend/instance/mental_health.db  # Mac/Linux
del backend\instance\mental_health.db  # Windows

# 重启后端会自动创建新数据库
python run.py
```

---

## 📊 验证安装成功

### 检查清单

- [ ] Python 虚拟环境已激活
- [ ] 所有依赖已安装（`pip list`）
- [ ] `.env` 文件存在且包含 `DEEPSEEK_API_KEY`
- [ ] 后端在 http://localhost:5000 运行
- [ ] 前端在 http://localhost:8000 运行
- [ ] 浏览器可以访问应用
- [ ] 可以创建新对话
- [ ] AI 可以响应消息

### 快速测试

```bash
# 测试后端API
curl http://localhost:5000/api/health

# 应该返回:
# {"status":"ok"}
```

---

## 🎓 学习资源

### 官方文档
- [Flask 文档](https://flask.palletsprojects.com/)
- [SQLAlchemy 文档](https://docs.sqlalchemy.org/)
- [DeepSeek API 文档](https://platform.deepseek.com/docs)
- [MDN Web 文档](https://developer.mozilla.org/)

### 推荐阅读
- 《Flask Web 开发》
- 《JavaScript 权威指南》
- 《SQLite 和 ORM 最佳实践》

---

## 📱 在其他设备上访问

### 同一网络内的其他电脑

```bash
# 查找你的本地 IP
ipconfig  # Windows
ifconfig  # Mac/Linux

# 假设 IP 是 192.168.1.100，访问:
http://192.168.1.100:8000
```

### 远程访问（需要部署）

需要将应用部署到服务器：
- AWS EC2
- Google Cloud Platform
- Heroku
- DigitalOcean
- 自建服务器

详见部署指南（后续添加）。

---

## 🔍 调试技巧

### 启用详细日志

```python
# 在 backend/run.py 中，修改最后一行:
app.run(debug=True, host='0.0.0.0', port=5000)
```

### 浏览器开发者工具

```bash
# 打开浏览器开发者工具
Windows: F12 或 Ctrl+Shift+I
Mac: Cmd+Option+I

# 标签页:
- Console: 查看 JavaScript 错误和日志
- Network: 查看 API 请求和响应
- Application: 查看本地存储和 cookies
```

### 后端日志

```bash
# 终端会显示所有请求日志:
127.0.0.1 - - [31/Mar/2026 17:40:52] "POST /api/chat/message HTTP/1.1" 200 -
```

---

## 🎉 下一步

✅ 应用已成功运行！

现在你可以：
- 📝 尝试与 AI 聊天
- 📊 记录和追踪你的情绪
- 🔍 探索代码并理解结构
- 🚀 添加自己的功能
- 📤 部署到云服务器
- 🌐 分享到 GitHub

---

## 需要帮助？

- 📖 查看 [README.md](README.md) 了解更多信息
- 🔧 查看 [GITHUB_GUIDE.md](GITHUB_GUIDE.md) 了解提交步骤
- 🎯 查看 [PROJECT_SHOWCASE.md](PROJECT_SHOWCASE.md) 了解项目详情
- 💬 提交 GitHub Issue 报告问题

---

**祝你使用愉快！🎉**

有任何问题？欢迎在 GitHub 上留言！
