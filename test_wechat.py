import requests
import json

def test_wechat_webhook():
    webhook_url = "https://qyapi.weixin.qq.com/cgi-bin/webhook/send?key=625b2e79-eeeb-4a95-bf13-6c6611c33927"
    
    message = """📅 AI资讯日报测试
⏰ 测试时间: 2026-03-01
📊 测试消息

这是一条测试消息，用于验证微信机器人配置是否正确。"""

    data = {
        "msgtype": "text",
        "text": {
            "content": message
        }
    }
    
    print("发送的消息内容:")
    print(message)
    print("\nJSON数据:")
    print(json.dumps(data, ensure_ascii=False, indent=2))
    
    try:
        response = requests.post(
            webhook_url,
            json=data,
            headers={'Content-Type': 'application/json'}
        )
        
        print(f"\n状态码: {response.status_code}")
        print(f"响应内容: {response.text}")
        
        if response.status_code == 200:
            result = response.json()
            if result.get('errcode') == 0:
                print("\n✅ 消息发送成功！")
                return True
            else:
                print(f"\n❌ 消息发送失败: {result.get('errmsg')}")
                return False
        else:
            print(f"\n❌ 请求失败: {response.status_code}")
            return False
            
    except Exception as e:
        print(f"\n❌ 发送消息时出错: {e}")
        return False

if __name__ == "__main__":
    test_wechat_webhook()
