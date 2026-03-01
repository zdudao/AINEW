# 部署指南

## 快速开始

### 1. 推送到GitHub

```bash
# 初始化Git仓库
git init

# 添加所有文件
git add .

# 提交
git commit -m "Initial commit: AI News Scraper"

# 创建GitHub仓库后，添加远程仓库
git remote add origin https://github.com/你的用户名/仓库名.git

# 推送到GitHub
git branch -M main
git push -u origin main
```

### 2. 配置GitHub Secrets

1. 进入你的GitHub仓库
2. 点击 `Settings` 标签
3. 左侧菜单选择 `Secrets and variables` -> `Actions`
4. 点击 `New repository secret`
5. 添加以下Secret：

   **Name:** `WECHAT_WEBHOOK_URL`  
   **Value:** `https://qyapi.weixin.qq.com/cgi-bin/webhook/send?key=625b2e79-eeeb-4a95-bf13-6c6611c33927`

6. 点击 `Add secret` 保存

### 3. 启用GitHub Actions

1. 点击仓库的 `Actions` 标签
2. 确认工作流已启用（如果提示需要启用，点击启用按钮）

### 4. 手动测试运行

1. 在 `Actions` 页面
2. 选择 `AI News Daily Scraper` 工作流
3. 点击 `Run workflow` 按钮
4. 选择分支（通常是 `main`）
5. 点击 `Run workflow` 开始运行

### 5. 查看运行结果

1. 在 `Actions` 页面查看运行状态
2. 点击运行记录查看详细日志
3. 检查微信是否收到消息

## 定时任务说明

### GitHub Actions定时设置

当前配置：每天UTC时间5:00运行

```yaml
schedule:
  - cron: '0 5 * * *'
```

**时间对照表：**
- UTC时间 5:00 = 北京时间 13:00
- UTC时间 5:00 = 东京时间 14:00
- UTC时间 5:00 = 纽约时间 0:00（前一天）

### 修改运行时间

编辑 `.github/workflows/ai_news_scraper.yml` 文件中的cron表达式：

```yaml
schedule:
  - cron: '分 时 日 月 周'
```

**示例：**
- 每天北京时间8点运行：`cron: '0 0 * * *'` (UTC 0:00)
- 每天北京时间14点运行：`cron: '0 6 * * *'` (UTC 6:00)
- 每天北京时间20点运行：`cron: '0 12 * * *'` (UTC 12:00)
- 每周一北京时间9点运行：`cron: '0 1 * * 1'` (UTC 1:00, 周一)

## 本地运行

### 安装依赖

```bash
pip install -r requirements.txt
```

### 配置环境变量

创建 `.env` 文件：

```env
WECHAT_WEBHOOK_URL=https://qyapi.weixin.qq.com/cgi-bin/webhook/send?key=625b2e79-eeeb-4a95-bf13-6c6611c33927
```

### 运行方式

**立即运行一次：**
```bash
python ai_news_scheduler.py run
```

**启动定时任务（每天下午1点运行）：**
```bash
python ai_news_scheduler.py
```

## 故障排除

### 问题1：GitHub Actions运行失败

**检查步骤：**
1. 查看Actions运行日志
2. 确认Secrets配置正确
3. 检查依赖安装是否成功

**常见错误：**
- `ModuleNotFoundError`: 检查requirements.txt是否完整
- `未配置微信webhook URL`: 确认Secrets已正确设置

### 问题2：微信消息未收到

**检查步骤：**
1. 确认Webhook URL正确
2. 检查企业微信机器人是否正常工作
3. 查看Actions日志中的错误信息

**测试方法：**
```bash
python test_wechat.py
```

### 问题3：部分新闻无法访问

**原因：**
- 网站反爬虫机制
- 网络连接问题
- 网站返回403错误

**解决方案：**
- 在GitHub Actions中配置代理
- 增加请求间隔时间
- 接受部分新闻无法访问的事实

### 问题4：定时任务未按时运行

**检查步骤：**
1. 确认cron表达式正确
2. 检查Actions是否已启用
3. 查看GitHub服务器状态

**手动触发：**
使用 `workflow_dispatch` 手动触发运行

## 高级配置

### 使用代理（GitHub Actions）

如果需要使用代理，修改workflow文件：

```yaml
- name: Run scraper
  env:
    WECHAT_WEBHOOK_URL: ${{ secrets.WECHAT_WEBHOOK_URL }}
    HTTP_PROXY: ${{ secrets.HTTP_PROXY }}
    HTTPS_PROXY: ${{ secrets.HTTPS_PROXY }}
  run: |
    python ai_news_scheduler.py run
```

### 自定义消息格式

编辑 `ai_news_scheduler.py` 中的 `format_news_message` 方法。

### 添加更多通知渠道

在 `WeChatNotifier` 类中添加新的通知方法，如邮件、钉钉等。

## 监控与维护

### 查看历史数据

GitHub Actions会自动保存30天的JSON文件，可以在Artifacts中下载。

### 定期检查

建议每周检查一次：
1. Actions运行状态
2. 微信消息是否正常接收
3. 网站结构是否有变化

### 更新代码

```bash
# 拉取最新代码
git pull origin main

# 修改代码后提交
git add .
git commit -m "Update scraper"
git push origin main
```

## 安全建议

1. **不要提交.env文件**
   - .env已在.gitignore中
   - 使用GitHub Secrets存储敏感信息

2. **定期更新依赖**
   ```bash
   pip install --upgrade -r requirements.txt
   ```

3. **监控GitHub Actions使用量**
   - 免费版每月2000分钟
   - 查看Usage页面了解使用情况

## 联系与支持

如有问题，请：
1. 查看GitHub Issues
2. 检查Actions日志
3. 参考README.md文档

## 许可证

MIT License
