# 印象衡水老白干 · 微信 SVG 组件规范与 JSON 结构说明

## 1. 品牌视觉令牌（Color & Typography Tokens）

| 用途 | 色值 | 说明 |
| :--- | :--- | :--- |
| 朱砂红（主强调） | `#a3231c` / `#ad3224` / `#8f1e18` | 编号章、印章、主光束、关键标题 |
| 浓酱深棕（标题/深色卡） | `#4c231a` / `#51291f` / `#3a1c15` | 正文重点字、图注底条、深色卡片底 |
| 正文墨灰 | `#2e2a27` | 正文长段落，护眼且沉稳 |
| 哑光高粱金（辅助强调） | `#b58441` / `#cda466` / `#d8bc8a` / `#e8d5b0` | 细线边框、扫光、高粱叶穗、副强调 |
| 宣纸暖米（浅底表面） | `#fbf6ed` / `#f6ede0` / `#fffdf9` | 导读卡、速览卡、画廊卡背景 |

字体栈：
- 标题与导语：`'Songti SC', STSong, SimSun, serif`
- 正文与标签：`-apple-system, BlinkMacSystemFont, 'PingFang SC', 'Microsoft YaHei', sans-serif`
- 章节序号：`Georgia, serif`

## 2. 原始手绘高粱矢量路径（`SORGHUM_PATHS`）

沿用归档原文的摇曳高粱穗造型，用于《本篇速览》封面左侧、收官落印卡左右两侧及底部互动尾标：

```xml
<path fill="#b58441" d="M405 45C511 45 498 15 602 27C510 20 502 48 405 46.6Z"></path>
<path fill="#cda466" d="M468 44C518 33 528 8 583 5C540 5 532 34 468 44ZM503 37Q526 27 592 53Q562 30 503 37Z"></path>
<path fill="none" stroke="#ae7930" stroke-width="1.3" d="M487 41Q520 29 555 9M478 43Q538 28 577 48M553 26Q585 14 608 13M560 26Q593 27 614 48M525 33Q558 14 592 10"></path>
<path fill="#b88540" d="M578 17a4 3 0 1 0 8 1a4 3 0 1 0-8-1M589 11a4 3 0 1 0 8 1a4 3 0 1 0-8-1M600 9a4 3 0 1 0 8 1a4 3 0 1 0-8-1M610 16a4 3 0 1 0 8 1a4 3 0 1 0-8-1M620 12a4 3 0 1 0 8 1a4 3 0 1 0-8-1M605 25a4 3 0 1 0 8 1a4 3 0 1 0-8-1M622 23a4 3 0 1 0 8 1a4 3 0 1 0-8-1M633 18a4 3 0 1 0 8 1a4 3 0 1 0-8-1M640 27a4 3 0 1 0 8 1a4 3 0 1 0-8-1M651 26a4 3 0 1 0 8 1a4 3 0 1 0-8-1M660 34a4 3 0 1 0 8 1a4 3 0 1 0-8-1M636 36a4 3 0 1 0 8 1a4 3 0 1 0-8-1M610 39a4 3 0 1 0 8 1a4 3 0 1 0-8-1M620 41a4 3 0 1 0 8 1a4 3 0 1 0-8-1M594 33a4 3 0 1 0 8 1a4 3 0 1 0-8-1M645 44a4 3 0 1 0 8 1a4 3 0 1 0-8-1M674 39a4 3 0 1 0 8 1a4 3 0 1 0-8-1"></path>
<path fill="#ac3220" d="M584 23a5 4 0 1 0 10 1a5 4 0 1 0-10-1M610 29a5 4 0 1 0 10 1a5 4 0 1 0-10-1M628 29a5 4 0 1 0 10 1a5 4 0 1 0-10-1M650 37a5 4 0 1 0 10 1a5 4 0 1 0-10-1"></path>
```

## 3. 微信公众平台无 `id` 动效实现模式

微信公众号后台会强制剥离所有 `id` 属性，因此凡是依赖 `url(#id)` 或 `id.click` 的 SVG 写法（渐变、蒙版、滤镜、跨节点点击联动）都会失效。改用以下 4 种纯白名单模式：

### 3.1 流光边框（Border Beam）
利用 `stroke-dasharray` + `stroke-dashoffset` 沿矩形周长或直线无限循环：
- 直线：`stroke-dasharray="90 390"`，`values="90;-390"`（反向用 `"-390;90"`）。
- 矩形框（`width=476, height=194`，周长约 `1348`）：`stroke-dasharray="140 1208"`，`values="0;-1348"`。

### 3.2 斜向金光扫过（Shimmer Sheen）
不使用 `<clipPath>`，而是在 `<svg style="overflow:hidden;">` 内用半透明斜向 `<polygon>` 配合 `<animateTransform type="translate">` 从左向右平移掠过。

### 3.3 永久点击揭卡（Click-to-Reveal）
将待揭示内容放在底层，封面放在上层 `<g>` 内；动画标签必须作为封面 `<g>` 的直接子元素：
- `begin="click"`：点击封面自身任意位置即触发，无需 `id`。
- `fill="freeze"`：动画结束后停留在最终隐藏/移出状态。
- `restart="never"`：避免再次误触导致重播跳变。
- `calcMode="spline" keySplines="0.22 1 0.36 1"`：Apple 感丝滑减速曲线。

### 3.4 原生横滑胶片画廊
使用纯行内 CSS 容器：
`overflow-x:auto; white-space:nowrap; -webkit-overflow-scrolling:touch; padding:4px 5% 12px; font-size:0;`
每张卡片设为 `width:84%; display:inline-block; vertical-align:top; white-space:normal;`，内部保持原生 `<img>`，因此读者在微信内仍可点击单张图片全屏放大浏览。

## 4. `article.json` 数据结构说明

```json
{
  "meta": {
    "title": "文章完整标题",
    "subtitle": "——副标题",
    "author": "印象衡水老白干",
    "publish_time": "2026年12月15日 06:30",
    "masthead_badge": "印象衡水老白干 · 专题纪实",
    "lead_eyebrow": "卷首导读 · 12月13日",
    "lead_text": "导读全文段落"
  },
  "top_gif": {
    "src": "images/top_banner.gif",
    "alt": "印象衡水老白干",
    "data_ratio": "0.20875",
    "data_w": "800"
  },
  "hero_photo": {
    "src": "images/hero.jpg",
    "caption": "01 / 培训全景 · 图注说明",
    "data_ratio": "0.6666666666666666"
  },
  "quick_view": {
    "header_title": "本篇双核看点 · 12.13 矩阵赋能",
    "eyebrow": "MATRIX DIGEST · 精选导览",
    "title": "本篇速览",
    "prompt": "轻触朱砂印 · 永久展开双核看点",
    "subline": "底部副说明行",
    "items": [
      { "num": "01", "title": "看点一标题", "desc": "看点一精简说明" },
      { "num": "02", "title": "看点二标题", "desc": "看点二精简说明" }
    ]
  },
  "sections": [
    {
      "num": "01",
      "title": "章节标题",
      "eyebrow": "PART 01 · ENGLISH SUBTITLE",
      "paragraphs": ["正文段落一", "正文段落二"],
      "photo": { "src": "images/p1.jpg", "caption": "02 / 图注", "data_ratio": "0.6666666666666666" },
      "reveal_card": {
        "theme": "light_grid",
        "cover_tag": "导师方法论 · 轻触滑开解锁",
        "title": "卡片标题",
        "cover_subtitle": "封面副标题",
        "cover_keywords": "关键词1  ·  关键词2",
        "header_right": "核心课程模块",
        "items": [
          { "num": "01", "title": "维度一", "desc": "10–12 字以内说明" }
        ],
        "footer": "底部身份/来源说明"
      },
      "gallery": {
        "hint_title": "现场实拍画廊 · 左右滑动切换（3 张）",
        "footer_tip": "轻触任意图片可全屏放大查看细节",
        "items": [
          { "src": "images/g1.jpg", "caption": "04 / 图注", "data_ratio": "0.6666666666666666" }
        ]
      }
    }
  ],
  "closing": {
    "num": "04",
    "title": "全员共创展望",
    "eyebrow": "PART 04 · CO-CREATION",
    "paragraphs": ["收尾正文"],
    "seal_card": {
      "cover_prompt": "轻触此处 · 落印加入老白干全员共创",
      "cover_sub": "为每一位讲述老白干温度的创作者盖章",
      "seal_top": "老白干",
      "seal_bottom": "共创",
      "revealed_title": "印鉴已落 · 讲好老白干故事，传递老白干温度",
      "revealed_sub": "印象衡水老白干 · 员工自媒体矩阵"
    },
    "footer_label": "印象衡水老白干 · 轻触高粱穗互动"
  }
}
```

## 5. 常见防裁切字数参考（基于 `viewBox="0 0 480 ..."`）

- 《本篇速览》条目标题（`16px`）：建议 ≤ 20 个汉字；说明（`12px`）：建议 ≤ 30 个汉字。
- `light_grid` 2×2 瓦片标题（`15px`）：建议 ≤ 8 个汉字；说明（`11.5px`）：建议 ≤ 13 个汉字。
- `dark_stack` 3 层卡标题（`14.5px`）：建议 ≤ 12 个汉字；右侧说明（`11.5–12px`）：建议 ≤ 14 个汉字。
- 卡片底部长资质（`10.2–11px`）：建议 ≤ 40 个汉字，避免左右贴边。
- 任何新增或修改后，必须先运行 `scripts/lint_wechat_html.py`，再在浏览器分别用 `677px` 和 `390px` 宽度点击展开实测。
