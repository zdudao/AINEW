import requests
from bs4 import BeautifulSoup
from datetime import datetime
import json
import time
from typing import List, Dict
import schedule
import threading
import os
from dotenv import load_dotenv
from news_analyzer import NewsAnalyzer
from report_generator import ReportGenerator
from report_uploader import ReportUploader

load_dotenv()

class AIWebsiteScraper:
    def __init__(self, base_url: str = "https://ai.hubtoday.app/"):
        self.base_url = base_url
        self.session = requests.Session()
        self.session.headers.update({
            'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36'
        })
        
    def fetch_page(self, url: str) -> str:
        try:
            response = self.session.get(url, timeout=30)
            response.raise_for_status()
            response.encoding = 'utf-8'
            return response.text
        except Exception as e:
            print(f"Error fetching {url}: {e}")
            return ""
    
    def extract_news_links(self, html: str) -> List[Dict]:
        soup = BeautifulSoup(html, 'html.parser')
        news_items = []
        
        current_category = None
        
        for element in soup.find_all(['h3', 'p']):
            if element.name == 'h3':
                current_category = element.get_text(strip=True)
            elif element.name == 'p' and current_category:
                links = element.find_all('a')
                for link in links:
                    text = link.get_text(strip=True)
                    href = link.get('href', '')
                    
                    if '(AI资讯)' in text and href and href != '#':
                        news_items.append({
                            'category': current_category,
                            'title': text.replace('(AI资讯)', '').strip(),
                            'url': href,
                            'description': element.get_text(strip=True)
                        })
        
        return news_items
    
    def fetch_article_content(self, url: str) -> Dict:
        try:
            html = self.fetch_page(url)
            if not html:
                return {'error': 'Failed to fetch content'}
            
            soup = BeautifulSoup(html, 'html.parser')
            
            title = soup.find('h1')
            if title:
                title = title.get_text(strip=True)
            
            content_paragraphs = []
            for p in soup.find_all('p'):
                text = p.get_text(strip=True)
                if len(text) > 50:
                    content_paragraphs.append(text)
            
            content = '\n\n'.join(content_paragraphs[:10])
            
            return {
                'title': title,
                'content': content,
                'url': url
            }
        except Exception as e:
            return {'error': str(e)}
    
    def scrape_daily_news(self) -> Dict:
        print(f"开始抓取 {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
        
        html = self.fetch_page(self.base_url)
        if not html:
            return {'error': 'Failed to fetch main page'}
        
        news_links = self.extract_news_links(html)
        print(f"找到 {len(news_links)} 条新闻")
        
        detailed_news = []
        for idx, news in enumerate(news_links):
            print(f"正在处理 {idx+1}/{len(news_links)}: {news['title']}")
            
            article_content = self.fetch_article_content(news['url'])
            
            detailed_news.append({
                'category': news['category'],
                'title': news['title'],
                'url': news['url'],
                'description': news['description'],
                'content': article_content.get('content', ''),
                'error': article_content.get('error', None)
            })
            
            time.sleep(1)
        
        result = {
            'date': datetime.now().strftime('%Y-%m-%d'),
            'scrape_time': datetime.now().strftime('%Y-%m-%d %H:%M:%S'),
            'total_news': len(detailed_news),
            'news': detailed_news
        }
        
        return result
    
    def save_to_json(self, data: Dict, filename: str = None):
        if filename is None:
            filename = f"ai_news_{datetime.now().strftime('%Y%m%d')}.json"
        
        with open(filename, 'w', encoding='utf-8') as f:
            json.dump(data, f, ensure_ascii=False, indent=2)
        
        print(f"数据已保存到 {filename}")
        return filename

class WeChatNotifier:
    def __init__(self, webhook_url: str = None):
        self.webhook_url = webhook_url or os.getenv('WECHAT_WEBHOOK_URL')
        if not self.webhook_url:
            print("警告: 未配置微信webhook URL")
    
    def format_news_summary_message(self, data: Dict) -> str:
        message = f"📅 AI资讯日报 - {data['date']}\n"
        message += f"⏰ 抓取时间: {data['scrape_time']}\n"
        message += f"📊 今日新闻总数: {data['total_news']}\n\n"
        
        categories = {}
        for news in data['news']:
            category = news['category']
            if category not in categories:
                categories[category] = []
            categories[category].append(news)
        
        for category, news_list in categories.items():
            message += f"📌 {category}\n"
            message += "-" * 40 + "\n"
            for idx, news in enumerate(news_list[:3], 1):
                message += f"{idx}. {news['title']}\n"
                message += f"   🔗 {news['url']}\n"
                if news['description']:
                    desc = news['description'][:80] + "..." if len(news['description']) > 80 else news['description']
                    message += f"   📝 {desc}\n"
                message += "\n"
            if len(news_list) > 3:
                message += f"... 还有 {len(news_list) - 3} 条新闻\n"
            message += "\n"
        
        return message
    
    def format_analysis_report_message(self, urls: Dict) -> str:
        message = f"""� AI资讯日报深度分析报告

📅 报告日期: {datetime.now().strftime('%Y-%m-%d')}
⏰ 生成时间: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}

📖 查看完整深度分析报告:

🌐 HTML网页版（推荐）:
{urls['html_url']}

📝 Markdown文档版:
{urls['md_url']}

---

📋 报告内容概览:

✅ 产品与功能更新深度分析
   • 三四线城市影响分析
   • 未来3-5年影响预测
   • 商业机遇识别
   • 参与门槛评估

✅ 前沿研究成果解读
   • 关键技术突破
   • 对中小城市的影响
   • 商业化机会

✅ 行业展望与社会影响
   • 河南省整体影响
   • 郑州市具体影响
   • 开封市项目拓展方向（3个重点项目）
   • 政策适应性评估
   • 市场需求分析
   • 实施难度评估
   • 经济与民生贡献预测

🏛️ 开封市重点项目推荐:

1️⃣ 开封AI文旅融合创新项目
   • AI导览系统、VR体验、文化内容生成
   • 预计年增旅游收入5000万+

2️⃣ 开封特色农产品AI赋能项目
   • 智慧种植、品质检测、品牌营销
   • 预计提升农产品附加值20%+

3️⃣ 开封传统制造业AI转型升级项目
   • 智能质检、预测性维护、生产优化
   • 预计提升生产效率30%+

---

💡 报告特色:

✨ 数据支撑 - 基于每日AI资讯数据
📊 结构化分析 - 分类清晰、层次分明
🎯 地方聚焦 - 特别关注开封市发展机遇
📈 可操作建议 - 提供具体实施路径
🔍 深度洞察 - 超越表面信息，挖掘深层价值

---

📞 点击上方链接查看完整报告，获取详细分析和建议！
"""
        
        return message
    
    def send_to_wechat(self, message: str) -> bool:
        if not self.webhook_url:
            print("未配置微信webhook URL")
            return False
        
        try:
            data = {
                "msgtype": "text",
                "text": {
                    "content": message
                }
            }
            
            response = requests.post(
                self.webhook_url,
                json=data,
                headers={'Content-Type': 'application/json'}
            )
            
            if response.status_code == 200:
                result = response.json()
                if result.get('errcode') == 0:
                    print("微信消息发送成功")
                    return True
                else:
                    print(f"微信消息发送失败: {result.get('errmsg')}")
                    return False
            else:
                print(f"微信消息发送失败: {response.status_code}")
                return False
        except Exception as e:
            print(f"发送微信消息时出错: {e}")
            return False
    
    def send_news_summary(self, data: Dict) -> bool:
        message = self.format_news_summary_message(data)
        return self.send_to_wechat(message)
    
    def send_analysis_report(self, urls: Dict) -> bool:
        message = self.format_analysis_report_message(urls)
        return self.send_to_wechat(message)

def run_full_pipeline():
    print("=" * 60)
    print("  AI资讯日报 - 完整处理流程")
    print("=" * 60)
    print()
    
    scraper = AIWebsiteScraper()
    result = scraper.scrape_daily_news()
    
    if 'error' in result:
        print(f"抓取失败: {result['error']}")
        return
    
    filename = scraper.save_to_json(result)
    print(f"\n✅ 抓取完成！共获取 {result['total_news']} 条新闻")
    
    print("\n" + "=" * 60)
    print("  开始深度分析...")
    print("=" * 60)
    print()
    
    analyzer = NewsAnalyzer()
    analyzer.load_news_data(filename)
    analysis = analyzer.generate_full_analysis()
    analysis_file = analyzer.save_analysis(analysis)
    
    print(f"\n✅ 分析完成！分析结果已保存")
    
    print("\n" + "=" * 60)
    print("  生成报告...")
    print("=" * 60)
    print()
    
    generator = ReportGenerator()
    generator.load_analysis()
    
    html = generator.generate_html_report()
    html_file = generator.save_html_report(html)
    
    md = generator.generate_markdown_report()
    md_file = generator.save_markdown_report(md)
    
    print(f"\n✅ 报告生成完成！")
    print(f"   HTML报告: {html_file}")
    print(f"   Markdown报告: {md_file}")
    
    print("\n" + "=" * 60)
    print("  上传报告...")
    print("=" * 60)
    print()
    
    uploader = ReportUploader()
    urls = uploader.upload_to_github_pages(html_file, md_file)
    
    if urls['success']:
        print(f"\n✅ {urls['message']}")
        print(f"   HTML链接: {urls['html_url']}")
        print(f"   Markdown链接: {urls['md_url']}")
    else:
        print(f"\n❌ {urls['message']}")
        print(f"   使用本地路径:")
        print(f"   HTML: {urls['html_url']}")
        print(f"   Markdown: {urls['md_url']}")
    
    print("\n" + "=" * 60)
    print("  发送微信通知...")
    print("=" * 60)
    print()
    
    notifier = WeChatNotifier()
    success = notifier.send_analysis_report(urls)
    
    if success:
        print("\n✅ 微信通知发送成功！")
    else:
        print("\n❌ 微信通知发送失败！")
    
    print("\n" + "=" * 60)
    print("  流程完成！")
    print("=" * 60)
    print(f"  总耗时: {time.time() - start_time:.2f}秒")
    print()

def schedule_task():
    schedule.every().day.at("13:00").do(run_full_pipeline)
    
    print("定时任务已启动，将在每天下午1点运行完整流程")
    print("流程包括: 抓取 -> 分析 -> 生成报告 -> 上传 -> 发送微信")
    print("按 Ctrl+C 停止程序")
    print()
    
    while True:
        schedule.run_pending()
        time.sleep(60)

if __name__ == "__main__":
    import sys
    
    start_time = time.time()
    
    if len(sys.argv) > 1:
        command = sys.argv[1]
        
        if command == "run":
            run_full_pipeline()
        elif command == "scrape":
            scraper = AIWebsiteScraper()
            result = scraper.scrape_daily_news()
            if 'error' not in result:
                scraper.save_to_json(result)
                notifier = WeChatNotifier()
                notifier.send_news_summary(result)
        elif command == "analyze":
            analyzer = NewsAnalyzer()
            analyzer.load_news_data()
            analysis = analyzer.generate_full_analysis()
            analyzer.save_analysis(analysis)
        elif command == "report":
            generator = ReportGenerator()
            generator.load_analysis()
            html = generator.generate_html_report()
            generator.save_html_report(html)
            md = generator.generate_markdown_report()
            generator.save_markdown_report(md)
        elif command == "upload":
            uploader = ReportUploader()
            today = datetime.now().strftime('%Y%m%d')
            html_file = f"ai_news_report_{today}.html"
            md_file = f"ai_news_report_{today}.md"
            urls = uploader.upload_to_github_pages(html_file, md_file)
            print(json.dumps(urls, ensure_ascii=False, indent=2))
    else:
        schedule_task()
