# laobaigan-wechat-interactive-layout

面向「印象衡水老白干」微信公众号的**原生白名单 SVG 交互排版**跨 Agent 技能包。遵循通用 Agent Skills 规范，无平台专属工具依赖，可直接供 **Antigravity、Claude Code、Codex、Cursor** 等任意支持 Markdown 技能与 Python 3 的 Agent 复用。

## 核心特性

- **原版品牌顶图无损保留**：`#wechat-content` 首位强制原样保留顶部品牌 GIF（内置 `assets/top_banner.gif`），严禁裁切、替换、删除或叠加遮罩。
- **100% 微信原生白名单合规**：零 `<script>`、零 `<style>`、零 `on*` 事件、零 SVG `id`、零渐变/滤镜/蒙版/裁剪路径，全部交互基于 SVG SMIL（`begin="click"`、`fill="freeze"`、`restart="never"`）与纯行内 CSS。
- **7 大可组合交互模块**：
  1. 顶部原版品牌 GIF
  2. 流光金边卷首眉签与导读卡（`stroke-dashoffset` 双色流光边框）
  3. 「朱砂启封」《本篇速览》（点击永久展开）
  4. 动态章节标头（朱砂编号章 + 呼吸点 + 循环流光底线）
  5. 双风格点击滑开卡片（浅宣纸 2×2 四维卡左滑 / 浓酱烫金 3 层卡右滑）
  6. 原生横滑胶片画廊（保留微信点击全屏放大图片能力）
  7. 收官「轻触落印」互动印章 + 摇曳高粱穗尾标彩蛋
- **零第三方依赖**：渲染与校验脚本均仅依赖 Python 3 标准库，开箱即用。

## 一键安装

在终端运行以下命令即可安装至 `~/.agents/skills/laobaigan-wechat-interactive-layout`（若本机存在 `~/.claude` 或 `~/.codex`，会自动建立软链接；已安装时自动拉取最新更新）：

```bash
curl -fsSL https://raw.githubusercontent.com/didi4007/laobaigan-wechat-interactive-layout/main/install.sh | bash
```

或手动克隆：

```bash
git clone https://github.com/didi4007/laobaigan-wechat-interactive-layout.git ~/.agents/skills/laobaigan-wechat-interactive-layout
```

## 快速使用（CLI）

1. 参考 [examples/sample_article.json](./examples/sample_article.json) 准备 `article.json` 与 `images/` 素材目录。
2. 一键渲染纯微信正文与本地预览页：

```bash
python3 "$HOME/.agents/skills/laobaigan-wechat-interactive-layout/scripts/render_wechat_interactive.py" \
  --config /path/to/article.json \
  --out-dir /path/to/output_dir
```

3. 执行微信白名单自动化检查（全部 `PASS` 且退出码为 `0`）：

```bash
python3 "$HOME/.agents/skills/laobaigan-wechat-interactive-layout/scripts/lint_wechat_html.py" \
  /path/to/output_dir/wechat_body_pure.html \
  --images-dir /path/to/output_dir/images
```

4. 启动本地服务并在浏览器检查 `677px` 桌面与 `390px` 手机视图及全部点击/横滑交互：

```bash
python3 -m http.server 18765 --bind 127.0.0.1 --directory /path/to/output_dir
```

## 详细规范

- 完整工作流与硬性红线见 [SKILL.md](./SKILL.md)
- 品牌色板、矢量高粱路径、无 `id` 动效模式与 `article.json` 字段说明见 [references/svg-components.md](./references/svg-components.md)
