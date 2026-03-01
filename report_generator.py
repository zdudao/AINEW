import json
from datetime import datetime
from typing import Dict
import os

class ReportGenerator:
    def __init__(self):
        self.analysis_data = None
    
    def load_analysis(self, json_file: str = None) -> Dict:
        if json_file is None:
            today = datetime.now().strftime('%Y%m%d')
            json_file = f"ai_news_analysis_{today}.json"
        
        if not os.path.exists(json_file):
            raise FileNotFoundError(f"分析数据文件不存在: {json_file}")
        
        with open(json_file, 'r', encoding='utf-8') as f:
            self.analysis_data = json.load(f)
        
        print(f"已加载分析数据: {json_file}")
        return self.analysis_data
    
    def generate_html_report(self) -> str:
        if not self.analysis_data:
            raise ValueError("请先加载分析数据")
        
        html = f"""<!DOCTYPE html>
<html lang="zh-CN">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>AI资讯日报深度分析报告 - {self.analysis_data['date']}</title>
    <style>
        * {{
            margin: 0;
            padding: 0;
            box-sizing: border-box;
        }}
        
        body {{
            font-family: 'Microsoft YaHei', 'SimSun', Arial, sans-serif;
            line-height: 1.6;
            color: #333;
            background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
            padding: 20px;
        }}
        
        .container {{
            max-width: 1200px;
            margin: 0 auto;
            background: white;
            border-radius: 10px;
            box-shadow: 0 10px 30px rgba(0,0,0,0.3);
            overflow: hidden;
        }}
        
        .header {{
            background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
            color: white;
            padding: 40px 30px;
            text-align: center;
        }}
        
        .header h1 {{
            font-size: 2.5em;
            margin-bottom: 10px;
            text-shadow: 2px 2px 4px rgba(0,0,0,0.2);
        }}
        
        .header .meta {{
            font-size: 1.1em;
            opacity: 0.9;
        }}
        
        .content {{
            padding: 40px 30px;
        }}
        
        .section {{
            margin-bottom: 50px;
        }}
        
        .section-title {{
            font-size: 2em;
            color: #667eea;
            border-bottom: 3px solid #667eea;
            padding-bottom: 10px;
            margin-bottom: 30px;
            display: flex;
            align-items: center;
        }}
        
        .section-title::before {{
            content: '📊';
            margin-right: 10px;
        }}
        
        .subsection {{
            margin-bottom: 30px;
            padding: 20px;
            background: #f8f9fa;
            border-left: 4px solid #667eea;
            border-radius: 5px;
        }}
        
        .subsection-title {{
            font-size: 1.4em;
            color: #764ba2;
            margin-bottom: 15px;
            font-weight: bold;
        }}
        
        .item {{
            margin-bottom: 20px;
            padding: 15px;
            background: white;
            border-radius: 5px;
            box-shadow: 0 2px 5px rgba(0,0,0,0.1);
        }}
        
        .item-title {{
            font-size: 1.2em;
            color: #333;
            margin-bottom: 10px;
            font-weight: bold;
        }}
        
        .item-content {{
            color: #666;
            margin-bottom: 10px;
        }}
        
        .tag {{
            display: inline-block;
            padding: 5px 12px;
            margin: 5px 5px 5px 0;
            background: #667eea;
            color: white;
            border-radius: 15px;
            font-size: 0.9em;
        }}
        
        .impact-list {{
            list-style: none;
            padding: 0;
        }}
        
        .impact-list li {{
            padding: 8px 0;
            padding-left: 20px;
            position: relative;
        }}
        
        .impact-list li::before {{
            content: '✓';
            position: absolute;
            left: 0;
            color: #667eea;
            font-weight: bold;
        }}
        
        .opportunity-card {{
            background: linear-gradient(135deg, #f093fb 0%, #f5576c 100%);
            color: white;
            padding: 20px;
            border-radius: 8px;
            margin-bottom: 20px;
        }}
        
        .opportunity-card h4 {{
            margin-bottom: 10px;
            font-size: 1.3em;
        }}
        
        .project-card {{
            background: linear-gradient(135deg, #4facfe 0%, #00f2fe 100%);
            color: white;
            padding: 25px;
            border-radius: 10px;
            margin-bottom: 25px;
            box-shadow: 0 5px 15px rgba(79, 172, 254, 0.3);
        }}
        
        .project-card h3 {{
            margin-bottom: 15px;
            font-size: 1.5em;
            text-shadow: 1px 1px 2px rgba(0,0,0,0.2);
        }}
        
        .project-card .meta {{
            display: flex;
            gap: 15px;
            margin-bottom: 15px;
            flex-wrap: wrap;
        }}
        
        .project-card .meta-item {{
            background: rgba(255,255,255,0.2);
            padding: 5px 12px;
            border-radius: 15px;
            font-size: 0.9em;
        }}
        
        .project-card ul {{
            list-style: none;
            padding: 0;
        }}
        
        .project-card li {{
            padding: 8px 0;
            padding-left: 20px;
            position: relative;
        }}
        
        .project-card li::before {{
            content: '→';
            position: absolute;
            left: 0;
            color: #fff;
            font-weight: bold;
        }}
        
        .footer {{
            background: #333;
            color: white;
            text-align: center;
            padding: 30px;
            margin-top: 40px;
        }}
        
        @media (max-width: 768px) {{
            .container {{
                margin: 10px;
                border-radius: 5px;
            }}
            
            .content {{
                padding: 20px 15px;
            }}
            
            .section-title {{
                font-size: 1.5em;
            }}
            
            .project-card .meta {{
                flex-direction: column;
            }}
        }}
    </style>
</head>
<body>
    <div class="container">
        <div class="header">
            <h1>AI资讯日报深度分析报告</h1>
            <div class="meta">
                <p>📅 报告日期: {self.analysis_data['date']}</p>
                <p>⏰ 分析时间: {self.analysis_data['analysis_time']}</p>
                <p>📊 新闻总数: {self.analysis_data['total_news']}</p>
            </div>
        </div>
        
        <div class="content">
"""
        
        categories = self.analysis_data.get('categories_analysis', {})
        
        if '产品与功能更新' in categories:
            html += self._generate_product_section(categories['产品与功能更新'])
        
        if '前沿研究' in categories:
            html += self._generate_research_section(categories['前沿研究'])
        
        if '行业展望与社会影响' in categories:
            html += self._generate_industry_section(categories['行业展望与社会影响'])
        
        html += """
        </div>
        
        <div class="footer">
            <p>© 2026 AI资讯日报分析系统 | 深度洞察AI发展趋势</p>
            <p>本报告基于AI资讯日报内容生成，仅供参考</p>
        </div>
    </div>
</body>
</html>
"""
        
        return html
    
    def _generate_product_section(self, data: Dict) -> str:
        html = f"""
        <div class="section">
            <h2 class="section-title">产品与功能更新分析</h2>
            <p class="tag">共 {data['total_count']} 条更新</p>
            
            <div class="subsection">
                <h3 class="subsection-title">📱 三四线城市影响分析</h3>
"""
        
        for impact in data.get('tier3_city_impact', []):
            html += f"""
                <div class="item">
                    <h4 class="item-title">{impact['title']}</h4>
                    <div class="item-content">
                        <p><strong>直接影响:</strong></p>
                        <ul class="impact-list">
"""
            for direct in impact.get('direct_impact', []):
                html += f"                            <li>{direct}</li>\n"
            
            html += """                        </ul>
                        <p><strong>间接影响:</strong></p>
                        <ul class="impact-list">
"""
            for indirect in impact.get('indirect_impact', []):
                html += f"                            <li>{indirect}</li>\n"
            
            html += """                        </ul>
                    </div>
                </div>
"""
        
        html += """
            </div>
            
            <div class="subsection">
                <h3 class="subsection-title">🔮 未来3-5年影响预测</h3>
"""
        
        for future in data.get('future_3_5_years', []):
            html += f"""
                <div class="item">
                    <h4 class="item-title">{future['title']}</h4>
                    <div class="item-content">
"""
            if future.get('social_changes'):
                html += f"                        <p><strong>社会变化:</strong> {', '.join(future['social_changes'])}</p>\n"
            if future.get('economic_changes'):
                html += f"                        <p><strong>经济变化:</strong> {', '.join(future['economic_changes'])}</p>\n"
            if future.get('lifestyle_changes'):
                html += f"                        <p><strong>生活方式变化:</strong> {', '.join(future['lifestyle_changes'])}</p>\n"
            
            html += """                    </div>
                </div>
"""
        
        html += """
            </div>
            
            <div class="subsection">
                <h3 class="subsection-title">💼 商业机遇分析</h3>
"""
        
        for opp in data.get('business_opportunities', []):
            html += f"""
                <div class="opportunity-card">
                    <h4>{opp['title']}</h4>
                    <p><strong>市场空白点:</strong> {', '.join(opp.get('market_gaps', []))}</p>
                    <p><strong>竞争优势:</strong> {', '.join(opp.get('competitive_advantages', []))}</p>
                    <p><strong>商业模式:</strong> {', '.join(opp.get('business_models', []))}</p>
                </div>
"""
        
        html += """
            </div>
            
            <div class="subsection">
                <h3 class="subsection-title">👥 参与门槛分析</h3>
"""
        
        for part in data.get('participation_analysis', []):
            html += f"""
                <div class="item">
                    <h4 class="item-title">{part['title']}</h4>
                    <div class="item-content">
                        <p><strong>入门门槛:</strong> {part['entry_barrier']}</p>
                        <p><strong>难度等级:</strong> {part['difficulty_level']}</p>
                        <p><strong>参与方式:</strong></p>
                        <ul class="impact-list">
"""
            for method in part.get('participation_methods', []):
                html += f"                            <li>{method}</li>\n"
            
            html += """                        </ul>
                    </div>
                </div>
"""
        
        html += """
            </div>
        </div>
"""
        
        return html
    
    def _generate_research_section(self, data: Dict) -> str:
        html = f"""
        <div class="section">
            <h2 class="section-title">前沿研究分析</h2>
            <p class="tag">共 {data['total_count']} 项研究</p>
            
            <div class="subsection">
                <h3 class="subsection-title">🔬 关键研究成果</h3>
"""
        
        for research in data.get('key_research', []):
            html += f"""
                <div class="item">
                    <h4 class="item-title">{research['title']}</h4>
                    <p class="item-content">{research['summary']}</p>
                    <p><a href="{research['url']}" target="_blank" style="color: #667eea;">📖 查看详情</a></p>
                </div>
"""
        
        html += """
            </div>
            
            <div class="subsection">
                <h3 class="subsection-title">📱 三四线城市影响分析</h3>
"""
        
        for impact in data.get('tier3_city_impact', []):
            html += f"""
                <div class="item">
                    <h4 class="item-title">{impact['title']}</h4>
                    <div class="item-content">
                        <p><strong>直接影响:</strong> {', '.join(impact.get('direct_impact', []))}</p>
                        <p><strong>间接影响:</strong> {', '.join(impact.get('indirect_impact', []))}</p>
                    </div>
                </div>
"""
        
        html += """
            </div>
            
            <div class="subsection">
                <h3 class="subsection-title">💼 商业机遇分析</h3>
"""
        
        for opp in data.get('business_opportunities', []):
            html += f"""
                <div class="opportunity-card">
                    <h4>{opp['title']}</h4>
                    <p><strong>市场空白点:</strong> {', '.join(opp.get('market_gaps', []))}</p>
                    <p><strong>竞争优势:</strong> {', '.join(opp.get('competitive_advantages', []))}</p>
                    <p><strong>商业模式:</strong> {', '.join(opp.get('business_models', []))}</p>
                </div>
"""
        
        html += """
            </div>
        </div>
"""
        
        return html
    
    def _generate_industry_section(self, data: Dict) -> str:
        html = f"""
        <div class="section">
            <h2 class="section-title">行业展望与社会影响分析</h2>
            <p class="tag">共 {data['total_count']} 条动态</p>
            
            <div class="subsection">
                <h3 class="subsection-title">🌏 河南省整体影响</h3>
"""
        
        for impact in data.get('henan_impact', []):
            html += f"""
                <div class="item">
                    <h4 class="item-title">{impact['title']}</h4>
                    <div class="item-content">
                        <p><strong>整体影响:</strong> {', '.join(impact.get('overall_impact', []))}</p>
                        <p><strong>政策适应性:</strong> {', '.join(impact.get('policy_alignment', []))}</p>
                    </div>
                </div>
"""
        
        html += """
            </div>
            
            <div class="subsection">
                <h3 class="subsection-title">🏙️ 郑州市具体影响</h3>
"""
        
        for impact in data.get('zhengzhou_impact', []):
            html += f"""
                <div class="item">
                    <h4 class="item-title">{impact['title']}</h4>
                    <div class="item-content">
                        <p><strong>具体影响:</strong> {', '.join(impact.get('specific_impact', []))}</p>
                    </div>
                </div>
"""
        
        html += """
            </div>
            
            <div class="subsection">
                <h3 class="subsection-title">🏛️ 开封市项目拓展方向</h3>
"""
        
        for project in data.get('project_recommendations', []):
            html += f"""
                <div class="project-card">
                    <h3>{project['project_name']}</h3>
                    <div class="meta">
                        <span class="meta-item">📋 政策适应性: {project['policy_adaptability']}</span>
                        <span class="meta-item">📈 市场需求: {project['market_demand']}</span>
                        <span class="meta-item">⚙️ 实施难度: {project['implementation_difficulty']}</span>
                    </div>
                    <p><strong>项目背景:</strong> {project.get('background', '')}</p>
                    <p><strong>具体方向:</strong></p>
                    <ul>
"""
            for direction in project.get('specific_directions', []):
                html += f"                        <li>{direction}</li>\n"
            
            html += f"""                    </ul>
                    <p><strong>经济贡献:</strong> {project['economic_contribution']}</p>
                    <p><strong>民生影响:</strong> {project['livelihood_impact']}</p>
                    <p><strong>资源优势:</strong> {project['resource_advantage']}</p>
                    <p><strong>实施路径:</strong></p>
                    <ul>
"""
            for path in project.get('implementation_path', []):
                html += f"                        <li>{path}</li>\n"
            
            html += """                    </ul>
                </div>
"""
        
        html += """
            </div>
        </div>
"""
        
        return html
    
    def generate_markdown_report(self) -> str:
        if not self.analysis_data:
            raise ValueError("请先加载分析数据")
        
        md = f"""# AI资讯日报深度分析报告

> 报告日期: {self.analysis_data['date']}  
> 分析时间: {self.analysis_data['analysis_time']}  
> 新闻总数: {self.analysis_data['total_news']}

---

## 目录

1. [产品与功能更新分析](#产品与功能更新分析)
2. [前沿研究分析](#前沿研究分析)
3. [行业展望与社会影响分析](#行业展望与社会影响分析)

---

"""
        
        categories = self.analysis_data.get('categories_analysis', {})
        
        if '产品与功能更新' in categories:
            md += self._generate_product_md(categories['产品与功能更新'])
        
        if '前沿研究' in categories:
            md += self._generate_research_md(categories['前沿研究'])
        
        if '行业展望与社会影响' in categories:
            md += self._generate_industry_md(categories['行业展望与社会影响'])
        
        md += """
---

## 免责声明

本报告基于AI资讯日报内容生成，仅供参考。实际投资和决策请结合当地实际情况进行。

---

**© 2026 AI资讯日报分析系统**
"""
        
        return md
    
    def _generate_product_md(self, data: Dict) -> str:
        md = f"""## 产品与功能更新分析

**共 {data['total_count']} 条更新**

### 📱 三四线城市影响分析

"""
        
        for impact in data.get('tier3_city_impact', []):
            md += f"#### {impact['title']}\n\n"
            md += f"- **直接影响:** {', '.join(impact.get('direct_impact', []))}\n"
            md += f"- **间接影响:** {', '.join(impact.get('indirect_impact', []))}\n\n"
        
        md += """### 🔮 未来3-5年影响预测

"""
        
        for future in data.get('future_3_5_years', []):
            md += f"#### {future['title']}\n\n"
            if future.get('social_changes'):
                md += f"- **社会变化:** {', '.join(future['social_changes'])}\n"
            if future.get('economic_changes'):
                md += f"- **经济变化:** {', '.join(future['economic_changes'])}\n"
            if future.get('lifestyle_changes'):
                md += f"- **生活方式变化:** {', '.join(future['lifestyle_changes'])}\n"
            md += "\n"
        
        md += """### 💼 商业机遇分析

"""
        
        for opp in data.get('business_opportunities', []):
            md += f"#### {opp['title']}\n\n"
            md += f"- **市场空白点:** {', '.join(opp.get('market_gaps', []))}\n"
            md += f"- **竞争优势:** {', '.join(opp.get('competitive_advantages', []))}\n"
            md += f"- **商业模式:** {', '.join(opp.get('business_models', []))}\n\n"
        
        md += """### 👥 参与门槛分析

"""
        
        for part in data.get('participation_analysis', []):
            md += f"#### {part['title']}\n\n"
            md += f"- **入门门槛:** {part['entry_barrier']}\n"
            md += f"- **难度等级:** {part['difficulty_level']}\n"
            md += f"- **参与方式:**\n"
            for method in part.get('participation_methods', []):
                md += f"  - {method}\n"
            md += "\n"
        
        md += "---\n\n"
        
        return md
    
    def _generate_research_md(self, data: Dict) -> str:
        md = f"""## 前沿研究分析

**共 {data['total_count']} 项研究**

### 🔬 关键研究成果

"""
        
        for research in data.get('key_research', []):
            md += f"#### {research['title']}\n\n"
            md += f"{research['summary']}\n\n"
            md += f"[📖 查看详情]({research['url']})\n\n"
        
        md += """### 📱 三四线城市影响分析

"""
        
        for impact in data.get('tier3_city_impact', []):
            md += f"#### {impact['title']}\n\n"
            md += f"- **直接影响:** {', '.join(impact.get('direct_impact', []))}\n"
            md += f"- **间接影响:** {', '.join(impact.get('indirect_impact', []))}\n\n"
        
        md += """### 💼 商业机遇分析

"""
        
        for opp in data.get('business_opportunities', []):
            md += f"#### {opp['title']}\n\n"
            md += f"- **市场空白点:** {', '.join(opp.get('market_gaps', []))}\n"
            md += f"- **竞争优势:** {', '.join(opp.get('competitive_advantages', []))}\n"
            md += f"- **商业模式:** {', '.join(opp.get('business_models', []))}\n\n"
        
        md += "---\n\n"
        
        return md
    
    def _generate_industry_md(self, data: Dict) -> str:
        md = f"""## 行业展望与社会影响分析

**共 {data['total_count']} 条动态**

### 🌏 河南省整体影响

"""
        
        for impact in data.get('henan_impact', []):
            md += f"#### {impact['title']}\n\n"
            md += f"- **整体影响:** {', '.join(impact.get('overall_impact', []))}\n"
            md += f"- **政策适应性:** {', '.join(impact.get('policy_alignment', []))}\n\n"
        
        md += """### 🏙️ 郑州市具体影响

"""
        
        for impact in data.get('zhengzhou_impact', []):
            md += f"#### {impact['title']}\n\n"
            md += f"- **具体影响:** {', '.join(impact.get('specific_impact', []))}\n\n"
        
        md += """### 🏛️ 开封市项目拓展方向

"""
        
        for project in data.get('project_recommendations', []):
            md += f"""#### {project['project_name']}

**项目背景:** {project.get('background', '')}

**具体方向:**
"""
            for direction in project.get('specific_directions', []):
                md += f"- {direction}\n"
            
            md += f"""
**评估指标:**
- 📋 政策适应性: {project['policy_adaptability']}
- 📈 市场需求: {project['market_demand']}
- ⚙️ 实施难度: {project['implementation_difficulty']}

**预期效益:**
- 💰 经济贡献: {project['economic_contribution']}
- 👨 民生影响: {project['livelihood_impact']}

**资源优势:** {project['resource_advantage']}

**实施路径:**
"""
            for path in project.get('implementation_path', []):
                md += f"{path}\n"
            
            md += "\n---\n\n"
        
        return md
    
    def save_html_report(self, html: str, filename: str = None) -> str:
        if filename is None:
            today = datetime.now().strftime('%Y%m%d')
            filename = f"ai_news_report_{today}.html"
        
        with open(filename, 'w', encoding='utf-8') as f:
            f.write(html)
        
        print(f"HTML报告已保存到 {filename}")
        return filename
    
    def save_markdown_report(self, md: str, filename: str = None) -> str:
        if filename is None:
            today = datetime.now().strftime('%Y%m%d')
            filename = f"ai_news_report_{today}.md"
        
        with open(filename, 'w', encoding='utf-8') as f:
            f.write(md)
        
        print(f"Markdown报告已保存到 {filename}")
        return filename

if __name__ == "__main__":
    generator = ReportGenerator()
    
    generator.load_analysis()
    
    html = generator.generate_html_report()
    html_file = generator.save_html_report(html)
    
    md = generator.generate_markdown_report()
    md_file = generator.save_markdown_report(md)
    
    print(f"\n报告生成完成！")
    print(f"HTML报告: {html_file}")
    print(f"Markdown报告: {md_file}")
