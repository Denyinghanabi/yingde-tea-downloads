# 文件下载

下载网站：<https://ydhc.denyinghanabi.cc.cd/>

直接打开网站即下载 `1.zip`，没有网页界面。当前文件来自用户提供的 `广州市交通技师学院2 (2).zip`，原样保存为 `site/downloads/1.zip`。

Cloudflare 部署 `site/` 和 `download-worker.js`。Worker 将 `/` 和 `/index.html` 直接作为 ZIP 附件返回，下载名称为 `1.zip`。`/downloads/1.zip` 也可直接下载。原来的 H5、PR、视频、Word、合集和在线预览均不再提供，旧路径返回 404。原 `public/` 及发布辅助文件保留为历史资料，不参与当前站点构建和部署，也不再使用旧的 Worker 下载路由。

更新文件时运行：

```powershell
python scripts/build_downloads.py --source "E:\下载\广州市交通技师学院2 (2).zip"
wrangler whoami
wrangler deploy
```

脚本只检查并复制 ZIP，保持压缩包内容不变。单个静态文件不能超过 25 MiB。
