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
| `/api/accounts/{vid}/send` | POST | 发送文本（支持引用回复、群内 @提及） |
| `/api/accounts/{vid}/send_image` | POST | 发送图片 |
| `/api/accounts/{vid}/send_voice` | POST | 发送语音（wav） |
| `/api/accounts/{vid}/send_miniapp` | POST | 发送小程序卡片 |
| `/api/accounts/{vid}/outbox/{outbox_id}` | GET | 发送结果查询 |
| `/api/accounts/{vid}/conversations` | GET | 会话列表 |
| `/api/accounts/{vid}/contacts` | GET | 联系人列表 |

完整接口定义见 [openapi.json](openapi.json)，在线文档见
[wecombridge.com/api](https://wecombridge.com/api/)。

## 引用回复与 @ 提及

`/send` 支持引用某条消息进行回复，群聊中还可 @ 成员：

```json
{
  "peer_vid": "对端vid",
  "text": "收到，我看一下",
  "quote_msgid": 12345,
  "at": [["成员vid", "显示名"]]
}
```

- `quote_msgid`（可选）：被引用消息的 msgid，从消息流（`/messages`）中取
- `at`（可选，仅群聊）：`[["成员vid", "显示名"], ...]`，可同时 @ 多人
- 单聊/群聊由 `peer_vid` 自动适配，无需指定会话类型

## 发送图片 / 语音 / 小程序卡片

三个接口与 `/send` 同为 POST JSON，入参都带 `peer_vid`，返回值结构一致：

- **图片** `POST /send_image`：`image_b64`（或 `image_hex`），任意常见格式
  （含 HEIC），入参 ≤20MB，服务端自动转码压缩后发送
- **语音** `POST /send_voice`：`voice_b64`（或 `voice_hex`），仅收 PCM wav
  （单声道、16bit、采样率 8k-48k），服务端自动转码为语音条格式发送
- **小程序卡片** `POST /send_miniapp`：`gh_id`/`appid`/`page_path`/`title`
  必填；封面字段（`cover_url` 等）可选，省略则发无封面卡片

## 发送结果确认

发送类接口立即返回 `{"outbox_id": 429, "status": "pending"}`，实际送达是异步的。
拿 `outbox_id` 轮询确认：

```bash
curl "https://your-host:8766/api/accounts/{vid}/outbox/429" \
  -H "X-API-Key: YOUR_API_KEY"
```

- `pending` / `sending`：处理中，稍后重查
- `sent`：服务端已确认发送，响应带 `server_msgid`（服务端消息 id）
- `failed`：失败，响应带 `error` 失败原因

## 鉴权说明

- **API Key**：请求头 `X-API-Key`（脚本通道）
- **站点用户**：后台网页登录（cookie 会话）
- 两者满足其一即可访问业务接口

## 消息类型

- **接收**：文本、图片、视频、语音、链接卡片、小程序卡片、引用消息、
  聊天记录转发等全类型；媒体消息（图片/视频/语音）自动下载，可通过
  `/api/accounts/{vid}/media/{msgid}` 获取
- **发送**：文本（含引用/@提及）、图片、语音、文件、视频、小程序卡片

文件最高 200 MB（200,000,000 字节），可按账号和目标会话查询实际限额。视频源文件和转码成品各限 200 MB。已有 Base64 数据可走 JSON 接口；磁盘文件建议用流式接口直接上传。返回的 `outbox_id` 用于查询发送结果。

## 常见问题

- **多账号**：支持，账号间数据严格隔离，互不影响
- **代理**：支持全局代理，也可为每个账号单独配置代理（账号配置页设置），
  未单独配置的账号走全局代理
- **掉线重连**：服务端自动处理断线重连与凭据续期
- **需要越狱设备吗**：不需要，纯协议无头客户端
