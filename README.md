# AI资讯日报自动抓取系统

每天自动抓取 https://ai.hubtoday.app/ 网站的AI资讯，并发送到微信。

## 功能特性

- ✅ 自动抓取AI资讯日报的所有新闻链接
- ✅ 访问每个新闻链接获取详细内容
- ✅ 按主题分类整理新闻
- ✅ 每天下午1点自动运行（GitHub Actions设置为UTC时间5点）
- ✅ 发送格式化的新闻报告到微信
- ✅ 数据保存为JSON格式

## 项目结构

```
.
├── ai_news_scraper.py          # 核心抓取脚本
├── ai_news_scheduler.py        # 定时任务脚本（含微信发送）
├── requirements.txt            # Python依赖
├── .github/
│   └── workflows/
│       └── ai_news_scraper.yml # GitHub Actions配置
└── README.md                  # 项目说明
```

## 本地运行

### 1. 安装依赖

```bash
pip install -r requirements.txt
```

### 2. 配置微信Webhook

创建 `.env` 文件：

```env
WECHAT_WEBHOOK_URL=你的企业微信机器人webhook地址
```

### 3. 运行脚本

立即运行一次：
```bash
python ai_news_scheduler.py run
```

启动定时任务（每天下午1点运行）：
```bash
python ai_news_scheduler.py
```

## 部署到GitHub

### 1. 创建GitHub仓库

将项目推送到GitHub仓库。

### 2. 配置Secrets

在GitHub仓库中设置以下Secret：

1. 进入仓库的 `Settings` -> `Secrets and variables` -> `Actions`
2. 点击 `New repository secret`
3. 添加以下Secret：
   - Name: `WECHAT_WEBHOOK_URL`
   - Value: 你的企业微信机器人webhook地址

### 3. 启用GitHub Actions

推送代码后，GitHub Actions会自动运行。

默认运行时间：每天UTC时间5:00（北京时间13:00）

## 微信配置

### 企业微信机器人Webhook获取方式

1. 登录企业微信管理后台
2. 进入应用管理 -> 创建应用
3. 在应用详情中找到"接收消息" -> 设置API接收
4. 获取Webhook URL

### 消息格式

发送到微信的消息包含：

- 📅 日期
- ⏰ 抓取时间
- 📊 新闻总数
- 📌 按主题分类的新闻列表
- 🔗 每条新闻的链接和简介

## 新闻分类

系统会自动识别以下主题：

- 产品与功能更新
- 前沿研究
- 行业展望与社会影响
- 开源TOP项目
- 社媒分享

## 数据格式

生成的JSON文件包含：

```json
{
  "date": "2026-03-01",
  "scrape_time": "2026-03-01 13:00:00",
  "total_news": 40,
  "news": [
    {
      "category": "产品与功能更新",
      "title": "新闻标题",
      "url": "新闻链接",
      "description": "新闻描述",
      "content": "新闻详细内容",
      "error": null
    }
  ]
}
```

## 注意事项

1. 部分网站可能有反爬虫机制，导致无法访问
2. 建议使用代理或增加请求间隔
3. 微信消息有长度限制，新闻过多时会截断
4. GitHub Actions有运行时间限制（免费版每月2000分钟）

## 故障排除

### 问题：无法访问某些网站

**解决方案：**
- 检查网络连接
- 使用代理服务器
- 增加请求超时时间

### 问题：微信消息发送失败

**解决方案：**
- 检查Webhook URL是否正确
- 确认企业微信机器人是否正常工作
- 查看GitHub Actions日志

### 问题：GitHub Actions未按时运行

**解决方案：**
- 检查cron表达式是否正确
- 确认Actions已启用
- 查看Actions运行日志

## 许可证

MIT License

## 贡献

欢迎提交Issue和Pull Request！
