# 接入指南

企微桥 WeComBridge 企业微信接入三步走：部署 → 登录 → 调用。

## 1. 部署服务端

源码以 Docker 私有化部署，代码与部署包通过购买获取：

```bash
docker compose -f docker-compose.yml up -d
```

- 服务端口：`8766`（网页 + API）
- 支持 CPU / ARM 架构
- 数据完全留在你的服务器

## 2. 扫码接入企业微信

1. 浏览器打开 `http://your-host:8766`
2. 登录后台（站点用户）
3. 点「加号」→ 扫码登录你的企业微信
4. 登录成功后账号自动上线，可收发消息

## 3. 调用 API

所有请求带请求头 `X-API-Key`（后台「设置」中获取）。

| 接口 | 方法 | 说明 |
|---|---|---|
| `/api/accounts` | GET | 账号列表 |
| `/api/accounts/{vid}/messages` | GET | 拉取消息（`after_id` 增量） |
| `/api/accounts/{vid}/send` | POST | 发送消息 |
| `/api/accounts/{vid}/conversations` | GET | 会话列表 |
| `/api/accounts/{vid}/contacts` | GET | 联系人列表 |

完整接口定义见 [openapi.json](openapi.json)，在线文档见
[wecombridge.com/api](https://wecombridge.com/api/)。

## 鉴权说明

- **API Key**：请求头 `X-API-Key`（脚本通道）
- **站点用户**：后台网页登录（cookie 会话）
- 两者满足其一即可访问业务接口

## 消息类型

支持文本、图片、视频、语音、链接卡片、小程序卡片、引用消息、聊天记录转发等
全类型消息收发。媒体消息（图片/视频/语音）自动下载，可通过
`/api/accounts/{vid}/media/{msgid}` 获取。

## 常见问题

- **多账号**：支持，账号间数据严格隔离，互不影响
- **掉线重连**：服务端自动处理断线重连与凭据续期
- **需要越狱设备吗**：不需要，纯协议无头客户端
