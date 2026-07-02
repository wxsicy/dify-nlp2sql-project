"""
Dify API 调用示例

使用方法：
1. 在 Dify 平台获取你的 API Key
2. 替换下面的 YOUR_API_KEY
3. 运行：python call_example.py
"""

import requests
import json

# ============ 配置 ============
API_BASE_URL = "https://api.dify.ai/v1"  # 如果是自部署，改成你的地址
API_KEY = "YOUR_API_KEY"  # 替换为你的 API Key

# ============ 对话型应用（Chatflow / Agent） ============
def chat(query: str, conversation_id: str = ""):
    """调用对话型应用"""
    url = f"{API_BASE_URL}/chat-messages"
    headers = {
        "Authorization": f"Bearer {API_KEY}",
        "Content-Type": "application/json",
    }
    payload = {
        "inputs": {},
        "query": query,
        "response_mode": "blocking",  # blocking 或 streaming
        "conversation_id": conversation_id,
        "user": "github-visitor",  # 用户标识
    }

    response = requests.post(url, headers=headers, json=payload)
    result = response.json()

    print(f"回答：{result.get('answer', '无结果')}")
    print(f"会话ID：{result.get('conversation_id', '')}")
    return result


# ============ 工作流应用（Workflow） ============
def run_workflow(inputs: dict):
    """调用工作流应用"""
    url = f"{API_BASE_URL}/workflows/run"
    headers = {
        "Authorization": f"Bearer {API_KEY}",
        "Content-Type": "application/json",
    }
    payload = {
        "inputs": inputs,
        "response_mode": "blocking",
        "user": "github-visitor",
    }

    response = requests.post(url, headers=headers, json=payload)
    result = response.json()

    print(f"输出：{json.dumps(result.get('data', {}).get('outputs', {}), ensure_ascii=False, indent=2)}")
    return result


# ============ 运行示例 ============
if __name__ == "__main__":
    print("=" * 50)
    print("Dify API 调用示例")
    print("=" * 50)

    # 对话示例（适用于 Chatflow / Agent 类型）
    print("\n--- 对话示例 ---")
    chat("你好，请介绍一下你自己")

    # 工作流示例（适用于 Workflow 类型）
    # print("\n--- 工作流示例 ---")
    # run_workflow({"input": "你的输入内容"})
