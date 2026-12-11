# studyinpolymer

个人学习资料库：<https://platinumist.github.io/studyinpolymer/>。

## 修改位置说明

| 内容 | 文件 |
| --- | --- |
| 站名、主页介绍 | `mkdocs.yml`、`docs/index.md` |
| 课程总览 | `docs/courses/index.md` |
| 培养方案、友情链接 | `docs/curriculum.md`、`docs/curriculum/`、`docs/links.md` |
| 配色、字体、排版 | `docs/assets/stylesheets/archive.css` |
| 导航、主题配置 | `mkdocs.yml` |
| 课程说明、章节页面 | `docs/` 下的 Markdown 文件 |
| PDF | `docs/assets/pdfs/` |

CSS 开头定义颜色与字体；后续按导航、正文、表格、PDF、首页等区段排列。

## 本地预览

安装 Python 3.12 后，在仓库根目录用 PowerShell 执行：

```powershell
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe -m mkdocs serve --dev-addr 127.0.0.1:8000
```

打开 <http://127.0.0.1:8000/studyinpolymer/>。保存文件后页面自动刷新，按 `Ctrl+C` 停止预览。

以后预览只需执行最后一条命令。

## 构建与发布

```powershell
.\.venv\Scripts\python.exe -m mkdocs build --strict
.\.venv\Scripts\python.exe tools/check_pdf_embeds.py site
git status --short
git diff
```

投稿和勘误方式见[参与贡献](docs/contributing.md)。新增章节时一起更新对应课程页和 `mkdocs.yml`。PR 会运行严格构建和 PDF 引用检查，合入 `main` 后由 GitHub Actions 发布到 GitHub Pages。

本地和 CI 使用 `requirements.txt` 中的同一组版本。`.venv/` 和 `site/` 由 Git 忽略。

## PDF 浏览器兼容

PDF 使用仓库内完整的 PDF.js 查看器，手机上的保存按钮位于右上角的“工具”菜单。保存的是原始 PDF。

查看器加载 `docs/assets/pdfjs/web/viewer-compatible.css`，由原始 `viewer.css` 和本站的 `viewer-overrides.css` 转换而来，展开嵌套选择器并转换颜色语法。窄屏隐藏批注工具，为阅读和保存菜单留出位置。`build/pdf.mjs` 的 `setLayerDimensions` 为不支持 CSS `round()` 的浏览器改用 `calc()` 设置页面尺寸。

日常修改笔记仍按上面的 MkDocs 流程操作。仅升级 PDF.js 或修改上述查看器样式时，需要安装 Node.js、pnpm 并重新生成兼容样式：

```powershell
pnpm --dir tools install --frozen-lockfile
pnpm --dir tools run build:pdf-css
```

生成的 CSS 随仓库提交，网站构建不需要 Node.js。升级 PDF.js 时也要重新检查并保留上述尺寸补丁。
