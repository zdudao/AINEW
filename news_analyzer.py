import json
from datetime import datetime
from typing import List, Dict, Any
import requests
from bs4 import BeautifulSoup
import os

class NewsAnalyzer:
    def __init__(self):
        self.news_data = None
        self.analysis_result = {}
    
    def load_news_data(self, json_file: str = None) -> Dict:
        if json_file is None:
            today = datetime.now().strftime('%Y%m%d')
            json_file = f"ai_news_{today}.json"
        
        if not os.path.exists(json_file):
            raise FileNotFoundError(f"新闻数据文件不存在: {json_file}")
        
        with open(json_file, 'r', encoding='utf-8') as f:
            self.news_data = json.load(f)
        
        print(f"已加载新闻数据: {json_file}")
        return self.news_data
    
    def categorize_news(self) -> Dict[str, List[Dict]]:
        if not self.news_data:
            raise ValueError("请先加载新闻数据")
        
        categories = {}
        for news in self.news_data.get('news', []):
            category = news.get('category', '未分类')
            if category not in categories:
                categories[category] = []
            categories[category].append(news)
        
        return categories
    
    def analyze_product_updates(self, news_list: List[Dict]) -> Dict:
        analysis = {
            'category': '产品与功能更新',
            'total_count': len(news_list),
            'key_products': [],
            'tier3_city_impact': [],
            'future_3_5_years': [],
            'business_opportunities': [],
            'participation_analysis': []
        }
        
        for news in news_list:
            title = news.get('title', '')
            description = news.get('description', '')
            url = news.get('url', '')
            
            analysis['key_products'].append({
                'title': title,
                'url': url,
                'summary': description[:100] + '...' if len(description) > 100 else description
            })
            
            impact_analysis = self._analyze_tier3_city_impact(title, description)
            if impact_analysis:
                analysis['tier3_city_impact'].append(impact_analysis)
            
            future_analysis = self._analyze_future_impact(title, description)
            if future_analysis:
                analysis['future_3_5_years'].append(future_analysis)
            
            opportunity_analysis = self._analyze_business_opportunity(title, description)
            if opportunity_analysis:
                analysis['business_opportunities'].append(opportunity_analysis)
            
            participation_analysis = self._analyze_participation(title, description)
            if participation_analysis:
                analysis['participation_analysis'].append(participation_analysis)
        
        return analysis
    
    def analyze_frontier_research(self, news_list: List[Dict]) -> Dict:
        analysis = {
            'category': '前沿研究',
            'total_count': len(news_list),
            'key_research': [],
            'tier3_city_impact': [],
            'future_3_5_years': [],
            'business_opportunities': [],
            'participation_analysis': []
        }
        
        for news in news_list:
            title = news.get('title', '')
            description = news.get('description', '')
            url = news.get('url', '')
            
            analysis['key_research'].append({
                'title': title,
                'url': url,
                'summary': description[:100] + '...' if len(description) > 100 else description
            })
            
            impact_analysis = self._analyze_tier3_city_impact(title, description)
            if impact_analysis:
                analysis['tier3_city_impact'].append(impact_analysis)
            
            future_analysis = self._analyze_future_impact(title, description)
            if future_analysis:
                analysis['future_3_5_years'].append(future_analysis)
            
            opportunity_analysis = self._analyze_business_opportunity(title, description)
            if opportunity_analysis:
                analysis['business_opportunities'].append(opportunity_analysis)
        
        return analysis
    
    def analyze_industry_outlook(self, news_list: List[Dict]) -> Dict:
        analysis = {
            'category': '行业展望与社会影响',
            'total_count': len(news_list),
            'key_trends': [],
            'henan_impact': [],
            'zhengzhou_impact': [],
            'kaifeng_impact': [],
            'project_recommendations': []
        }
        
        for news in news_list:
            title = news.get('title', '')
            description = news.get('description', '')
            url = news.get('url', '')
            
            analysis['key_trends'].append({
                'title': title,
                'url': url,
                'summary': description[:100] + '...' if len(description) > 100 else description
            })
            
            henan_impact = self._analyze_henan_impact(title, description)
            if henan_impact:
                analysis['henan_impact'].append(henan_impact)
            
            zhengzhou_impact = self._analyze_zhengzhou_impact(title, description)
            if zhengzhou_impact:
                analysis['zhengzhou_impact'].append(zhengzhou_impact)
            
            kaifeng_projects = self._analyze_kaifeng_opportunities(title, description)
            if kaifeng_projects:
                analysis['kaifeng_impact'].extend(kaifeng_projects)
        
        analysis['project_recommendations'] = self._generate_kaifeng_project_recommendations(news_list)
        
        return analysis
    
    def _analyze_tier3_city_impact(self, title: str, description: str) -> Dict:
        impact = {
            'title': title,
            'direct_impact': [],
            'indirect_impact': []
        }
        
        keywords = {
            'AI': '人工智能工具普及',
            '智能体': 'AI代理应用',
            '算力': '计算资源需求',
            '大模型': '模型服务部署',
            '自动化': '生产效率提升',
            '数字化': '数字化转型',
            '云服务': '云基础设施',
            '开源': '技术门槛降低',
            '移动端': '移动应用开发'
        }
        
        for keyword, impact_type in keywords.items():
            if keyword in title or keyword in description:
                impact['direct_impact'].append(impact_type)
        
        if '基础设施' in description or '数据中心' in description:
            impact['indirect_impact'].append('电力需求增长')
            impact['indirect_impact'].append('网络带宽升级')
        
        if impact['direct_impact'] or impact['indirect_impact']:
            return impact
        
        return None
    
    def _analyze_future_impact(self, title: str, description: str) -> Dict:
        impact = {
            'title': title,
            'social_changes': [],
            'economic_changes': [],
            'lifestyle_changes': []
        }
        
        if '智能' in title or 'AI' in title:
            impact['social_changes'].append('人机协作成为常态')
            impact['economic_changes'].append('AI相关岗位需求激增')
            impact['lifestyle_changes'].append('智能助手普及')
        
        if '自动化' in description:
            impact['economic_changes'].append('传统岗位转型')
            impact['lifestyle_changes'].append('服务自动化')
        
        if '开源' in description:
            impact['social_changes'].append('技术民主化加速')
            impact['economic_changes'].append('创业门槛降低')
        
        if impact['social_changes'] or impact['economic_changes'] or impact['lifestyle_changes']:
            return impact
        
        return None
    
    def _analyze_business_opportunity(self, title: str, description: str) -> Dict:
        opportunity = {
            'title': title,
            'market_gaps': [],
            'competitive_advantages': [],
            'business_models': []
        }
        
        if '开源' in description:
            opportunity['market_gaps'].append('开源项目商业化服务')
            opportunity['competitive_advantages'].append('技术积累优势')
            opportunity['business_models'].append('开源+定制服务模式')
        
        if '智能体' in title or 'Agent' in title:
            opportunity['market_gaps'].append('垂直领域智能体应用')
            opportunity['competitive_advantages'].append('行业知识积累')
            opportunity['business_models'].append('SaaS+咨询服务')
        
        if '移动端' in description or '手机' in title:
            opportunity['market_gaps'].append('移动AI应用市场')
            opportunity['competitive_advantages'].append('本地化服务优势')
            opportunity['business_models'].append('应用+内容生态')
        
        if opportunity['market_gaps'] or opportunity['competitive_advantages']:
            return opportunity
        
        return None
    
    def _analyze_participation(self, title: str, description: str) -> Dict:
        participation = {
            'title': title,
            'entry_barrier': '中等',
            'difficulty_level': '中等',
            'participation_methods': []
        }
        
        if '开源' in description:
            participation['entry_barrier'] = '低'
            participation['difficulty_level'] = '低'
            participation['participation_methods'].append('参与开源项目贡献')
            participation['participation_methods'].append('基于开源项目开发商业应用')
        
        if 'API' in description or '接口' in description:
            participation['entry_barrier'] = '中等'
            participation['participation_methods'].append('调用API开发应用')
        
        if '智能体' in title:
            participation['entry_barrier'] = '中等偏高'
            participation['difficulty_level'] = '中等偏高'
            participation['participation_methods'].append('学习智能体开发技术')
            participation['participation_methods'].append('提供智能体训练数据')
        
        return participation
    
    def _analyze_henan_impact(self, title: str, description: str) -> Dict:
        impact = {
            'title': title,
            'overall_impact': [],
            'policy_alignment': []
        }
        
        if '算力' in description or '基础设施' in description:
            impact['overall_impact'].append('河南省算力基础设施建设需求')
            impact['policy_alignment'].append('符合河南省数字化转型战略')
        
        if '制造业' in description or '工业' in description:
            impact['overall_impact'].append('河南制造业智能化升级机遇')
            impact['policy_alignment'].append('符合河南制造业高质量发展政策')
        
        if '农业' in description:
            impact['overall_impact'].append('河南智慧农业发展机遇')
            impact['policy_alignment'].append('符合乡村振兴战略')
        
        if impact['overall_impact']:
            return impact
        
        return None
    
    def _analyze_zhengzhou_impact(self, title: str, description: str) -> Dict:
        impact = {
            'title': title,
            'specific_impact': []
        }
        
        if '数据中心' in description or '算力' in description:
            impact['specific_impact'].append('郑州国家数据中心集群建设机遇')
        
        if '交通' in description or '物流' in description:
            impact['specific_impact'].append('郑州智慧物流枢纽升级')
        
        if '制造业' in description:
            impact['specific_impact'].append('郑州制造业智能化改造')
        
        if impact['specific_impact']:
            return impact
        
        return None
    
    def _analyze_kaifeng_opportunities(self, title: str, description: str) -> List[Dict]:
        opportunities = []
        
        if '旅游' in description or '文化' in description:
            opportunities.append({
                'project_name': '开封智慧文旅项目',
                'description': '利用AI技术升级开封文旅体验',
                'policy_adaptability': '高',
                'market_demand': '高',
                'implementation_difficulty': '中等',
                'economic_contribution': '提升旅游收入，创造就业',
                'livelihood_impact': '改善游客体验，增加本地收入'
            })
        
        if '农业' in description or '乡村' in description:
            opportunities.append({
                'project_name': '开封智慧农业示范项目',
                'description': 'AI赋能开封特色农业',
                'policy_adaptability': '高',
                'market_demand': '中等',
                'implementation_difficulty': '中等',
                'economic_contribution': '提高农业产值，促进乡村振兴',
                'livelihood_impact': '增加农民收入，改善生活质量'
            })
        
        if '制造业' in description or '工业' in description:
            opportunities.append({
                'project_name': '开封传统制造业智能化改造',
                'description': 'AI技术赋能开封制造业升级',
                'policy_adaptability': '高',
                'market_demand': '中等',
                'implementation_difficulty': '中等偏高',
                'economic_contribution': '提升产业竞争力，增加税收',
                'livelihood_impact': '提高工人技能，改善工作环境'
            })
        
        if '教育' in description or '培训' in description:
            opportunities.append({
                'project_name': '开封AI人才培养基地',
                'description': '建立AI技能培训体系',
                'policy_adaptability': '高',
                'market_demand': '高',
                'implementation_difficulty': '中等',
                'economic_contribution': '培养本地人才，吸引企业投资',
                'livelihood_impact': '提升就业质量，增加收入水平'
            })
        
        if '电商' in description or '零售' in description:
            opportunities.append({
                'project_name': '开封特色产品AI电商项目',
                'description': 'AI赋能开封特产销售',
                'policy_adaptability': '高',
                'market_demand': '高',
                'implementation_difficulty': '低',
                'economic_contribution': '扩大销售渠道，增加农民收入',
                'livelihood_impact': '便捷购物体验，降低生活成本'
            })
        
        if '医疗' in description or '健康' in description:
            opportunities.append({
                'project_name': '开封智慧医疗升级项目',
                'description': 'AI技术提升医疗服务水平',
                'policy_adaptability': '高',
                'market_demand': '高',
                'implementation_difficulty': '中等偏高',
                'economic_contribution': '降低医疗成本，提升服务效率',
                'livelihood_impact': '改善就医体验，提高健康水平'
            })
        
        return opportunities
    
    def _generate_kaifeng_project_recommendations(self, news_list: List[Dict]) -> List[Dict]:
        recommendations = []
        
        recommendations.append({
            'project_name': '开封AI文旅融合创新项目',
            'background': '结合开封历史文化名城优势，利用AI技术提升文旅体验',
            'specific_directions': [
                'AI导览系统：基于大模型的智能导游，提供个性化游览路线',
                '虚拟现实体验：利用AI生成技术创建开封历史场景VR体验',
                '文化内容生成：AI辅助创作开封文化相关内容，扩大传播影响力',
                '智慧景区管理：AI优化景区人流管理，提升游客体验'
            ],
            'policy_adaptability': '完全符合开封市文旅融合发展战略',
            'market_demand': '后疫情时代文旅复苏需求强烈，智慧文旅市场潜力巨大',
            'implementation_difficulty': '中等，需要技术合作和资金投入',
            'economic_contribution': '预计年增旅游收入5000万+，创造就业岗位100+',
            'livelihood_impact': '提升游客满意度，增加本地商户收入，改善旅游服务质量',
            'resource_advantage': '开封拥有丰富的历史文化资源，具备独特竞争优势',
            'implementation_path': [
                '第一阶段（6个月）：选择1-2个重点景区试点AI导览系统',
                '第二阶段（12个月）：扩展到全市主要景区，引入VR体验',
                '第三阶段（24个月）：全面推广，形成智慧文旅生态'
            ]
        })
        
        recommendations.append({
            'project_name': '开封特色农产品AI赋能项目',
            'background': '利用AI技术提升开封特色农产品（如花生、西瓜等）的产业链价值',
            'specific_directions': [
                '智慧种植：AI优化种植方案，提高产量和品质',
                '品质检测：AI视觉技术实现农产品自动分级',
                '品牌营销：AI生成营销内容，提升品牌影响力',
                '供应链优化：AI预测市场需求，优化物流配送'
            ],
            'policy_adaptability': '符合乡村振兴和农业现代化政策',
            'market_demand': '消费者对高品质农产品需求增长，智慧农业市场空间大',
            'implementation_difficulty': '中等，需要农业专家和AI技术团队合作',
            'economic_contribution': '预计提升农产品附加值20%+，带动农民增收',
            'livelihood_impact': '降低种植风险，提高农民收入，改善农村生活',
            'resource_advantage': '开封农业基础良好，特色农产品知名度高',
            'implementation_path': [
                '第一阶段（6个月）：选择1-2种特色农产品试点智慧种植',
                '第二阶段（12个月）：建立AI品质检测中心，推广到更多农户',
                '第三阶段（24个月）：形成完整的AI赋能农业产业链'
            ]
        })
        
        recommendations.append({
            'project_name': '开封传统制造业AI转型升级项目',
            'background': '针对开封传统制造业（如纺织、食品加工等）进行AI智能化改造',
            'specific_directions': [
                '智能质检：AI视觉检测替代人工质检，提高准确率和效率',
                '预测性维护：AI预测设备故障，减少停机时间',
                '生产优化：AI优化生产流程，降低能耗和成本',
                '供应链协同：AI整合上下游供应链，提升响应速度'
            ],
            'policy_adaptability': '符合制造业高质量发展和数字化转型政策',
            'market_demand': '传统制造业智能化升级需求迫切，市场空间大',
            'implementation_difficulty': '中等偏高，需要技术改造和员工培训',
            'economic_contribution': '预计提升生产效率30%+，降低成本20%+',
            'livelihood_impact': '提升工人技能水平，改善工作环境，增加就业稳定性',
            'resource_advantage': '开封制造业基础较好，具备升级改造的产业基础',
            'implementation_path': [
                '第一阶段（6个月）：选择2-3家龙头企业试点AI质检系统',
                '第二阶段（12个月）：推广到更多企业，引入预测性维护',
                '第三阶段（24个月）：形成AI赋能制造业产业集群'
            ]
        })
        
        return recommendations
    
    def generate_full_analysis(self) -> Dict:
        if not self.news_data:
            raise ValueError("请先加载新闻数据")
        
        categories = self.categorize_news()
        
        analysis = {
            'date': self.news_data.get('date'),
            'scrape_time': self.news_data.get('scrape_time'),
            'total_news': self.news_data.get('total_news'),
            'analysis_time': datetime.now().strftime('%Y-%m-%d %H:%M:%S'),
            'categories_analysis': {}
        }
        
        if '产品与功能更新' in categories:
            analysis['categories_analysis']['产品与功能更新'] = self.analyze_product_updates(
                categories['产品与功能更新']
            )
        
        if '前沿研究' in categories:
            analysis['categories_analysis']['前沿研究'] = self.analyze_frontier_research(
                categories['前沿研究']
            )
        
        if '行业展望与社会影响' in categories:
            analysis['categories_analysis']['行业展望与社会影响'] = self.analyze_industry_outlook(
                categories['行业展望与社会影响']
            )
        
        return analysis
    
    def save_analysis(self, analysis: Dict, filename: str = None) -> str:
        if filename is None:
            today = datetime.now().strftime('%Y%m%d')
            filename = f"ai_news_analysis_{today}.json"
        
        with open(filename, 'w', encoding='utf-8') as f:
            json.dump(analysis, f, ensure_ascii=False, indent=2)
        
        print(f"分析结果已保存到 {filename}")
        return filename

if __name__ == "__main__":
    analyzer = NewsAnalyzer()
    
    analyzer.load_news_data()
    analysis = analyzer.generate_full_analysis()
    analyzer.save_analysis(analysis)
    
    print("\n分析完成！")
    print(f"分析日期: {analysis['date']}")
    print(f"分析时间: {analysis['analysis_time']}")
    print(f"新闻总数: {analysis['total_news']}")
