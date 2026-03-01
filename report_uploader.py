import os
import json
import requests
from datetime import datetime
from typing import Dict, Optional

class ReportUploader:
    def __init__(self, github_token: Optional[str] = None, repo_owner: Optional[str] = None, repo_name: Optional[str] = None):
        self.github_token = github_token or os.getenv('GITHUB_TOKEN')
        self.repo_owner = repo_owner or os.getenv('GITHUB_REPO_OWNER')
        self.repo_name = repo_name or os.getenv('GITHUB_REPO_NAME')
    
    def upload_to_github_pages(self, html_file: str, md_file: str) -> Dict[str, str]:
        if not self.github_token or not self.repo_owner or not self.repo_name:
            return {
                'success': False,
                'html_url': '',
                'md_url': '',
                'message': '未配置GitHub信息，请配置GITHUB_TOKEN、GITHUB_REPO_OWNER、GITHUB_REPO_NAME'
            }
        
        try:
            base_url = f"https://api.github.com/repos/{self.repo_owner}/{self.repo_name}/contents/reports"
            
            today = datetime.now().strftime('%Y%m%d')
            html_filename = f"report_{today}.html"
            md_filename = f"report_{today}.md"
            
            with open(html_file, 'r', encoding='utf-8') as f:
                html_content = f.read()
            
            with open(md_file, 'r', encoding='utf-8') as f:
                md_content = f.read()
            
            headers = {
                'Authorization': f'token {self.github_token}',
                'Accept': 'application/vnd.github.v3+json'
            }
            
            html_url = self._upload_file_to_github(base_url, html_filename, html_content, headers)
            md_url = self._upload_file_to_github(base_url, md_filename, md_content, headers)
            
            if html_url and md_url:
                return {
                    'success': True,
                    'html_url': html_url,
                    'md_url': md_url,
                    'message': '报告已成功上传到GitHub Pages',
                    'platform': 'GitHub Pages'
                }
            else:
                return {
                    'success': False,
                    'html_url': '',
                    'md_url': '',
                    'message': '上传失败'
                }
                
        except Exception as e:
            print(f"上传到GitHub时出错: {e}")
            return {
                'success': False,
                'html_url': '',
                'md_url': '',
                'message': f'上传失败: {str(e)}'
            }
    
    def _upload_file_to_github(self, base_url: str, filename: str, content: str, headers: Dict) -> Optional[str]:
        try:
            url = f"{base_url}/{filename}"
            
            data = {
                'message': f'Update report {filename}',
                'content': content,
                'branch': 'gh-pages'
            }
            
            response = requests.get(url, headers=headers)
            
            if response.status_code == 200:
                file_info = response.json()
                data['sha'] = file_info['sha']
            
            response = requests.put(url, json=data, headers=headers)
            
            if response.status_code in [200, 201]:
                return f"https://{self.repo_owner}.github.io/{self.repo_name}/reports/{filename}"
            else:
                print(f"上传 {filename} 失败: {response.status_code} - {response.text}")
                return None
                
        except Exception as e:
            print(f"上传文件 {filename} 时出错: {e}")
            return None
    
    def upload_to_github_gist(self, html_file: str, md_file: str) -> Dict[str, str]:
        if not self.github_token:
            return {
                'success': False,
                'html_url': '',
                'md_url': '',
                'message': '未配置GitHub Token'
            }
        
        try:
            today = datetime.now().strftime('%Y%m%d')
            
            with open(html_file, 'r', encoding='utf-8') as f:
                html_content = f.read()
            
            with open(md_file, 'r', encoding='utf-8') as f:
                md_content = f.read()
            
            headers = {
                'Authorization': f'token {self.github_token}',
                'Accept': 'application/vnd.github.v3+json'
            }
            
            gist_data = {
                'description': f'AI资讯日报分析报告 - {today}',
                'public': True,
                'files': {
                    f'report_{today}.html': {
                        'content': html_content
                    },
                    f'report_{today}.md': {
                        'content': md_content
                    }
                }
            }
            
            response = requests.post(
                'https://api.github.com/gists',
                json=gist_data,
                headers=headers
            )
            
            if response.status_code == 201:
                gist_info = response.json()
                html_url = gist_info['files'][f'report_{today}.html']['raw_url']
                md_url = gist_info['files'][f'report_{today}.md']['raw_url']
                
                return {
                    'success': True,
                    'html_url': html_url,
                    'md_url': md_url,
                    'message': '报告已成功上传到GitHub Gist',
                    'platform': 'GitHub Gist'
                }
            else:
                return {
                    'success': False,
                    'html_url': '',
                    'md_url': '',
                    'message': f'上传失败: {response.status_code}'
                }
                
        except Exception as e:
            print(f"上传到Gist时出错: {e}")
            return {
                'success': False,
                'html_url': '',
                'md_url': '',
                'message': f'上传失败: {str(e)}'
            }
    
    def generate_local_urls(self, html_file: str, md_file: str) -> Dict[str, str]:
        html_abs = os.path.abspath(html_file)
        md_abs = os.path.abspath(md_file)
        
        return {
            'success': True,
            'html_url': f"file:///{html_abs}",
            'md_url': f"file:///{md_abs}",
            'message': '使用本地文件路径',
            'platform': '本地文件'
        }
    
    def generate_report_summary(self, urls: Dict) -> str:
        platform = urls.get('platform', '本地文件')
        platform_emoji = '📁' if platform == '本地文件' else '🌐'
        
        summary = f"""📊 AI资讯日报深度分析报告

📅 报告日期: {datetime.now().strftime('%Y-%m-%d')}
⏰ 生成时间: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}

{platform_emoji} 在线访问方式: {platform}

📖 查看完整报告:

🌐 HTML网页版:
{urls['html_url']}

📝 Markdown文档版:
{urls['md_url']}

---

本报告包含以下内容:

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

📞 如有问题或建议，请联系系统管理员
"""
        
        return summary

if __name__ == "__main__":
    uploader = ReportUploader()
    
    today = datetime.now().strftime('%Y%m%d')
    html_file = f"ai_news_report_{today}.html"
    md_file = f"ai_news_report_{today}.md"
    
    if os.path.exists(html_file) and os.path.exists(md_file):
        print("=" * 60)
        print("  选择在线分享方式")
        print("=" * 60)
        print()
        print("1. GitHub Pages (推荐，永久在线)")
        print("2. GitHub Gist (简单快速，临时分享)")
        print("3. 本地文件 (仅本机访问)")
        print()
        
        choice = input("请选择分享方式 (1/2/3): ").strip()
        
        urls = {}
        
        if choice == "1":
            urls = uploader.upload_to_github_pages(html_file, md_file)
        elif choice == "2":
            urls = uploader.upload_to_github_gist(html_file, md_file)
        else:
            urls = uploader.generate_local_urls(html_file, md_file)
        
        summary = uploader.generate_report_summary(urls)
        print(summary)
    else:
        print(f"错误: 报告文件不存在")
        print(f"请先运行 report_generator.py 生成报告")
