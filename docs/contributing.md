# 参与贡献

- [反馈勘误](https://github.com/platinumist/platinumist.github.io/issues/new?template=correction.yml)时，请注明课程、页面或 PDF 页码，说明建议如何修改。
- [投稿课程资料](https://github.com/platinumist/platinumist.github.io/issues/new?template=resource.yml)时，请注明课程、适用学期、资料链接、出处和希望公开的署名。第三方资料需优先链接原出处。

## 提交修改

1. [Fork 仓库](https://github.com/platinumist/platinumist.github.io/fork)，在自己的副本里从 `main` 创建分支。
2. 在 `docs/` 修改课程页。修订已有章节时沿用原 PDF 路径；新增章节时一起添加 PDF、阅读页、课程页链接和 `mkdocs.yml` 导航。
3. 本地运行 `python -m mkdocs serve` 预览，运行 `python -m mkdocs build --strict` 检查构建。依赖安装方法见[仓库 README](https://github.com/platinumist/platinumist.github.io/blob/main/README.md)。
4. 向本站仓库的 `main` 提交 Pull Request，写明课程、章节和改动。构建检查通过后，由维护者审核内容和来源，再合并发布。

## 署名

维护者按投稿者确认的昵称，在相应资料旁标明笔记作者、整理者或勘误者。GitHub 的提交记录可在[仓库 Contributors](https://github.com/platinumist/platinumist.github.io/graphs/contributors)查看。
