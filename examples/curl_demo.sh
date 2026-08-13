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
echo "== 发送消息 =="
curl -s -X POST "$BASE_URL/api/accounts/{vid}/send" \
  -H "X-API-Key: $API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"peer_vid":"对端vid","text":"你好，企微桥"}'

echo
echo "== 会话列表 =="
curl -s "$BASE_URL/api/accounts/{vid}/conversations" -H "X-API-Key: $API_KEY"
