# 企微桥 WeComBridge SDK

[![官网](https://img.shields.io/badge/%E5%AE%98%E7%BD%91-wecombridge.com-07c160)](https://wecombridge.com)
[![API 文档](https://img.shields.io/badge/API-%E5%9C%A8%E7%BA%BF%E6%96%87%E6%A1%A3-07c160)](https://wecombridge.com/api/)
[![免费试用](https://img.shields.io/badge/%E5%85%8D%E8%B4%B9%E8%AF%95%E7%94%A8-%E7%94%B3%E8%AF%B7-07c160)](https://wecombridge.com/#apply)

企业微信接入 API 的客户端 SDK 与调用示例。基于**企微桥**服务端，提供扫码登录、消息收发、会话与联系人管理的完整 REST 接口，支持**私有化部署**与**多账号并发**。

**Enterprise WeChat (WeCom) API integration SDK: QR login, messaging, conversation & contact management, self-hosted deployment.**

---

## ✨ 核心能力

| 能力 | 说明 |
|---|---|
| 📱 扫码登录 | 企业微信扫码即入，自动完成凭据续期，零硬件依赖 |
| 📨 消息收发 | 接收全类型（文本/图片/视频/语音/链接卡片/小程序/引用/聊天记录转发）；发送支持文本（引用回复、@提及）、图片、语音、文件、视频、小程序卡片 |
| 👥 会话与联系人 | 会话列表、通讯录、群成员信息同步 |
| 🔄 多号并发 | 多账号并行，数据严格隔离 |
| 🌐 每号独立代理 | 全局代理 + 单账号代理覆盖，长连接与媒体传输均走指定代理 |
| 🏠 私有化部署 | 源码交付，Docker 一键部署到自有服务器 |

## 🚀 快速开始

### 1. 部署服务端

源码私有化部署（Docker 一键）：

```bash
docker compose -f docker-compose.yml up -d
# 访问 http://localhost:8766 扫码接入企业微信
```

> 源码购买与部署咨询：contact@wecombridge.com

### 2. 获取 API Key

部署后登录站点后台，在「设置」中生成你的 API Key（请求头 `X-API-Key`）。

### 3. 调用示例

#### 查看接入的账号

```bash
curl https://your-host:8766/api/accounts \
  -H "X-API-Key: YOUR_API_KEY"
```

#### 发送消息

```bash
curl -X POST https://your-host:8766/api/accounts/{vid}/send \
  -H "X-API-Key: YOUR_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"peer_vid":"对端vid","text":"你好，企微桥"}'
```

#### Python 示例

```python
import requests

API = "https://your-host:8766"
KEY = "YOUR_API_KEY"
HEADERS = {"X-API-Key": KEY}

# 拉取消息
resp = requests.get(f"{API}/api/accounts/{vid}/messages", headers=HEADERS)
print(resp.json())

# 发送消息
resp = requests.post(f"{API}/api/accounts/{vid}/send",
    headers=HEADERS, json={"peer_vid": "对端vid", "text": "你好"})
print(resp.json())
```

文件最高 200 MB（200,000,000 字节），可按账号和目标会话查询实际限额。视频源文件和转码成品各限 200 MB。已有 Base64 数据可走 JSON 接口；磁盘文件建议用流式接口直接上传。返回的 `outbox_id` 用于查询发送结果。

完整示例见 [examples/](examples/)，接口定义见 [docs/openapi.json](docs/openapi.json)。

## 📚 文档

- [在线 API 文档](https://wecombridge.com/api/)（完整 REST 接口参考）
- [docs/openapi.json](docs/openapi.json)（OpenAPI 规范）
- [examples/](examples/)（Python / curl 调用示例）

## 🧩 支持语言

- Python · Java · Go · Node.js · PHP · C#（任何支持 HTTP/REST 的语言均可调用）

## 📞 联系与合作

- 官网：https://wecombridge.com
- GitHub：https://github.com/wecombridge/wecom-bridge-sdk
- 邮箱：contact@wecombridge.com
- 免费试用：在官网填写表单申请，开箱即用

## ⚖️ License

私有商业授权。源码购买后提供部署与售后支持。
