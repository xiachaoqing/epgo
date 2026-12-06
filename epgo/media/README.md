# media 目录说明

本目录存放落地页的图片和视频资源（原腾讯云 COS，2026-12-06 迁移至本地）。

## Git 管理的文件

- 全部图片（*.png / *.jpg）
- 小视频（英语陪跑go安卓安装视频.mp4、英语陪跑go苹果安装教程.mp4）

## 不在 Git 中的大视频（在服务器本地，已 .gitignore）

| 文件 | 大小 | 原因 |
|------|------|------|
| 英语陪跑go.mp4 | 112MB | 超过 GitHub 100MB 限制 |
| 英语陪跑go快速上手使用指南.mp4 | 78MB | 接近限制，避免撑大仓库 |

这两个大视频位于服务器：
`/www/wwwroot/go.xiachaoqing.com/epgo/media/`

**新服务器部署时需同步**（在服务器上执行）：
```bash
# 从旧服务器同步大视频
scp -i ~/.ssh/id_rsa root@旧服务器IP:/www/wwwroot/go.xiachaoqing.com/epgo/media/*.mp4 /www/wwwroot/go.xiachaoqing.com/epgo/media/
```

## 引用方式

页面内全部使用相对路径：`/epgo/media/文件名`
禁止再使用 `art-nine-1252921383.cos.ap-beijing.myqcloud.com` COS 地址。
