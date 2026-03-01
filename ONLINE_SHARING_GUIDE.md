# 在线分享解决方案

## 问题说明

本地生成的HTML和Markdown报告使用 `file://` 协议，只能在本地访问，无法在线分享。

## 解决方案

### 方案1：GitHub Pages（推荐）✨

**优势：**
- ✅ 永久在线访问
- ✅ 自定义域名支持
- ✅ HTTPS加密
- ✅ 免费托管
- ✅ 自动更新

**配置步骤：**

1. **创建GitHub仓库并启用Pages**
   ```bash
   # 在GitHub仓库设置中启用GitHub Pages
   # Settings -> Pages -> Source: gh-pages branch
   ```

2. **配置环境变量**
   编辑 `.env` 文件：
   ```env
   # GitHub配置
   GITHUB_TOKEN=ghp_xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx
   GITHUB_REPO_OWNER=你的GitHub用户名
   GITHUB_REPO_NAME=仓库名称
   ```

3. **获取GitHub Token**
   - 访问 https://github.com/settings/tokens
   - 点击 "Generate new token"
   - 选择权限：`repo` (完整仓库访问权限）
   - 生成并复制token

4. **运行完整流程**
   ```bash
   python ai_news_scheduler.py run
   ```
   
   系统会自动上传报告到GitHub Pages

**访问地址：**
```
https://你的用户名.github.io/仓库名/reports/report_20260301.html
```

---

### 方案2：GitHub Gist（快速简单）⚡

**优势：**
- ✅ 配置简单
- ✅ 无需启用Pages
- ✅ 适合临时分享
- ✅ 支持版本控制

**配置步骤：**

1. **仅配置GitHub Token**
   编辑 `.env` 文件：
   ```env
   # 只需要这一个配置
   GITHUB_TOKEN=ghp_xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx
   ```

2. **运行上传器**
   ```bash
   python report_uploader.py
   ```
   
   选择选项 `2` (GitHub Gist)

**访问地址：**
```
https://gist.githubusercontent.com/你的用户名/xxxxx/raw/report_20260301.html
```

---

### 方案3：本地HTTP服务器（仅本机）🖥️

**优势：**
- ✅ 无需配置
- ✅ 立即可用
- ✅ 适合个人使用

**使用步骤：**

1. **启动本地服务器**
   ```bash
   # 在报告所在目录运行
   python -m http.server 8000
   ```

2. **访问地址**
   ```
   http://localhost:8000/ai_news_report_20260301.html
   ```

3. **局域网访问**
   ```
   http://你的IP:8000/ai_news_report_20260301.html
   ```

**注意：** 仅本机和局域网可访问，外网无法访问

---

### 方案4：使用云存储服务（Vercel/Netlify）☁️

**优势：**
- ✅ 全球CDN加速
- ✅ 自动HTTPS
- ✅ 免费额度充足
- ✅ 自动部署

**配置步骤（以Vercel为例）：**

1. **安装Vercel CLI**
   ```bash
   npm install -g vercel
   ```

2. **部署报告目录**
   ```bash
   cd f:\AI NEW
   vercel --prod
   ```

3. **访问地址**
   ```
   https://你的项目名.vercel.app/reports/report_20260301.html
   ```

---

## 推荐方案对比

| 方案 | 难度 | 永久性 | 访问速度 | 推荐度 |
|------|--------|----------|----------|----------|
| GitHub Pages | 中 | ✅ | ⚡⚡⚡ | ⭐⭐⭐⭐⭐ |
| GitHub Gist | 低 | ✅ | ⚡⚡ | ⭐⭐⭐⭐ |
| 本地服务器 | 低 | ❌ | ⚡⚡⚡⚡ | ⭐⭐ |
| Vercel/Netlify | 中 | ✅ | ⚡⚡⚡⚡ | ⭐⭐⭐⭐ |

## 快速开始

### 推荐配置（GitHub Pages）

1. **编辑 .env 文件**
   ```env
   WECHAT_WEBHOOK_URL=https://qyapi.weixin.qq.com/cgi-bin/webhook/send?key=625b2e79-eeeb-4a95-bf13-6c6611c33927
   GITHUB_TOKEN=你的GitHub_Token
   GITHUB_REPO_OWNER=你的GitHub用户名
   GITHUB_REPO_NAME=仓库名称
   ```

2. **运行完整流程**
   ```bash
   python ai_news_scheduler.py run
   ```

3. **查看在线报告**
   系统会自动在微信中发送在线链接

## 故障排除

### 问题1：上传失败

**可能原因：**
- GitHub Token权限不足
- 仓库名称错误
- 网络连接问题

**解决方法：**
```bash
# 检查Token权限
curl -H "Authorization: token YOUR_TOKEN" \
     https://api.github.com/user

# 确认仓库名称正确
# 检查GitHub仓库URL是否正确
```

### 问题2：微信消息中的链接无法访问

**可能原因：**
- GitHub Pages未启用
- 分支名称错误
- 文件路径错误

**解决方法：**
1. 检查GitHub仓库Settings -> Pages
2. 确认Source分支为 `gh-pages`
3. 查看Actions日志中的上传结果

### 问题3：报告生成失败

**可能原因：**
- 分析数据文件不存在
- Python依赖缺失
- 磁盘空间不足

**解决方法：**
```bash
# 1. 确认分析数据存在
ls ai_news_analysis_*.json

# 2. 重新生成分析
python ai_news_scheduler.py analyze

# 3. 检查磁盘空间
dir
```

## 自动化部署建议

### GitHub Actions自动部署

创建 `.github/workflows/deploy_report.yml`：

```yaml
name: Deploy Report to GitHub Pages

on:
  workflow_dispatch:
  schedule:
    - cron: '5 13 * * *'  # 每天13:00 UTC

jobs:
  deploy:
    runs-on: ubuntu-latest
    
    steps:
    - name: Checkout repository
      uses: actions/checkout@v3
    
    - name: Set up Python
      uses: actions/setup-python@v4
      with:
        python-version: '3.10'
    
    - name: Install dependencies
      run: |
        python -m pip install --upgrade pip
        pip install requests beautifulsoup4 schedule python-dotenv
    
    - name: Run full pipeline
      env:
        WECHAT_WEBHOOK_URL: ${{ secrets.WECHAT_WEBHOOK_URL }}
        GITHUB_TOKEN: ${{ secrets.GITHUB_TOKEN }}
        GITHUB_REPO_OWNER: ${{ github.repository_owner }}
        GITHUB_REPO_NAME: ${{ github.repository_name }}
      run: |
        python ai_news_scheduler.py run
```

## 总结

✅ **推荐使用 GitHub Pages** - 最稳定、最持久、最易用

🎯 **配置完成后** - 每天自动生成并上传在线报告

📱 **微信通知** - 自动发送可访问的在线链接

🌐 **全球访问** - 任何人都可以通过链接查看报告

---

**下一步：** 配置GitHub Token并运行完整流程！
