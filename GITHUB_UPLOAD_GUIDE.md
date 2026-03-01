# GitHub上传完整指南

## 📋 准备工作

### 1. 检查项目文件
确保以下文件都在 `f:\AI NEW\` 目录中：

```
✅ 核心文件：
   - ai_news_scheduler.py
   - news_analyzer.py
   - report_generator.py
   - report_uploader.py
   - ai_news_scraper.py
   - check_system.py
   - test_wechat.py

✅ 配置文件：
   - requirements.txt
   - .env (已配置）
   - .gitignore

✅ 文档文件：
   - README.md
   - DEPLOYMENT.md
   - PROJECT_SUMMARY.md
   - ONLINE_SHARING_GUIDE.md

✅ GitHub Actions配置：
   - .github/workflows/ai_news_scraper.yml

✅ 数据文件（不需要上传）：
   - ai_news_*.json
   - ai_news_analysis_*.json
   - ai_news_report_*.html
   - ai_news_report_*.md
```

## 🚀 上传步骤

### 步骤1：创建GitHub仓库

#### 方式A：通过GitHub网站（推荐）

1. **访问GitHub**
   - 打开 https://github.com
   - 登录你的账户

2. **创建新仓库**
   - 点击右上角 `+` 按钮
   - 选择 `New repository`

3. **填写仓库信息**
   ```
   Repository name: ai-news-daily-scraper
   Description: AI资讯日报自动抓取与深度分析系统
   Public: ✅ 公开仓库（推荐）
   Private: ❌ 私有仓库（需要付费）
   Add a README file: ✅
   Add .gitignore: ✅
   Choose a license: MIT License
   ```

4. **创建仓库**
   - 点击 `Create repository` 按钮

#### 方式B：通过GitHub CLI

```bash
# 安装GitHub CLI（如果未安装）
winget install --id GitHub.cli

# 登录GitHub
gh auth login

# 创建仓库
gh repo create ai-news-daily-scraper \
  --public \
  --description "AI资讯日报自动抓取与深度分析系统" \
  --source=. \
  --license=MIT
```

### 步骤2：初始化本地Git仓库

```bash
# 进入项目目录
cd f:\AI NEW

# 初始化Git仓库
git init

# 添加所有文件
git add .

# 查看将要提交的文件
git status
```

### 步骤3：创建首次提交

```bash
# 提交所有文件
git commit -m "Initial commit: AI News Daily Scraper

Features:
- Daily news scraping from ai.hubtoday.app
- Deep analysis with focus on Kaifeng City opportunities
- Generate HTML and Markdown reports
- Send WeChat notifications with online links
- Support multiple sharing platforms (GitHub Pages, Gist)

Tech Stack:
- Python 3.10+
- BeautifulSoup4 for web scraping
- Requests for HTTP handling
- Schedule for task automation
- python-dotenv for environment management
- GitHub Actions for CI/CD"
```

### 步骤4：连接远程仓库

```bash
# 添加远程仓库（替换为你的用户名）
git remote add origin https://github.com/你的用户名/ai-news-daily-scraper.git

# 验证远程仓库
git remote -v
```

**如果遇到问题：**
```bash
# 如果远程仓库已存在，先删除
git remote remove origin

# 重新添加
git remote add origin https://github.com/你的用户名/ai-news-daily-scraper.git
```

### 步骤5：推送到GitHub

```bash
# 设置主分支
git branch -M main

# 推送到GitHub
git push -u origin main
```

**首次推送可能需要认证：**
- 如果使用HTTPS：输入GitHub用户名和密码（或Personal Access Token）
- 如果使用SSH：需要配置SSH密钥

**推荐使用Personal Access Token：**
1. 访问 https://github.com/settings/tokens
2. 点击 `Generate new token (classic)`
3. 选择权限：`repo` (完整仓库访问权限）
4. 生成并复制Token
5. 使用Token替代密码

### 步骤6：配置GitHub Secrets

#### 6.1 配置微信Webhook URL

1. **进入仓库设置**
   - 在GitHub仓库页面点击 `Settings` 标签

2. **进入Secrets配置**
   - 左侧菜单选择 `Secrets and variables`
   - 点击 `Actions` 标签
   - 点击 `New repository secret`

3. **添加微信Webhook Secret**
   ```
   Name: WECHAT_WEBHOOK_URL
   Value: https://qyapi.weixin.qq.com/cgi-bin/webhook/send?key=625b2e79-eeeb-4a95-bf13-6c6611c33927
   ```
   - 点击 `Add secret` 保存

#### 6.2 配置GitHub Token（用于上传报告）

1. **生成GitHub Token**
   - 访问 https://github.com/settings/tokens
   - 点击 `Generate new token (classic)`
   - Note填写：`AI News Scraper - Report Upload`
   - Expiration选择：`No expiration` 或自定义时间
   - 勾选权限：`repo` (完整仓库访问权限）
   - 点击 `Generate token`
   - **重要：立即复制Token，只显示一次！**

2. **添加GitHub Token Secret**
   ```
   Name: GITHUB_TOKEN
   Value: ghp_xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx (刚才生成的Token)
   ```
   - 点击 `Add secret` 保存

#### 6.3 配置仓库信息（用于GitHub Pages）

1. **添加仓库信息Secrets**
   ```
   Name: GITHUB_REPO_OWNER
   Value: 你的GitHub用户名

   Name: GITHUB_REPO_NAME
   Value: ai-news-daily-scraper
   ```
   - 点击 `Add secret` 保存每个Secret

### 步骤7：启用GitHub Pages

#### 7.1 启用GitHub Pages

1. **进入仓库设置**
   - 在GitHub仓库页面点击 `Settings` 标签

2. **进入Pages设置**
   - 左侧菜单找到 `Pages` 选项
   - 点击进入

3. **配置Pages**
   ```
   Source: Deploy from a branch
   Branch: gh-pages
   Folder: / (root)
   ```
   - 点击 `Save` 保存

#### 7.2 创建gh-pages分支

```bash
# 创建并切换到gh-pages分支
git checkout -b gh-pages

# 创建reports目录
mkdir reports

# 创建一个简单的index.html（可选）
echo '<!DOCTYPE html>
<html>
<head>
    <meta charset="UTF-8">
    <title>AI News Reports</title>
</head>
<body>
    <h1>AI News Daily Reports</h1>
    <p>Reports are stored in the /reports/ directory</p>
</body>
</html>' > index.html

# 添加并提交
git add .
git commit -m "Add gh-pages structure"

# 推送gh-pages分支
git push -u origin gh-pages
```

### 步骤8：验证部署

#### 8.1 检查文件是否上传成功

访问以下地址查看文件：
```
https://github.com/你的用户名/ai-news-daily-scraper
```

#### 8.2 检查GitHub Pages是否启用

访问GitHub Pages地址：
```
https://你的用户名.github.io/ai-news-daily-scraper/
```

如果看到404错误：
- 等待1-2分钟让GitHub Pages部署
- 刷新浏览器缓存
- 检查Pages设置是否正确

#### 8.3 测试GitHub Actions

1. **进入Actions页面**
   - 点击仓库的 `Actions` 标签

2. **手动触发工作流**
   - 选择 `AI News Daily Scraper` 工作流
   - 点击 `Run workflow` 按钮
   - 选择分支：`main`
   - 点击 `Run workflow`

3. **查看运行日志**
   - 点击运行记录查看详细日志
   - 确认所有步骤都成功执行

## 🔧 常见问题解决

### 问题1：推送时提示认证失败

**错误信息：**
```
fatal: Authentication failed for 'https://github.com/...'
```

**解决方案：**

使用Personal Access Token：
```bash
# 设置远程仓库使用Token
git remote set-url origin https://YOUR_TOKEN@github.com/你的用户名/ai-news-daily-scraper.git

# 重新推送
git push -u origin main
```

### 问题2：.env文件被忽略

**原因：** `.gitignore` 配置了忽略.env文件

**解决方案：**

方式1：手动创建.env（推荐）
```bash
# 在服务器上创建.env文件
cp .env.example .env
# 编辑.env文件，填入真实的配置
```

方式2：使用GitHub Secrets（推荐）
- 已经配置了Secrets，无需上传.env文件
- 程序会自动从环境变量读取配置

### 问题3：GitHub Pages显示404

**可能原因：**
1. Pages未启用
2. gh-pages分支不存在
3. 部署还在进行中

**解决方案：**

1. **检查Pages设置**
   - Settings -> Pages
   - 确认Source设置为 `gh-pages` 分支

2. **检查分支是否存在**
   ```bash
   git branch -a
   # 应该看到 gh-pages 分支
   ```

3. **等待部署**
   - GitHub Pages首次部署可能需要1-5分钟
   - 刷新浏览器缓存（Ctrl+F5）

### 问题4：Actions运行失败

**检查步骤：**

1. **查看Actions日志**
   - Actions -> 选择运行记录
   - 查看每个步骤的详细日志

2. **常见错误：**
   - `ModuleNotFoundError`: 检查requirements.txt
   - `KeyError`: 检查.env配置
   - `403 Forbidden`: 检查GitHub Token权限

3. **重新运行**
   - 修复错误后点击 `Re-run jobs`

## 📊 验证清单

上传完成后，请验证以下项目：

- [ ] 仓库地址可访问：https://github.com/你的用户名/ai-news-daily-scraper
- [ ] 所有文件都已上传
- [ ] README.md显示正常
- [ ] GitHub Secrets已配置（WECHAT_WEBHOOK_URL、GITHUB_TOKEN等）
- [ ] GitHub Pages已启用
- [ ] Actions工作流可以手动触发
- [ ] Actions工作流可以定时运行

## 🎯 自动化流程配置

### 完整自动化（推荐）

配置完成后，系统将每天自动执行：

```
每天北京时间13:00 (UTC 5:00):
  1. 抓取AI资讯
  2. 深度分析内容
  3. 生成HTML和Markdown报告
  4. 上传到GitHub Pages
  5. 发送微信通知（包含在线链接）
```

### 手动触发（测试用）

在GitHub Actions页面手动触发工作流：
- 点击 `AI News Daily Scraper`
- 点击 `Run workflow`
- 选择分支：`main`
- 点击绿色 `Run workflow` 按钮

## 📱 微信通知验证

配置完成后，每天会收到微信通知：

```
📊 AI资讯日报深度分析报告

📅 报告日期: 2026-03-01
⏰ 生成时间: 2026-03-01 13:00:00

📖 查看完整深度分析报告:

🌐 HTML网页版（推荐）:
https://你的用户名.github.io/ai-news-daily-scraper/reports/report_20260301.html

📝 Markdown文档版:
https://你的用户名.github.io/ai-news-daily-scraper/reports/report_20260301.md

---
[报告内容概览...]
```

## 🚀 快速开始

### 一键部署脚本（Windows）

```bash
# 运行部署脚本
deploy.bat
```

### 手动部署步骤

```bash
# 1. 初始化Git
cd f:\AI NEW
git init

# 2. 添加所有文件
git add .

# 3. 提交
git commit -m "Initial commit: AI News Daily Scraper"

# 4. 添加远程仓库
git remote add origin https://github.com/你的用户名/ai-news-daily-scraper.git

# 5. 推送
git push -u origin main

# 6. 创建gh-pages分支
git checkout -b gh-pages
mkdir reports
echo '<!DOCTYPE html><html><head><meta charset="UTF-8"><title>AI News Reports</title></head><body><h1>AI News Daily Reports</h1><p>Reports are stored in the /reports/ directory</p></body></html>' > index.html
git add .
git commit -m "Add gh-pages structure"
git push -u origin gh-pages

# 7. 切回main分支
git checkout main
```

## 📚 后续维护

### 日常维护

1. **定期检查运行状态**
   - 查看GitHub Actions运行日志
   - 确认微信通知正常接收

2. **更新依赖**
   ```bash
   pip install --upgrade -r requirements.txt
   ```

3. **备份重要数据**
   - 定期备份.env文件
   - 保存GitHub Token到安全位置

### 版本更新

当需要更新代码时：

```bash
# 1. 拉取最新代码
git pull origin main

# 2. 创建新分支
git checkout -b feature/new-feature

# 3. 进行修改...

# 4. 提交更改
git add .
git commit -m "Add new feature"

# 5. 推送到GitHub
git push -u origin feature/new-feature

# 6. 创建Pull Request
# 在GitHub网站上创建PR
```

## 🎉 完成标志

当你看到以下内容时，说明上传成功：

✅ GitHub仓库地址：https://github.com/你的用户名/ai-news-daily-scraper
✅ GitHub Pages地址：https://你的用户名.github.io/ai-news-daily-scraper/
✅ Actions工作流：正常运行
✅ 微信通知：每天收到在线报告链接

---

**恭喜！你的AI资讯日报系统已成功部署到GitHub！** 🎊

现在系统将每天自动运行，生成深度分析报告并发送到你的微信！
