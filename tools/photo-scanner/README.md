# 图片整理成扫描件

> 图片整理成扫描件在线工具：上传不规则拍摄的文档照片，自动识别纸张四角并透视校正、旋转拉直与清晰增强，支持灰度、黑白扫描效果，一键保存高清图片，全部在浏览器本地处理不上传。

[![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg)](https://opensource.org/licenses/MIT)
![Single File](https://img.shields.io/badge/single--file-HTML-orange.svg)
![Zero Dependency](https://img.shields.io/badge/dependencies-0-brightgreen.svg)
![No Network](https://img.shields.io/badge/network-none-success.svg)

**在线使用** <https://www.zhibanku.com/tools/photo-scanner.html> ｜ **全部工具** <https://www.zhibanku.com/tools/>

## 📖 简介

图片整理成扫描件在线工具：上传不规则拍摄的文档照片，自动识别纸张四角并透视校正、旋转拉直与清晰增强，支持灰度、黑白扫描效果，一键保存高清图片，全部在浏览器本地处理不上传。

图片整理成扫描件工具可以把手机拍歪、透视变形、边缘不规则的纸质文档照片整理成标准的扫描件图片。点击下方「选择图片」按钮上传一张或多张照片（也可以把图片直接拖进来或粘贴），工具会自动识别纸张四角并做透视校正；如果自动裁边不贴合，您可以在左侧原图上拖动四个蓝色圆点手动对齐；在下方选择滤镜效果和输出尺寸后，点击「保存当前页」按钮即可把处理结果保存为高清图片到本地。所有处理都在浏览器本地完成，图片不会上传到服务器。

## ✨ 功能特性

- 图片整理成扫描件在线工具：上传不规则拍摄的文档照片
- 自动识别纸张四角并透视校正、旋转拉直与清晰增强
- 支持灰度、黑白扫描效果
- 一键保存高清图片
- 全部在浏览器本地处理不上传

## 🚀 使用方式

### 在线使用

直接打开 <https://www.zhibanku.com/tools/photo-scanner.html>，无需安装。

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
<summary>图片整理成扫描件后还能重新保存吗？</summary>

可以。处理好之后点击「保存当前页」按钮就会把当前结果保存成 PNG 或 JPG 文件；也可以切回某一页重新调整四角、滤镜后再点一次保存。
</details>
<details>
<summary>自动识别四角不准确怎么办？</summary>

在左侧原图上拖动四个蓝色圆点，把它们移到纸张的四个角上即可，右侧预览会立即更新。调整完还可以点击「保存当前页」导出结果。
</details>
<details>
<summary>支持一次整理多张照片吗？</summary>

支持。一次可以选择多张图片，下方会显示页码缩略图，点击缩略图可以切换到对应页面，处理好后使用「保存全部页」按钮即可逐张保存。
</details>
<details>
<summary>处理过程中图片会被上传吗？</summary>

不会。所有裁边、透视校正和滤镜增强都在您的浏览器本地完成，不会上传到服务器，断网状态下也能使用。
</details>

## 📁 文件

| 文件 | 说明 |
| --- | --- |
| [`index.html`](index.html) | 完整工具（单文件，含全部样式与脚本） |

- **SHA-256**：`ddd52cfb2b4e6ac12e4ff46f49c23c02bbbf6528d13fa1d47f921a1cd17a8f95`
- **体积**：44275 字节（约 43.2 KB）

## 🔗 相关链接

- 🌐 在线使用：<https://www.zhibanku.com/tools/photo-scanner.html>
- 🧰 知办库全部在线工具：<https://www.zhibanku.com/tools/>
- 💻 GitHub 源码：<https://github.com/aaqunar-a11y/zhibanku-toolbox/tree/main/tools/photo-scanner>
- 🇨🇳 Gitee 镜像（国内）：<https://gitee.com/xie881018/go-go-go/tree/main/tools/photo-scanner>

## 📄 许可证

本项目基于 [MIT License](https://opensource.org/licenses/MIT) 开源，可自由使用、修改与分发。

© 2026 知办库 · <https://www.zhibanku.com>
