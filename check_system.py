import sys
import os

def check_dependencies():
    print("检查Python依赖...")
    
    required_packages = [
        'requests',
        'bs4',
        'schedule',
        'dotenv'
    ]
    
    missing_packages = []
    
    for package in required_packages:
        try:
            __import__(package)
            print(f"  ✓ {package}")
        except ImportError:
            print(f"  ✗ {package} (未安装)")
            missing_packages.append(package)
    
    if missing_packages:
        print(f"\n缺少的包: {', '.join(missing_packages)}")
        print("请运行: pip install -r requirements.txt")
        return False
    
    print("\n所有依赖已安装 ✓")
    return True

def check_env_file():
    print("\n检查环境变量配置...")
    
    if not os.path.exists('.env'):
        print("  ✗ .env 文件不存在")
        print("  请复制 .env.example 为 .env 并配置Webhook URL")
        return False
    
    from dotenv import load_dotenv
    load_dotenv()
    
    webhook_url = os.getenv('WECHAT_WEBHOOK_URL')
    if not webhook_url:
        print("  ✗ WECHAT_WEBHOOK_URL 未配置")
        return False
    
    print(f"  ✓ WECHAT_WEBHOOK_URL 已配置")
    return True

def check_project_structure():
    print("\n检查项目结构...")
    
    required_files = [
        'ai_news_scraper.py',
        'ai_news_scheduler.py',
        'requirements.txt',
        '.github/workflows/ai_news_scraper.yml',
        'README.md'
    ]
    
    all_exist = True
    for file in required_files:
        if os.path.exists(file):
            print(f"  ✓ {file}")
        else:
            print(f"  ✗ {file} (缺失)")
            all_exist = False
    
    return all_exist

def test_wechat_connection():
    print("\n测试微信连接...")
    
    from dotenv import load_dotenv
    load_dotenv()
    
    webhook_url = os.getenv('WECHAT_WEBHOOK_URL')
    if not webhook_url:
        print("  ✗ 未配置Webhook URL")
        return False
    
    try:
        import requests
        
        message = "🔔 AI资讯日报系统测试\n\n这是一条测试消息，用于验证微信机器人配置是否正确。"
        
        data = {
            "msgtype": "text",
            "text": {
                "content": message
            }
        }
        
        response = requests.post(
            webhook_url,
            json=data,
            headers={'Content-Type': 'application/json'},
            timeout=10
        )
        
        if response.status_code == 200:
            result = response.json()
            if result.get('errcode') == 0:
                print("  ✓ 微信连接测试成功")
                print("  请检查微信是否收到测试消息")
                return True
            else:
                print(f"  ✗ 微信返回错误: {result.get('errmsg')}")
                return False
        else:
            print(f"  ✗ HTTP错误: {response.status_code}")
            return False
            
    except Exception as e:
        print(f"  ✗ 连接失败: {e}")
        return False

def main():
    print("=" * 50)
    print("  AI资讯日报 - 系统检查工具")
    print("=" * 50)
    print()
    
    checks = [
        ("依赖检查", check_dependencies),
        ("环境配置", check_env_file),
        ("项目结构", check_project_structure),
        ("微信连接", test_wechat_connection)
    ]
    
    results = {}
    for name, check_func in checks:
        try:
            results[name] = check_func()
        except Exception as e:
            print(f"\n{name}检查时出错: {e}")
            results[name] = False
    
    print("\n" + "=" * 50)
    print("  检查结果汇总")
    print("=" * 50)
    
    for name, passed in results.items():
        status = "✓ 通过" if passed else "✗ 失败"
        print(f"  {name}: {status}")
    
    all_passed = all(results.values())
    
    print("\n" + "=" * 50)
    if all_passed:
        print("  ✓ 所有检查通过！系统已准备就绪")
        print("\n  下一步:")
        print("  1. 运行 'python ai_news_scheduler.py run' 测试抓取")
        print("  2. 运行 'deploy.bat' 部署到GitHub")
    else:
        print("  ✗ 部分检查未通过，请修复后重试")
    print("=" * 50)
    
    return 0 if all_passed else 1

if __name__ == "__main__":
    sys.exit(main())
