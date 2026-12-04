# 假文本生成器

> 生成中文或英文假文本，可调段落数、句子数，一键复制占位内容，适合排版测试与设计稿填充。

[![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg)](https://opensource.org/licenses/MIT)
![Single File](https://img.shields.io/badge/single--file-HTML-orange.svg)
![Zero Dependency](https://img.shields.io/badge/dependencies-0-brightgreen.svg)
![No Network](https://img.shields.io/badge/network-none-success.svg)

**在线使用** <https://www.zhibanku.com/tools/lorem-generator.html> ｜ **全部工具** <https://www.zhibanku.com/tools/>

## 📖 简介

生成中文或英文假文本，可调段落数、句子数，一键复制占位内容，适合排版测试与设计稿填充。

本工具用于生成中文或英文的假文本（占位文本），帮助设计师、前端开发者和内容编辑在排版测试、设计稿填充或预览页面效果时使用。您无需上传任何内容，只需在下方选择语言类型、设置段落数和每段句子数，然后点击「生成文本」按钮，结果就会出现在下方的文本框中。生成后可以点击「复制结果」按钮将内容复制到剪贴板，方便粘贴到您的项目或文档中。整个过程完全在浏览器本地完成，不会上传任何数据。

## ✨ 功能特性

- 生成中文或英文假文本
- 可调段落数、句子数
- 一键复制占位内容
- 适合排版测试与设计稿填充

## 🚀 使用方式

### 在线使用

直接打开 <https://www.zhibanku.com/tools/lorem-generator.html>，无需安装。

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
<summary>生成的假文本可以商用吗</summary>

可以。假文本本身无实际含义，不涉及版权问题，可自由用于商业项目的排版测试和设计预览。
</details>
<details>
<summary>为什么中文假文本读起来有点奇怪</summary>

因为它是随机组合的占位内容，目的是模拟真实文本的长度和密度，并非追求语义通顺，请以排版效果为准。
</details>
<details>
<summary>能生成更多段落吗</summary>

可以。段落数上限为 20，每段句子数上限为 15，足以满足绝大多数页面排版测试需求。
</details>
<details>
<summary>复制结果时提示失败怎么办</summary>

请检查浏览器地址栏右侧的剪贴板权限图标，点击允许后重试；也可以手动选中文本框内容按 Ctrl+C 复制。
</details>

## 📁 文件

| 文件 | 说明 |
| --- | --- |
| [`index.html`](index.html) | 完整工具（单文件，含全部样式与脚本） |

- **SHA-256**：`8b397eb4d6b030c8e4b87dc56909d4d99b1353936417d2f01aad410842ca10bf`
- **体积**：18691 字节（约 18.3 KB）

## 🔗 相关链接

- 🌐 在线使用：<https://www.zhibanku.com/tools/lorem-generator.html>
- 🧰 知办库全部在线工具：<https://www.zhibanku.com/tools/>
- 💻 GitHub 源码：<https://github.com/aaqunar-a11y/zhibanku-toolbox/tree/main/tools/lorem-generator>
- 🇨🇳 Gitee 镜像（国内）：<https://gitee.com/xie881018/go-go-go/tree/main/tools/lorem-generator>

## 📄 许可证

本项目基于 [MIT License](https://opensource.org/licenses/MIT) 开源，可自由使用、修改与分发。

© 2026 知办库 · <https://www.zhibanku.com>
