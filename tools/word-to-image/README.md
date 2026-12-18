# Word 转图片

> Word 转图片在线工具：上传 .docx 格式的 Word 文档，在浏览器本地自动分页排版并转换为高清图片，支持多页预览、逐页保存或打包成压缩包一键下载全部页，可导出 PNG 或 JPG，无需安装、文档不上传。

[![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg)](https://opensource.org/licenses/MIT)
![Single File](https://img.shields.io/badge/single--file-HTML-orange.svg)
![Zero Dependency](https://img.shields.io/badge/dependencies-0-brightgreen.svg)
![No Network](https://img.shields.io/badge/network-none-success.svg)

**在线使用** <https://www.zhibanku.com/tools/word-to-image.html> ｜ **全部工具** <https://www.zhibanku.com/tools/>

## 📖 简介

Word 转图片在线工具：上传 .docx 格式的 Word 文档，在浏览器本地自动分页排版并转换为高清图片，支持多页预览、逐页保存或打包成压缩包一键下载全部页，可导出 PNG 或 JPG，无需安装、文档不上传。

Word 转图片工具可以把 .docx 格式的 Word 文档一键转换为高清图片。点击下方「选择 Word 文件」按钮上传文档（也可以直接拖入），工具会在浏览器本地解析文字、表格和图片并自动按 A4 分页排版；下方会列出每一页的预览，点击某一页即可选中，再点击「保存当前页」或「保存全部页（压缩包）」按钮，把页面导出为 PNG 或 JPG 图片保存到本地。所有处理都在浏览器本地完成，文档不会上传到服务器。

## ✨ 功能特性

- Word 转图片在线工具：上传 .docx 格式的 Word 文档
- 在浏览器本地自动分页排版并转换为高清图片
- 支持多页预览、逐页保存或打包成压缩包一键下载全部页
- 可导出 PNG 或 JPG
- 无需安装、文档不上传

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

目前支持 .docx 格式的 Word 文档，可以识别正文、标题、加粗斜体、字号、颜色、首行缩进、行距、表格和文档内的常见图片。旧版 .doc 文件需要先另存为 .docx。
</details>
<details>
<summary>转换后的图片保存在哪里？</summary>

点击「保存当前页」会把单页图片下载到默认的下载文件夹；点击「保存全部页（压缩包）」会生成一个 ZIP 压缩包下载，解压后里面就是全部页面的图片。
</details>
<details>
<summary>文档会被上传到服务器吗？</summary>

不会。整个解析、排版和导出过程都在您的浏览器本地完成，文档内容不会离开您的电脑，断网状态下也可以使用。
</details>
<details>
<summary>为什么生成的页面和 Word 里的排版不一样？</summary>

本工具使用浏览器排版引擎重新绘制文档内容，对文字、表格和图片做自动分页处理，但页眉页脚、分栏、批注、特殊字体等复杂版式可能无法与 Word 完全一致，适合快速生成预览图或分享图片。
</details>

## 📁 文件

| 文件 | 说明 |
| --- | --- |
| [`index.html`](index.html) | 完整工具（单文件，含全部样式与脚本） |

- **SHA-256**：`f73da46e24e1b0ecf421e11efabd2bd000fda728622cc8fbe47e4b42f51030b4`
- **体积**：55915 字节（约 54.6 KB）

## 🔗 相关链接

- 🌐 在线使用：<https://www.zhibanku.com/tools/word-to-image.html>
- 🧰 知办库全部在线工具：<https://www.zhibanku.com/tools/>
- 💻 GitHub 源码：<https://github.com/aaqunar-a11y/zhibanku-toolbox/tree/main/tools/word-to-image>
- 🇨🇳 Gitee 镜像（国内）：<https://gitee.com/xie881018/go-go-go/tree/main/tools/word-to-image>

## 📄 许可证

本项目基于 [MIT License](https://opensource.org/licenses/MIT) 开源，可自由使用、修改与分发。

© 2026 知办库 · <https://www.zhibanku.com>
