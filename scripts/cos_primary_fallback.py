#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""把 index.html 改回 COS优先+本地兜底（修正版）：
- <img src="/epgo/media/名"> → src=COS + data-local + onerror切本地
- <source src="/epgo/media/名"> → src=COS + data-local
- poster="/epgo/media/名" → poster=COS + data-poster-local
"""
import re, urllib.parse

HTML = "/www/wwwroot/go.xiachaoqing.com/epgo/index.html"
COS = "https://art-nine-1252921383.cos.ap-beijing.myqcloud.com/yingyupeipao"

with open(HTML, "r", encoding="utf-8") as f:
    c = f.read()

def cos_of(name):
    return COS + "/" + urllib.parse.quote(name)

# 1. img：捕获纯文件名
def img_repl(m):
    name = m.group(1)
    local = "/epgo/media/" + name
    return '<img src="%s" data-local="%s" onerror="this.onerror=null;this.src=this.dataset.local;"' % (cos_of(name), local)

c = re.sub(r'<img src="/epgo/media/([^"]+)"', img_repl, c)

# 2. video source：捕获纯文件名
def src_repl(m):
    name = m.group(1)
    local = "/epgo/media/" + name
    return 'src="%s" data-local="%s"' % (cos_of(name), local)

c = re.sub(r'src="/epgo/media/([^"]+)"', src_repl, c)

# 3. poster：捕获纯文件名
def poster_repl(m):
    name = m.group(1)
    local = "/epgo/media/" + name
    return 'poster="%s" data-poster-local="%s"' % (cos_of(name), local)

c = re.sub(r'poster="/epgo/media/([^"]+)"', poster_repl, c)

# 4. 视频兜底JS
fallback_js = """
<script>
(function(){
  function fallbackVideo(v){
    if(!v.dataset.fb){
      v.dataset.fb='1';
      var s=v.querySelector('source[data-local]');
      if(s){ s.src=s.dataset.local; }
      var pl=v.getAttribute('data-poster-local');
      if(pl){ v.poster=pl; }
      v.load();
      try{v.play();}catch(e){}
    }
  }
  document.querySelectorAll('video').forEach(function(v){
    v.addEventListener('error', function(){ fallbackVideo(v); }, true);
    v.querySelectorAll('source').forEach(function(s){
      s.addEventListener('error', function(){ fallbackVideo(v); });
    });
  });
})();
</script>
"""
c = c.replace("</body>", fallback_js + "\n</body>")

with open(HTML, "w", encoding="utf-8") as f:
    f.write(c)

print("COS引用(默认):", c.count("art-nine-1252921383"), "处")
print("本地兜底(data-local):", c.count("data-local"), "处")
print("onerror兜底:", c.count("onerror"), "处")
print("坏路径(//epgo):", c.count("yingyupeipao//epgo"), "处")
