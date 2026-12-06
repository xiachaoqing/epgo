#!/bin/bash
# 迁移COS资源到本地 media/ 目录
cd /www/wwwroot/go.xiachaoqing.com/epgo
mkdir -p media

# 提取所有COS URL
URLS=$(grep -o 'https://art-nine-1252921383[^"'"'"' )]*' index.html | sort -u)
echo "=== COS资源清单 ==="
echo "$URLS"
echo

for url in $URLS; do
  # 解码文件名
  fname=$(echo "$url" | sed 's|.*/yingyupeipao/||' | python3 -c "import sys,urllib.parse; print(urllib.parse.unquote(sys.stdin.read().strip()))")
  echo "下载: $fname"
  curl -s -o "media/$fname" "$url"
  ls -la "media/$fname" | awk '{print "  大小:", $5}'
done
echo "=== 完成 ==="
