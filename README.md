# 文件下载

下载网站：<https://ydhc.denyinghanabi.cc.cd/>

页面采用黑色背景与灰色文字链接，点击名字 **1** 即可下载 ZIP，不显示单独的下载按钮。当前文件来自用户提供的 `广州市交通技师学院2 (2).zip`，原样保存为 `site/downloads/1.zip`，下载名称为 `1.zip`。

Cloudflare 只部署 `site/`。原来的 H5、PR、视频、Word、合集和在线预览均不再提供，旧路径返回 404。原 `public/` 及发布辅助文件保留为历史资料，不参与当前站点构建和部署，也不再使用旧的 Worker 下载路由。

更新文件时运行：

```powershell
python scripts/build_downloads.py --source "E:\下载\广州市交通技师学院2 (2).zip"
wrangler whoami
wrangler deploy
```

只更新页面模板时，运行 `python scripts/build_downloads.py` 即可根据现有压缩包重建页面。脚本检查 ZIP 完整性并更新文件大小和缓存版本，不修改 ZIP 内部内容。单个静态文件不能超过 25 MiB。
