#!/usr/bin/env bash
# 企微桥 WeComBridge API 调用示例（curl）
# 配置：替换 BASE_URL 与 API_KEY

BASE_URL="https://your-host:8766"
API_KEY="YOUR_API_KEY"

echo "== 查看账号 =="
curl -s "$BASE_URL/api/accounts" -H "X-API-Key: $API_KEY"

echo
echo "== 拉取消息 =="
# 替换 vid 为真实账号 vid
curl -s "$BASE_URL/api/accounts/{vid}/messages?after_id=0" -H "X-API-Key: $API_KEY"

echo
echo "== 发送文本 =="
curl -s -X POST "$BASE_URL/api/accounts/{vid}/send" \
  -H "X-API-Key: $API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"peer_vid":"对端vid","text":"你好，企微桥"}'

echo
echo "== 引用回复 + @提及（群聊；quote_msgid/at 均可选） =="
curl -s -X POST "$BASE_URL/api/accounts/{vid}/send" \
  -H "X-API-Key: $API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"peer_vid":"群vid","text":"收到，我看一下","quote_msgid":12345,"at":[["成员vid","显示名"]]}'

echo
echo "== 发送语音（PCM wav：单声道 16bit，8k-48k；base64 传输） =="
# macOS 用 base64 -i；Linux 用 base64 -w0
VOICE_B64=$(base64 -i voice.wav 2>/dev/null || base64 -w0 voice.wav)
curl -s -X POST "$BASE_URL/api/accounts/{vid}/send_voice" \
  -H "X-API-Key: $API_KEY" \
  -H "Content-Type: application/json" \
  -d "{\"peer_vid\":\"对端vid\",\"voice_b64\":\"$VOICE_B64\"}"

echo
echo "== 发送图片（任意常见格式含 HEIC，≤20MB） =="
IMG_B64=$(base64 -i photo.jpg 2>/dev/null || base64 -w0 photo.jpg)
curl -s -X POST "$BASE_URL/api/accounts/{vid}/send_image" \
  -H "X-API-Key: $API_KEY" \
  -H "Content-Type: application/json" \
  -d "{\"peer_vid\":\"对端vid\",\"image_b64\":\"$IMG_B64\"}"

echo
echo "== 发送结果查询（用发送接口返回的 outbox_id） =="
# pending/sending 处理中；sent 带 server_msgid；failed 带 error
curl -s "$BASE_URL/api/accounts/{vid}/outbox/{outbox_id}" -H "X-API-Key: $API_KEY"

echo
echo "== 会话列表 =="
curl -s "$BASE_URL/api/accounts/{vid}/conversations" -H "X-API-Key: $API_KEY"

# 上传 PDF。将 ACCOUNT_ID 和 PEER_ID 替换成账号和会话 ID 后执行。
# curl --fail-with-body "$BASE_URL/api/accounts/$ACCOUNT_ID/send_file_stream?peer_vid=$PEER_ID&filename=document.pdf" \
#   -H "X-API-Key: $API_KEY" -H "Content-Type: application/octet-stream" \
#   --data-binary @document.pdf
