# PDF 转 Word

> 在线免费把 PDF 转成可编辑的 Word 文档，浏览器本地处理不上传，无需注册。

[![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg)](https://opensource.org/licenses/MIT)
![Single File](https://img.shields.io/badge/single--file-HTML-orange.svg)
![Zero Dependency](https://img.shields.io/badge/dependencies-0-brightgreen.svg)
![No Network](https://img.shields.io/badge/network-none-success.svg)

**在线使用** <https://www.zhibanku.com/tools/pdf-to-word.html> ｜ **全部工具** <https://www.zhibanku.com/tools/>

## 📖 简介

在线免费把 PDF 转成 Word(.docx)，浏览器本地处理不上传文件，无需注册。支持多页 PDF、保留段落结构，转完直接下载可编辑的 Word 文档。

把 PDF 转成可编辑的 Word 文档：点击下方虚线框选择文件（也可以直接把 PDF 拖进去）， 选好后点「开始转换」按钮，等进度条走完，结果就在下方出现「下载 Word 文档」按钮，点它保存即可。 全程在你的浏览器里完成，文件不会上传到服务器，也不用注册。

## ✨ 功能特性

- 在线免费把 PDF 转成 Word(.docx)
- 浏览器本地处理不上传文件
- 无需注册
- 支持多页 PDF、保留段落结构
- 转完直接下载可编辑的 Word 文档

## 🚀 使用方式

### 在线使用

直接打开 <https://www.zhibanku.com/tools/pdf-to-word.html>，无需安装。

### 离线使用（推荐）

1. 下载本目录的 [`index.html`](index.html)；
2. 双击用任意现代浏览器打开即可，无需联网、无需安装。

### 自行部署

把 `index.html` 放到任意静态服务器、GitHub / Gitee Pages 或内网共享目录即可。

## 🔒 隐私与安全

- 所有计算在**浏览器本地**完成，不发起任何网络请求；
- 输入数据**不上传**到任何服务器；
- 不写 Cookie、不使用 localStorage、不做任何埋点；
- 可用浏览器开发者工具「网络」面板自行验证。

## 🛠 技术实现

- 单文件 HTML：CSS 与 JavaScript 全部内联；
- 零第三方依赖、零构建步骤、不引用任何 CDN；
- 兼容现代桌面与移动浏览器。

## ❓ 常见问题

<details>
<summary>转换后格式乱了怎么办？</summary>

PDF 是「版式文档」，Word 是「流式文档」，两者结构不同。本工具按文字顺序还原段落，表格线和多栏排版会被拉平成纯文字。如果需要精确还原排版，建议用 Adobe Acrobat 等专业软件处理。
</details>
<details>
<summary>扫描版 PDF 能转吗？</summary>

不能。扫描件本质是图片，没有文字层，转换出来会是空的。请先用本站的 PDF OCR 文字识别工具提取文字，再转成 Word。
</details>
<details>
<summary>文件会上传到你们服务器吗？</summary>

不会。整个转换用浏览器里的 JavaScript 完成，文件不出你的电脑。断网也能用，只要页面已经打开过。
</details>
<details>
<summary>有文件大小限制吗？</summary>

没有硬性限制，但超过 100MB 的文件会占用较多内存，建议先拆分再转换，或者分批处理。
</details>
<details>
<summary>要花钱吗？要注册吗？</summary>

完全免费，不需要注册、不需要登录、没有次数限制，转换出来的文档也没有水印。
</details>

## 📁 文件

| 文件 | 说明 |
| --- | --- |
| [`index.html`](index.html) | 完整工具（单文件，含全部样式与脚本） |

- **SHA-256**：`a9f6d76bc992cfed21f2b20ed27ba0fa7fa3ef0a2ea950df551e7892fd2cb331`
- **体积**：21445 字节（约 20.9 KB）

## 🔗 相关链接

- 🌐 在线使用：<https://www.zhibanku.com/tools/pdf-to-word.html>
- 🧰 知办库全部在线工具：<https://www.zhibanku.com/tools/>
- 💻 GitHub 源码：<https://github.com/aaqunar-a11y/zhibanku-toolbox/tree/main/tools/pdf-to-word>
- 🇨🇳 Gitee 镜像（国内）：<https://gitee.com/xie881018/go-go-go/tree/main/tools/pdf-to-word>

## 📄 许可证

本项目基于 [MIT License](https://opensource.org/licenses/MIT) 开源，可自由使用、修改与分发。

© 2026 知办库 · <https://www.zhibanku.com>
