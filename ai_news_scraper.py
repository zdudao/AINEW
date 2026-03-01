import requests
from bs4 import BeautifulSoup
from datetime import datetime
import json
import time
from typing import List, Dict
import re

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

def main():
    scraper = AIWebsiteScraper()
    result = scraper.scrape_daily_news()
    
    if 'error' not in result:
        filename = scraper.save_to_json(result)
        print(f"\n抓取完成！共获取 {result['total_news']} 条新闻")
    else:
        print(f"抓取失败: {result['error']}")

if __name__ == "__main__":
    main()
