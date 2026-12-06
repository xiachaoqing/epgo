#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""替换index.html中的COS URL为本地/media/路径"""
import re, urllib.parse

HTML = "/www/wwwroot/go.xiachaoqing.com/epgo/index.html"

with open(HTML, "r", encoding="utf-8") as f:
    content = f.read()

def replace_cos(m):
    full = m.group(0)
    # 提取yingyupeipao/后面的部分
    encoded = full.split("yingyupeipao/")[1].rstrip('"\'')
    # 去掉可能的query
    decoded = urllib.parse.unquote(encoded)
    return "/epgo/media/" + decoded

# 替换所有COS URL（图片+视频的src/poster/href）
new_content = re.sub(
    r'https://art-nine-1252921383\.cos\.ap-beijing\.myqcloud\.com/yingyupeipao/[^"\')\s]+',
    replace_cos,
    content
)

count = content.count("art-nine-1252921383")
with open(HTML, "w", encoding="utf-8") as f:
    f.write(new_content)

print(f"替换完成，原COS引用: {count} 处")
print(f"替换后残留: {new_content.count('art-nine-1252921383')} 处")
