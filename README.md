# 文件下载

下载网站：<https://ydhc.denyinghanabi.cc.cd/>

打开网站后，空白页面依次触发三个 ZIP 的独立下载，不显示下载界面。若浏览器询问是否允许多个文件下载，需要选择允许。

| 下载名称 | 原文件 | 存储 |
| --- | --- | --- |
| `1.zip` | 模块A.zip | Cloudflare 静态资源 |
| `2.zip` | 模块B.zip | GitHub Release，经 Worker 流式下载 |
| `3.zip` | 模块C.zip | GitHub Release，经 Worker 流式下载 |

直接下载地址分别为 `/downloads/1.zip`、`/downloads/2.zip`、`/downloads/3.zip`。三个压缩包内容保持原样，大小和 SHA-256 见 `site/manifest.json`。B 和 C 超过 25 MiB，使用 `scripts/delivery_sources.json` 指定的独立 Release，Worker 保留断点续传请求头。

原来的压缩包和旧的 H5、PR、视频、Word、合集均不再由站点提供。原 `public/` 保留为历史资料，不参与当前部署。

更新文件时运行：

```powershell
python scripts/build_downloads.py
python scripts/github_release.py release
wrangler whoami
wrangler deploy
```

更新来源或 Release 标签时先修改 `scripts/delivery_sources.json`。构建脚本只检查并复制 ZIP，生成清单和 `download-files.js`；大文件写入 Git 忽略的 `output/release/`。发布脚本使用本机 Git Credential Manager，仅在内存中使用凭据，并核对 GitHub 记录的文件大小和 SHA-256。
