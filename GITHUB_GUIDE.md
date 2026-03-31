# GitHub 项目提交指南

## 前置条件

- ✅ 已安装 Git
- ✅ 拥有 GitHub 账号
- ✅ 配置了 GitHub SSH 密钥或个人访问令牌

## 步骤 1: 在 GitHub 创建仓库

1. 访问 https://github.com/new
2. 填写仓库信息：
   - **Repository name**: `mentalHealth` （或其他名称）
   - **Description**: `心理健康AI聊天机器人 - 基于DeepSeek API的心理健康支持系统`
   - **Public** 或 **Private** 选择（建议公开以便展示）
   - ❌ **不要** 初始化 README、.gitignore 或 License（因为本地已有）
3. 点击 "Create repository"

## 步骤 2: 本地 Git 初始化和提交

在项目根目录打开终端，执行以下命令：

```bash
# 进入项目目录
cd C:\Users\li\Desktop\mentalHealth

# 初始化 Git 仓库
git init

# 配置 Git 用户信息（如果还未配置）
git config user.name "Your Name"
git config user.email "your.email@example.com"

# 添加所有文件
git add .

# 提交初始版本
git commit -m "Initial commit: MindCare - AI Mental Health Chatbot

- Flask后端API实现，支持聊天和情绪追踪
- DeepSeek AI模型集成
- SQLite数据库管理用户对话和情绪数据
- 现代化HTML/CSS/JavaScript前端界面
- 完整的REST API和错误处理"

# 添加远程仓库（将下面的URL替换为你自己的仓库地址）
git remote add origin https://github.com/YOUR_USERNAME/mentalHealth.git

# 重命名默认分支为 main（可选，GitHub现在用main）
git branch -M main

# 推送到 GitHub
git push -u origin main
```

## 步骤 3: 验证提交

访问你的 GitHub 仓库链接：
```
https://github.com/YOUR_USERNAME/mentalHealth
```

你应该能看到所有的项目文件已经上传。

## 🎯 项目亮点展示

在 GitHub 仓库页面，你可以看到：

### ✨ 项目特色
- **AI驱动**: 集成DeepSeek API的智能聊天机器人
- **完整功能**: 包含聊天、情绪追踪、数据分析
- **现代架构**: 分离的前后端，RESTful API设计
- **响应式UI**: 支持桌面和移动设备访问
- **数据持久化**: SQLite数据库存储用户数据

### 📈 技术栈
- **后端**: Python Flask + SQLAlchemy + OpenAI SDK
- **前端**: HTML5 + CSS3 + Vanilla JavaScript
- **数据库**: SQLite
- **AI模型**: DeepSeek Chat API
- **部署**: 开发模式使用Flask内置服务器

### 📊 项目统计
- 代码文件: 15+ 个
- Python模块: 8 个（models, routes, utils）
- 前端文件: 3 个（HTML, CSS, JS）
- 依赖包: 8 个（Flask, SQLAlchemy, OpenAI等）

## 🚀 快速开始（供访问者使用）

### 环境准备
```bash
# 克隆仓库
git clone https://github.com/YOUR_USERNAME/mentalHealth.git
cd mentalHealth

# 后端设置
cd backend
python -m venv venv
# Windows: venv\Scripts\activate
# Mac/Linux: source venv/bin/activate
pip install -r requirements.txt

# 配置环境变量
cp .env.example .env
# 编辑 .env，设置 DEEPSEEK_API_KEY
```

### 启动应用
```bash
# 终端1: 启动后端
cd backend
python run.py

# 终端2: 启动前端
cd frontend
python -m http.server 8000
```

访问: http://localhost:8000

## 📝 其他建议

### 可选：添加更多文档
- 创建 [CONTRIBUTING.md](CONTRIBUTING.md) - 贡献指南
- 创建 [LICENSE](LICENSE) - 添加MIT或Apache 2.0许可证
- 创建 [CHANGELOG.md](CHANGELOG.md) - 版本历史

### 可选：GitHub Issues 模板
创建 `.github/ISSUE_TEMPLATE/bug_report.md` 和 `.github/ISSUE_TEMPLATE/feature_request.md`

### 可选：GitHub Actions
添加 CI/CD 工作流进行自动测试（Python测试）

### 可选：添加徽章
```markdown
![Python](https://img.shields.io/badge/Python-3.11%2B-blue)
![Flask](https://img.shields.io/badge/Flask-2.3-green)
![License](https://img.shields.io/badge/License-MIT-yellow)
```

## 🔒 安全提示

✅ 确保你的 `.env` 文件已在 `.gitignore` 中
✅ 不要提交包含真实 API 密钥的文件
✅ 定期更新依赖包以修复安全漏洞
✅ 考虑为生产环境设置环境变量管理工具

## 📞 常见问题

**Q: 如何更新已提交的代码？**
```bash
git add .
git commit -m "描述更改内容"
git push origin main
```

**Q: 如何克隆他人的项目？**
```bash
git clone https://github.com/USERNAME/mentalHealth.git
cd mentalHealth
```

**Q: 如何创建新分支进行功能开发？**
```bash
git checkout -b feature/新功能名称
# 开发...
git push origin feature/新功能名称
```

---

祝你的项目在 GitHub 上取得成功！🎉
