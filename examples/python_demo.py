#!/usr/bin/env python3
"""企微桥 WeComBridge SDK 调用示例。

用法：pip install requests && python examples/python_demo.py
配置：BASE_URL（服务端地址）+ API_KEY（后台生成的密钥）。
"""
import requests

# ======== 配置（替换为你的） ========
BASE_URL = "https://your-host:8766"
API_KEY = "YOUR_API_KEY"
HEADERS = {"X-API-Key": API_KEY}
# ===================================


def accounts():
    """查看接入的所有企业微信账号。"""
    r = requests.get(f"{BASE_URL}/api/accounts", headers=HEADERS)
    r.raise_for_status()
    return r.json()


def send_text(vid, peer_vid, text):
    """给对端（单聊/群聊）发文本消息。"""
    r = requests.post(f"{BASE_URL}/api/accounts/{vid}/send",
                      headers=HEADERS, json={"peer_vid": str(peer_vid), "text": text})
    r.raise_for_status()
    return r.json()


def fetch_messages(vid, peer_vid=None, after_id=0):
    """拉取消息（after_id 增量拉取，peer_vid 指定会话）。"""
    params = {"after_id": after_id}
    if peer_vid:
        params["peer_vid"] = str(peer_vid)
    r = requests.get(f"{BASE_URL}/api/accounts/{vid}/messages",
                     headers=HEADERS, params=params)
    r.raise_for_status()
    return r.json()


def conversations(vid):
    """会话列表。"""
    r = requests.get(f"{BASE_URL}/api/accounts/{vid}/conversations", headers=HEADERS)
    r.raise_for_status()
    return r.json()


def contacts(vid):
    """联系人列表。"""
    r = requests.get(f"{BASE_URL}/api/accounts/{vid}/contacts", headers=HEADERS)
    r.raise_for_status()
    return r.json()


if __name__ == "__main__":
    print("== 账号 ==")
    print(accounts())
    # 需要填入真实的 vid / peer_vid 后取消注释
    # print("== 发送 ==")
    # print(send_text("你的vid", "对端vid", "你好，企微桥"))
