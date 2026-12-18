# Word 转图片

> Word 转图片在线工具：上传 .docx 格式的 Word 文档，服务器端用 LibreOffice 按原版式转成 PDF 再渲染为高清图片，签名、印章、表格、图片位置准确，支持多页预览、逐页保存或打包成压缩包一键下载全部页，可导出 PNG 或 JPG。

[![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg)](https://opensource.org/licenses/MIT)
![Single File](https://img.shields.io/badge/single--file-HTML-orange.svg)
![Zero Dependency](https://img.shields.io/badge/dependencies-0-brightgreen.svg)
![No Network](https://img.shields.io/badge/network-none-success.svg)

**在线使用** <https://www.zhibanku.com/tools/word-to-image.html> ｜ **全部工具** <https://www.zhibanku.com/tools/>

## 📖 简介

Word 转图片在线工具：上传 .docx 格式的 Word 文档，服务器端用 LibreOffice 按原版式转成 PDF 再渲染为高清图片，签名、印章、表格、图片位置准确，支持多页预览、逐页保存或打包成压缩包一键下载全部页，可导出 PNG 或 JPG。

Word 转图片工具可以把 .docx 格式的 Word 文档转换为高清图片。点击下方「选择 Word 文件」按钮上传文档（也可以直接拖入），文档会通过本站服务器用 LibreOffice 按原版式转成 PDF，再逐页渲染成高清图片；签名、印章、表格和图片的位置都与 Word 原稿保持一致。下方会列出每一页的预览，点击某一页即可选中，再点击「保存当前页」或「保存全部页（压缩包）」按钮，把页面导出为 PNG 或 JPG 图片保存到本地。

## ✨ 功能特性

- Word 转图片在线工具：上传 .docx 格式的 Word 文档
- 服务器端用 LibreOffice 按原版式转成 PDF 再渲染为高清图片
- 签名、印章、表格、图片位置准确
- 支持多页预览、逐页保存或打包成压缩包一键下载全部页
- 可导出 PNG 或 JPG

## 🚀 使用方式

### 在线使用

直接打开 <https://www.zhibanku.com/tools/word-to-image.html>，无需安装。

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
<summary>Word 转图片支持哪些文件格式？</summary>

目前支持 .docx 格式的 Word 文档，可以还原正文、标题、表格、图片、签名印章等元素。旧版 .doc 文件需要先另存为 .docx。
</details>
<details>
<summary>转换后的图片保存在哪里？</summary>

点击「保存当前页」会把单页图片下载到默认的下载文件夹；点击「保存全部页（压缩包）」会生成一个 ZIP 压缩包下载，解压后里面就是全部页面的图片。
</details>
<details>
<summary>文档会被保存到服务器吗？</summary>

文档只用于本次转换，转换完成后临时文件最多保留 30 分钟就会自动删除，不会长期保存，也不会对外提供。
</details>
<details>
<summary>为什么生成的页面和 Word 里的排版略有不同？</summary>

转换流程是先用 LibreOffice 按 Word 原版式生成 PDF，再把 PDF 逐页渲染成图片，所以签名、印章、表格、图片的位置基本与原稿一致；但服务器使用开源字体替代 Windows 字体，字形和换行可能与 Word 有细微差别。
</details>

## 📁 文件

| 文件 | 说明 |
| --- | --- |
| [`index.html`](index.html) | 完整工具（单文件，含全部样式与脚本） |

- **SHA-256**：`a07a51683065a8faf47416cec1d9cf160c5f15ced244faa02c98a35a9228254c`
- **体积**：24510 字节（约 23.9 KB）

## 🔗 相关链接

- 🌐 在线使用：<https://www.zhibanku.com/tools/word-to-image.html>
- 🧰 知办库全部在线工具：<https://www.zhibanku.com/tools/>
- 💻 GitHub 源码：<https://github.com/aaqunar-a11y/zhibanku-toolbox/tree/main/tools/word-to-image>
- 🇨🇳 Gitee 镜像（国内）：<https://gitee.com/xie881018/go-go-go/tree/main/tools/word-to-image>

## 📄 许可证

本项目基于 [MIT License](https://opensource.org/licenses/MIT) 开源，可自由使用、修改与分发。

© 2026 知办库 · <https://www.zhibanku.com>
