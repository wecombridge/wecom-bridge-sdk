#!/usr/bin/env python3
"""企微桥 WeComBridge SDK 调用示例。

用法：pip install requests && python examples/python_demo.py
配置：BASE_URL（服务端地址）+ API_KEY（后台生成的密钥）。
"""
import base64
import time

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


def send_text(vid, peer_vid, text, quote_msgid=None, at=None):
    """给对端（单聊/群聊）发文本消息。

    quote_msgid：被引用消息的 msgid，引用回复时传入。
    at：群聊 @提及，格式 [("成员vid", "显示名"), ...]，可多人。
    """
    body = {"peer_vid": str(peer_vid), "text": text}
    if quote_msgid:
        body["quote_msgid"] = quote_msgid
    if at:
        body["at"] = [[str(v), n] for v, n in at]
    r = requests.post(f"{BASE_URL}/api/accounts/{vid}/send",
                      headers=HEADERS, json=body)
    r.raise_for_status()
    return r.json()


def send_image(vid, peer_vid, image_path):
    """发图片：任意常见格式（含 HEIC），文件 ≤20MB，服务端自动转码压缩。"""
    with open(image_path, "rb") as f:
        b64 = base64.b64encode(f.read()).decode()
    r = requests.post(f"{BASE_URL}/api/accounts/{vid}/send_image",
                      headers=HEADERS,
                      json={"peer_vid": str(peer_vid), "image_b64": b64})
    r.raise_for_status()
    return r.json()


def send_voice(vid, peer_vid, wav_path):
    """发语音：PCM wav 文件（单声道、16bit、采样率 8k-48k），
    服务端自动转码为语音条格式。"""
    with open(wav_path, "rb") as f:
        b64 = base64.b64encode(f.read()).decode()
    r = requests.post(f"{BASE_URL}/api/accounts/{vid}/send_voice",
                      headers=HEADERS,
                      json={"peer_vid": str(peer_vid), "voice_b64": b64})
    r.raise_for_status()
    return r.json()


def send_video_file(vid, peer_vid, path):
    """上传视频并返回队列记录，可用 send_result 查询最终状态。"""
    with open(path, "rb") as video:
        response = requests.post(
            f"{BASE_URL}/api/accounts/{vid}/send_video_stream",
            params={"peer_vid": str(peer_vid)},
            headers={**HEADERS, "Content-Type": "application/octet-stream"},
            data=video, timeout=(10, 600),
        )
    response.raise_for_status()
    return response.json()


def send_result(vid, outbox_id, timeout=10):
    """轮询发送结果，直到 sent（带 server_msgid）/ failed（带 error）或超时。"""
    deadline = time.time() + timeout
    data = {}
    while time.time() < deadline:
        r = requests.get(f"{BASE_URL}/api/accounts/{vid}/outbox/{outbox_id}",
                         headers=HEADERS)
        r.raise_for_status()
        data = r.json()
        if data.get("status") in ("sent", "failed"):
            return data
        time.sleep(1)
    return data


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
    # print("== 发送并确认 ==")
    # ret = send_text("你的vid", "对端vid", "你好，企微桥")
    # print(ret)  # {"outbox_id": ..., "status": "pending"}
    # print(send_result("你的vid", ret["outbox_id"]))
    #
    # print("== 引用回复 + @提及（群聊） ==")
    # print(send_text("你的vid", "群vid", "收到，我看一下",
    #                 quote_msgid=12345, at=[("成员vid", "显示名")]))
    #
    # print("== 发语音 / 发图片 ==")
    # print(send_voice("你的vid", "对端vid", "voice.wav"))
    # queued = send_video_file("账号ID", "会话ID", "video.mp4")
    # print(send_result("账号ID", queued["outbox_id"], timeout=600))
    # print(send_image("你的vid", "对端vid", "photo.jpg"))
