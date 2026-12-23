---
name: laobaigan-wechat-interactive-layout
description: >-
  将「印象衡水老白干」微信公众号文章草稿或既有 HTML 升级为 100% 微信公众平台原生白名单兼容的交互式排版（严格保留顶部原版品牌 GIF
  不动，集成流光金边卷首导读、朱砂启封《本篇速览》、动态章节标头、双风格点击滑开卡片、原生横滑胶片画廊、轻触落印互动印章与摇曳高粱尾标）。
  适用于：公众号排版升级、微信原生 SVG 交互制作、保留顶图 GIF 增强动效与视觉层次。
---

# 印象衡水老白干 · 微信原生交互排版技能

本技能遵循通用 Agent Skills 规范，无平台专属工具依赖，可直接被 Antigravity、Claude Code、Codex、Cursor 等任意支持 Markdown 技能与 Python 3 的 Agent 复用。

## 硬性红线（Non-Negotiable Constraints）

1. **顶部原版品牌 GIF 严禁改动**：`#wechat-content` 的第一个视觉元素必须原样保留顶部品牌 GIF（默认复用本技能 `assets/top_banner.gif`，或保留源稿自带顶图 GIF），保留 `data-ratio="0.20875"` 与 `data-w="800"`（或源图原始比例），严禁裁切、替换、删除或在其上叠加文字/遮罩。
2. **100% 微信公众号原生白名单兼容**：正文 `#wechat-content` 内严禁出现以下任何内容：
   - `<script>`、`<style>`、`on*` 事件属性、`javascript:` 链接
   - 任意 `<svg>` 内的 `id="..."` 属性（微信后台会剥离所有 `id`）
   - `<linearGradient>`、`<radialGradient>`、`<clipPath>`、`<mask>`、`<filter>`、`<foreignObject>`、`url(#...)`
   - 所有动效与点击展开必须仅依赖微信白名单支持的 SVG SMIL（`<animate>` / `<animateTransform>`，配合 `begin="click"`、`fill="freeze"`、`restart="never"`）与纯行内 CSS。
3. **严禁虚构事实**：禁止编造原稿未提供的数据、日期、人物头衔或引语。
4. **克制国潮品牌视觉**：统一采用朱砂红 `#a3231c`、浓酱深棕 `#4c231a` / `#51291f`、哑光高粱金 `#b58441` / `#cda466`、宣纸暖米 `#fbf6ed` / `#f6ede0`；禁用高饱和霓虹色块与无节制叠加特效。

## 7 大可组合交互模块

| 模块 | 何时启用 | 微信原生实现方式 |
| :--- | :--- | :--- |
| 0. 顶部原版 GIF | 每篇必选 | 原样保留 `<img>`，不叠加任何元素 |
| 1. 流光金边卷首眉签与导读卡 | 每篇必选 | SVG `stroke-dashoffset` 双色流光边框 + 细金线展开 + 徽章扫光 |
| 2. 「朱砂启封」《本篇速览》 | 有 2–3 条核心看点时启用 | 点击朱砂「启」印，封面 `<g>` 上移淡出，`fill="freeze"` 永久展开 |
| 3. 动态章节标头 | 每个大段落前 | 朱砂编号章 + 呼吸点 + 循环流光底线 |
| 4. 双风格点击滑开卡片 | 嘉宾方法论 / 重点结论拆解 | `light_grid`（浅宣纸 2×2 四维卡，左滑）或 `dark_stack`（浓酱烫金 3 层卡，右滑） |
| 5. 原生横滑胶片画廊 | 2–6 张同主题组图 | `overflow-x:auto; white-space:nowrap;` 行内样式容器，保留微信原生点击放大 |
| 6. 轻触落印印章 + 摇曳高粱尾标 | 文章收官 | 点击揭开「老白干共创」旋转朱砂印鉴；底部保留原版高粱穗点击弹跳彩蛋 |

## 标准执行流程（4 步）

1. **梳理素材与核对事实**
   - 收集原稿正文、全部实拍图片（复制到输出目录 `images/`）、标题、作者、发布时间。
   - 若源稿自带顶部品牌 GIF，优先原样保留；若无，由渲染脚本自动拷贝本技能 `assets/top_banner.gif`。
2. **编写 `article.json` 并一键渲染**
   - 参照 [examples/sample_article.json](./examples/sample_article.json) 的字段格式生成当前文章的 `article.json`。
   - 执行渲染脚本（仅依赖 Python 3 标准库）：
     ```bash
     python3 <skill_dir>/scripts/render_wechat_interactive.py \
       --config <output_dir>/article.json \
       --out-dir <output_dir>
     ```
   - 如需扩展新 SVG 组件，先查阅 [references/svg-components.md](./references/svg-components.md)，并严守白名单红线。
3. **运行白名单自动化校验（必须全 PASS）**
   ```bash
   python3 <skill_dir>/scripts/lint_wechat_html.py \
     <output_dir>/wechat_body_pure.html \
     --images-dir <output_dir>/images
   ```
   退出码必须为 `0`；若存在任意 `FAIL`，修复后重跑直到全部通过。
4. **真实浏览器验收后交付**
   - 使用 `python3 -m http.server 18765 --bind 127.0.0.1 --directory <output_dir>` 启动临时本地服务（验收完毕后关闭）。
   - 打开 `wechat_preview.html`，验证：全部图片正常加载且控制台无报错；桌面 `677px` 与手机 `390px` 均无横向溢出；逐一点击所有交互卡片确认文字清晰无裁切；横滑画廊可顺滑切换；「重置所有交互」可复原封面。
   - 交付 `wechat_preview.html` 与 `wechat_body_pure.html` 时，提醒用户：若本地粘贴，需将 `images/*.jpg` 与顶图替换为素材库外链，并在手机微信「预览」中终审一次 `begin="click"` 手感。

## 技能资源索引

- 品牌色板、矢量高粱路径、无 `id` 动效技巧与 `article.json` 字段说明：[references/svg-components.md](./references/svg-components.md)
- 零依赖渲染脚本：[scripts/render_wechat_interactive.py](./scripts/render_wechat_interactive.py)
- 零依赖微信白名单检查脚本：[scripts/lint_wechat_html.py](./scripts/lint_wechat_html.py)
- 已验收实战配置样例：[examples/sample_article.json](./examples/sample_article.json)
- 原版品牌顶部 GIF 备份：[assets/top_banner.gif](./assets/top_banner.gif)
