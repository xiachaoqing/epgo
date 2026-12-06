# 英语陪跑 GO 前端交接文档

最后更新：2026-12-06

## 代码源

| 位置 | 说明 |
|------|------|
| 本地 | `/Users/xiachaoqing/projects/epgo` |
| Git | `git@github.com:xiachaoqing/epgo.git` |
| 线上 | `/www/wwwroot/go.xiachaoqing.com`（服务器 git 仓库） |

公众号后端不在本仓库，使用独立项目：

| 位置 | 说明 |
|------|------|
| 本地 | `/Users/xiachaoqing/projects/wechat-platform` |
| Git | `git@github.com:xiachaoqing/wechat-platform.git` |
| 线上 | `/www/wwwroot/wechat_platform` |

## 核心原则：以线上为准

⚠️ **任何情况下，线上服务器都是最终事实来源。**

- 发现服务器文件和 Git 不一致时，**先备份服务器文件**，diff 对比确认差异，把服务器的独有改动**合并进 Git**，而不是直接用 Git 覆盖服务器。
- 不要直接在服务器改文件。需要改动时先改本地 Git，再走部署流程。
- 服务器 git fetch GitHub 可能较慢（约 1-2 分钟，媒体大文件多），超时不要急着 kill，多等一会儿。

## 三端一致性

三个位置必须保持一致：**本地 = GitHub = 服务器 git**。

检查命令：

```bash
# 本地
cd /Users/xiachaoqing/projects/epgo && git log -1 --oneline && git status --porcelain

# 服务器
ssh epgo "cd /www/wwwroot/go.xiachaoqing.com && git log -1 --oneline && git status --porcelain epgo/"
```

不一致时的对齐步骤（以线上为准）：

```bash
# 1. 备份服务器所有未提交改动和未跟踪文件
ssh epgo "mkdir -p /tmp/epgo_backup_\$(date +%m%d) && cd /www/wwwroot/go.xiachaoqing.com && cp -r epgo/ /tmp/epgo_backup_\$(date +%m%d)/ 2>/dev/null; true"

# 2. 服务器 fetch 最新（可能慢，耐心等）
ssh epgo "cd /www/wwwroot/go.xiachaoqing.com && git fetch origin"

# 3. diff 对比服务器未提交改动 vs Git 版本，人工确认取舍
#    （服务器上独有的改动要先 scp 回本地提交 Git，不能直接丢弃）

# 4. 确认无误后对齐
ssh epgo "cd /www/wwwroot/go.xiachaoqing.com && git reset --hard origin/main && rm -rf cache/templates/"
```

## 标准更新流程

```bash
# 本地：拉最新
cd /Users/xiachaoqing/projects/epgo
git pull --ff-only origin main

# 本地：修改、检查、提交、推送
git add .
git commit -m "说明修改内容"
git push origin main

# 服务器：部署
ssh epgo "cd /www/wwwroot/go.xiachaoqing.com && git pull --ff-only origin main && rm -rf cache/templates/"
```

部署后检查：

```bash
curl -I https://go.xiachaoqing.com/epgo/
curl -I https://go.xiachaoqing.com/epgo/listening/
curl -I https://go.xiachaoqing.com/epgo/listening/guide/
curl -I https://go.xiachaoqing.com/epgo/teacher/
curl -I https://go.xiachaoqing.com/epgo/assessment.html
```

## 页面清单

| 页面 | 路径 | 说明 |
|------|------|------|
| 落地页 | `/epgo/index.html` | App 购买主页面 |
| 订单查询 | `/epgo/query.html` | 查订单 |
| 支付结果 | `/epgo/result.html` | 支付后账号信息 |
| 账号查询 | `/epgo/account.html` | 查第三方账号 |
| 入学测评 | `/epgo/assessment.html` | KET/PET/FCE 三级别测试 |
| 测评图片 | `/epgo/assessment-assets/` | 测评题图片（服务器 untracked，需保留） |
| 熏听主页面 | `/epgo/listening/` | 方案展示、支付入口 |
| 熏听说明页 | `/epgo/listening/guide/` | 痛点、计划、流程、FAQ |
| 老师工作台 | `/epgo/teacher/` | 学生管理+收款单+提醒+台账 |
| 老师账单 | `/epgo/teacher/bill.html` | 家长端账单 |

## 媒体资源（COS 优先 + 本地兜底）

- 默认走腾讯云 COS：`https://art-nine-1252921383.cos.ap-beijing.myqcloud.com/videos/20240103/`
- COS 失效时自动切本地 `/epgo/media/`（图片 onerror，视频 JS 监听 error）
- 图片和小视频在 Git 的 `epgo/media/` 目录
- 两个大视频（英语陪跑go.mp4 112MB、快速上手使用指南.mp4 78MB）不在 Git，在服务器 `epgo/media/`，部署说明见 `epgo/media/README.md`
- ⚠️ 不要写死 COS 或本地单一地址，必须保持"COS 优先+本地兜底"结构

## 熏听业务

- 品牌：Cathy 熏听陪跑营
- 3 个月：¥1299，6 个月：¥1999
- 购买包含服务期内英语陪跑 GO App 学员端使用权限
- 支付成功后人工确认信息并开通第三方 App（无自动开通接口）
- 不承诺考试通过、固定提分或固定学习结果
- 公众号菜单只保留"学习中心 → 熏听陪跑"一个入口

## 敏感信息

- `.media-api-key`、数据库密码、微信密钥、支付密钥、LLM 密钥只在服务器环境文件
- 禁止写入 Git 或任何文档
- `epgo/scripts/` 下含密钥的运维脚本已加入 .gitignore，不要提交
