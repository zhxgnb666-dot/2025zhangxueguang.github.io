# hdml — vivo 官网首页静态复刻（前端课程作业）

本仓库为前端课程作业，最终成果位于 [`2025-front-final-project/`](2025-front-final-project/)。项目以 [vivo 官网首页](https://www.vivo.com.cn/) 为参照，使用 HTML + CSS 完成桌面端首页静态复刻，最终页面不含 JavaScript。

![首屏预览](2025-front-final-project/preview-top.png)

> 本项目仅用于前端课程练习。页面中的文字、图片、商标与外链均来自 vivo 官网，版权归原权利人所有。

## 一、查看方式

1. 直接双击 `2025-front-final-project/index.html`（本地 `file://` 可打开）。
2. 或启动本地服务器：

```powershell
cd 2025-front-final-project
python -m http.server 8000
# 浏览器访问 http://127.0.0.1:8000/
```

建议使用桌面端 Chromium 内核浏览器，窗口宽度 1440px 以上；CSS 中也保留了原站的响应式断点。

## 二、仓库目录

```text
hdml/
├─ 2025-front-final-project/          最终站点
│  ├─ index.html                      最终页面（约 120 KB，无 <script>）
│  ├─ assets/
│  │  ├─ css/                         5 个官方样式表 + custom.css 补丁
│  │  ├─ img/                         34 张本地图片
│  │  └─ fonts/                       12 个字体文件（图标字体等）
│  ├─ build_site.py                   静态化构建脚本
│  ├─ _src/                           抓取的原始 DOM、参考截图
│  ├─ part_header.html                张泽琪：页头结构拆分
│  ├─ part_nav.html                   张泽琪：导航结构拆分
│  ├─ part_main.html                  张泽琪：主体结构拆分
│  ├─ part_footer.html                张泽琪：页脚结构拆分
│  ├─ rendered.html                   张泽琪：整页渲染参考
│  ├─ ref-*.png                       张泽琪：参考截图
│  ├─ preview-top.png / preview-full.png  预览截图
│  └─ README.md                       构建与还原说明
├─ 9.10/ 9.17/ 9.24/ 10.8/ 10.15/ 10.22/ 10.29/ 11.5/
│                                      课程练习
└─ .vscode/
```

## 三、网站板块

先按作业中常见的板块名称做一个对应说明：

| 常见板块 | 本仓库中的对应内容 |
|---|---|
| 登录 / 注册 | 顶部工具栏“个人中心”下拉层中的“登录”“注册”两个链接，指向 vivo 通行证；无本地表单与校验，默认不展开 |
| 轮播图 | 首屏 X500 系列主视觉 Banner；当前为单张静态主视觉，没有多图轮播切换 |
| 导航栏 | 顶部工具栏 + 主导航（7 项）+ 隐藏的产品下拉面板 |
| 列表 | “发现更多”5 个卡片、“探索 vivo”4 个卡片，以及导航面板中的产品列表 |
| 详情 | 无本地详情页；“了解更多 / 立即购买”、卡片等链接指向 vivo 官方机型页或商城 |

### 1. 顶部工具栏（topbar）

- 左侧：品牌、OriginOS、体验店、官网社区。
- 右侧：下载 APP（悬停显示二维码，纯 CSS 实现）、购物车、个人中心。
- 登录 / 注册：位于“个人中心”的下拉层中，保留了两个 `<a>` 链接，分别指向 vivo 通行证的登录页和注册页。原站由 JavaScript 给父级添加 `vp-user-login-box-show` 后展开；静态页没有脚本，因此该下拉默认不显示，也没有本地登录/注册表单、密码校验或用户状态。
- “购物车”“下载 APP”等均为外链，点击后前往 vivo 官方页面。

### 2. 主导航

- 左侧为 vivo 标志，中间 7 个导航项：X 系列、S 系列、Y 系列、iQOO 手机、智能硬件、商城、服务；右侧保留搜索图标。
- 导航文字保留悬停颜色过渡。
- 原站导航下方的 5 组产品下拉面板（共 40 张产品图）仍保留在 DOM 中，但被 CSS `.vp-head-menu{display:none}` 隐藏，静态页无法展开。
- 搜索图标仅保留入口，原站的搜索浮层节点已被移除。

### 3. 首屏大 Banner

- X500 系列主视觉，主文案“直出电影感”，操作按钮“了解更多”“立即购买”，底部有“向下滑动”提示。
- 当前页面的首屏是单张静态主视觉，没有 swiper 分页器、左右切换或自动播放结构。

### 4. 中部双 Banner

两张并排的产品卡片：

- Y600：“万级长续航，山海任我闯。”
- Fold6：“超能AI，随时展开。”

每张卡片都带“了解更多”“立即购买”按钮。

### 5. “发现更多”卡片列表

5 个产品/内容卡片：

1. vivo WATCH 6 — 硬实力，专业随行。
2. S60 系列 — 我喜欢我，有独特星光。
3. vivo Buds Clip 耳夹耳机 — 微光小C环。
4. iQOO 16 — 探索不止，逐光前行。
5. iQOO Neo12 — 2K 185Hz 超冠屏。

卡片为列表形态，点击后跳转对应的 vivo 官方产品页。

### 6. “探索 vivo”内容列表

4 个品牌内容卡片：

- 系统：自然流畅，超有AI。
- 性能：探索自由连接的2030。
- 影像：与用户同享影像创作的愉悦。
- 设计：设计创新，美无止境。

### 7. 右侧悬浮工具条

- “vivo官网体验评价”入口。
- 返回顶部按钮：由原站的 JS 滚动监听改为 `<a href="#top">` 锚点，配合 `scroll-behavior: smooth` 实现平滑回顶。
- 使用固定定位悬浮在页面右侧。

### 8. 页脚

- 5 个链接栏目：了解产品、在线购买、服务支持、商务合作、关于 vivo。
- 联系方式：7×24 小时服务热线 95033、尊享服务热线 400-679-9688、服务监督邮箱 `vivo@vivo.com.cn`。
- 二维码、关注 vivo 入口、语言/地区选择 `Select Location`。
- 版权、隐私政策、用户协议、ICP 备案等链接。

### 9. 列表与详情页面说明

本仓库**没有独立的列表页或详情页**（如 `list.html`、`detail.html`）：

- 列表形态由首页中的“发现更多”“探索 vivo”卡片，以及隐藏导航面板里的产品列表承担。
- 详情由外链承担：“了解更多”“立即购买”、产品卡片、页脚链接等都会跳转到 vivo 官网或官方商城。
- 登录、注册同样不是本仓库实现的本地页面，只是顶部工具栏中保留的官方链接。

![整页预览](2025-front-final-project/preview-full.png)

## 四、技术实现

> 最终页面的样式主体来自原站官方 CSS：`header.css`、`index.css`、`default.css`、`entry.css`、`vicon.css`，另有手写的 `custom.css` 做静态化补丁。下面列出的是这些文件中实际使用到的技术点，并非所有 CSS 都是从零手写。

### 1. HTML 结构

- 使用 `<header>`、`<main>`、`<footer>` 划分大结构；列表使用 `<ul>/<li>`，链接使用 `<a>`，图片使用 `<img>/<picture>`。
- 保留原站大量 `class`、`data-*` 属性（如 `data-animate-pc-prop`、`data-v-*`、`data-head-click-stat`），用于样式定位、动画初始态和原站埋点。
- 页面中没有 `<script>`、`<form>`、`<input>`、`<button>`、`<canvas>`、`<video>`、`<nav>`、`<section>`；登录、注册是外链。

### 2. 布局技术

- **弹性布局（Flexbox）**：顶部工具栏左右两组、主导航、卡片行、按钮组、页脚各列等大量使用 `display:flex` 及其 `justify-content`、`align-items`、`gap` 等属性；官方 CSS 中约 34 处。
- **网格布局（Grid）**：首屏大图的右侧产品组合区域使用 `display:grid`（`banner-large-product`），用于图片叠加组合。
- **定位布局（position）**：
  - `absolute`：下拉面板、二维码浮层、图片角标、装饰元素等；
  - `relative`：作为绝对定位子元素的参照，以及轻微位置偏移；
  - `fixed`：右侧悬浮工具条、返回顶部按钮等；
  - 配合 `top/right/bottom/left`、`transform: translateX(-50%)`、`z-index` 控制位置和层叠顺序。
- **浮动（float）**：少量保留原站的旧式浮动布局（约 6 处）。
- **层级控制**：`z-index` 在页面中大量使用，保证顶栏、下拉层、悬浮工具条压在内容之上。

### 3. 盒子模型

- 通过 `box-sizing: border-box` 将 `padding`、`border` 计入元素宽高，官方 CSS 中约 67 处，便于精确还原尺寸。
- 使用 `width`、`height`、`max-width`、`padding`、`margin`、`border` 控制元素大小与间距。
- 使用 `border-radius`（约 135 处）、`box-shadow`（约 25 处）、`overflow: hidden`（约 32 处）实现圆角、阴影和裁切。
- 图片使用 `object-fit`（约 8 处）配合固定比例的容器，完成不同屏幕下的裁切与填充。

### 4. 字体设置

- `html` 使用原站桌面端 rem 基准 `font-size: 71.1111px`，页面中的尺寸和字号大量使用 `rem`，保持整体比例。
- 使用 `@font-face` 加载图标字体：`Header-icon-pc`、`Header-icon-wap`、`vivo-icons`；导航、购物车、登录等图标通过 `::before` 的 `content` 码点显示。
- 全局字体栈：

```css
font-family: "vivoSansSC", "VIVO-FONT-WEB-BOLD", "VIVO-FONT-NAV-BOLD",
  sans-serif, 微软雅黑;
```

- 通过 `--global-font-family` 等 CSS 变量统一管理字体；标题、正文、辅助文字分别使用不同的 `font-size`、`font-weight`、`line-height`、`letter-spacing`。
- 字体声明中带回退字体（`sans-serif`、微软雅黑），字体文件缺失时仍可正常显示。

### 5. 颜色与视觉

- 在 `:root` 中使用 CSS 变量统一管理品牌色：

```css
--brandColor: #415fff;
--brandDarkColor: #546fff;
--brandHoverColor: rgba(65, 95, 255, 0.73);
```

- 顶栏使用深色背景 `#242933`，辅助文字 `#8a8f99`，主体内容以白色/浅灰为底。
- 链接、按钮、导航使用 `color`、`background-color`、`rgba()` 透明度控制悬停与选中状态。
- 使用 `linear-gradient`、`radial-gradient` 实现渐变背景，使用 `box-shadow` 实现卡片和浮层的立体感。
- 图片作为背景或 `img` 内容展示，配合 `object-fit`、`border-radius`、`overflow` 裁切。

### 6. 响应式

- 官方 CSS 中保留了约 134 处 `@media` 查询，常见断点包括 `1599px`、`1199px`、`1200px`、`768px` 等。
- 包含 `prefers-color-scheme: dark` 规则（约 19 处），用于移动端的深色偏好适配。
- 页面同时保留了桌面端和移动端的部分 DOM/样式类（如 `vp-head-wrap-pc`、`vp-head-wrap-wap`），本项目主要按桌面端进行展示与验证。

### 7. 交互与动效

- 最终页面为 0 个 `<script>`，交互全部来自 CSS 或锚点：
  - 顶部工具栏链接、导航文字、按钮、卡片等的 `:hover` 颜色/位移过渡；
  - “下载 APP”悬停显示二维码；
  - 返回顶部锚点 + `scroll-behavior: smooth`；
  - 约 368 处 `transition`、530 处 `transform`，以及 12 处 `@keyframes`（原站入场动画的定义）。
- `custom.css` 的补丁：
  - 将 `[data-animate-pc-prop]`、`[data-animate-wap-prop]` 的动画初态直接设为终态（`opacity: 1; transform: none`），避免无 JS 时内容发灰/下沉；
  - 隐藏未填充 `src` 的懒加载占位图；
  - 为返回顶部开启平滑滚动。

### 8. 静态化构建

`2025-front-final-project/build_site.py` 负责把线上页面转换成可本地打开的静态页，主要步骤：

1. 使用 headless Edge 打开线上页面并执行 `--dump-dom`，获取 JavaScript 执行后的完整 DOM（`_src/d1920.html` 等）。
2. 保留原站 5 个 CSS 文件，下载 CSS 中 `url()` 引用的字体/图片并改写为相对路径。
3. 删除全部 `<script>`、`<link rel="preload/modulepreload">` 等运行时资源，保证最终页面不执行 JavaScript。
4. 下载 `img[src]`、`srcset`、`<source>` 中的图片到 `assets/img/`，改写地址；移除多尺寸 `<source>`，只保留 `<img>` 兜底。
5. 处理原站入场动画的内联初始状态，只清理带 `data-animate-*` 属性的元素，避免误伤其他 `transform`。
6. 通过 `custom.css` 补充纯 CSS 的滚动、悬停和占位图兜底样式。

## 五、成员分工

### 张学广

- 课程练习：`9.17`、`9.24`、`10.8`、`10.15`、`10.22`、`10.29`、`11.5` 等目录中的表单、定位、浮动、Flex、渐变、盒子模型练习（`9.10` 为占位目录）。
- 最终静态站点：
  - 线上页面抓取与 DOM 静态化；
  - 图片、字体、CSS 资源本地化与路径重写；
  - 去除 JavaScript、处理懒加载和动画初始态；
  - 顶部工具栏、主导航、首屏 Banner、中部双 Banner、“发现更多”、“探索 vivo”、右侧工具条、页脚的最终页面实现与整合；
  - 编写 `build_site.py`、`custom.css`、构建说明 README 和预览截图。
- 主要文件：`index.html`、`assets/`、`build_site.py`、`_src/`、`preview-*.png`、`README.md`。

### 张泽琪

- 完成首页结构拆分与参考稿整理：
  - `part_header.html`：页头结构（顶部工具栏、导航、下拉面板等）；
  - `part_nav.html`：单独的导航结构片段；
  - `part_main.html`：主体内容结构（首屏 Banner、中部 Banner、“发现更多”、“探索 vivo”、右侧工具条等）；
  - `part_footer.html`：页脚结构；
  - `rendered.html`：整页渲染参考；
  - `ref-1280.png`、`ref-top.png`、`ref-full.png`：参考截图。
- 这些文件是从原站导出的结构片段/参考稿，保存在最终项目目录中作为结构拆分与对照材料；最终 `index.html` 与 `build_site.py` 没有直接引用这些 `part_*.html` 文件。最终可运行页面以张学广构建的 `index.html` 为准。

### 板块与分工对应表

| 板块 / 工作 | 张学广 | 张泽琪 |
|---|---|---|
| 顶部工具栏（品牌、OriginOS、体验店、官网社区、下载 APP、购物车、个人中心、登录/注册入口） | 最终页面实现与整合 | `part_header.html` 结构拆分 |
| 主导航、搜索入口、隐藏产品面板 | 最终页面实现与整合 | `part_header.html`、`part_nav.html` 结构拆分 |
| 首屏 X500 大 Banner | 最终页面实现与整合 | `part_main.html` 结构拆分 |
| 中部 Y600 / Fold6 双 Banner | 最终页面实现与整合 | `part_main.html` 结构拆分 |
| “发现更多”5 个卡片 | 最终页面实现与整合 | `part_main.html` 结构拆分 |
| “探索 vivo”4 个卡片 | 最终页面实现与整合 | `part_main.html` 结构拆分 |
| 右侧“体验评价 + 返回顶部”工具条 | 最终页面实现与整合 | `part_main.html` 结构拆分 |
| 页脚 | 最终页面实现与整合 | `part_footer.html` 结构拆分 |
| 整页渲染参考 | — | `rendered.html`、`ref-*.png` |
| 构建、资源本地化、预览与构建文档 | `build_site.py`、`assets/`、`index.html`、`preview-*.png`、`README.md` | — |

## 六、还原效果与已知限制

根据 `2025-front-final-project/README.md` 的记录：

- 1920×1080 首屏（含顶栏、导航、大 Banner）与线上页面逐像素对比，差异约 0.00%；
- 1440×4200 整页对比，差异约 0.13%，主要集中在卡片阴影/圆角抗锯齿。

已知限制（均为静态化的取舍）：

1. **登录/注册**：只保留“个人中心”下拉中的官方链接；由于原站用 JS 添加 `vp-user-login-box-show` 才能展开，静态页该下拉默认不显示，也没有本地登录页、表单或校验。
2. **顶部产品菜单**：5 组产品下拉面板的 DOM 仍在页面中，但被 CSS 隐藏，无法像原站那样悬停展开。
3. **搜索面板**：原站搜索浮层依赖运行时 SVG/JS，已移除，只保留搜索图标。
4. **轮播/自动播放**：当前首屏是单张主视觉，没有多图轮播；原站的入场动画在静态页中被设为直接显示终态。
5. **列表/详情/购物车**：没有本地列表页、详情页、购物车页；相关入口均外链到 vivo 官方站点或商城。
6. **部分资源地址**：页面主体所需的 CSS、图片和图标字体已放在 `assets/`；原站用于懒加载的 `data-*` 地址、隐藏面板数据以及内联 `@font-face` 中少量品牌字体仍保留线上地址，断网或域名失效时按字体栈/占位图规则回退，不影响主体结构。

## 七、课程练习目录

以下为张学广提交的课堂练习，主要用于练习 HTML/CSS 基础：

| 目录 | 主要内容 |
|---|---|
| `9.17` | 表单、简单 JavaScript 校验 |
| `9.24` | 表单控件、下拉列表、表格 |
| `10.8` | 内联样式、HTML 列表与文档结构 |
| `10.15` | 文本控制与盒子模型（字重、字号、行高） |
| `10.22` | 背景颜色/图片、盒子阴影、线性与径向渐变、表格 |
| `10.29` | 浮动、固定/绝对/相对/吸顶定位 |
| `11.5` | Flex 布局、六种常见布局、骰子练习 |

## 八、重建最终页面

```powershell
cd 2025-front-final-project
python build_site.py
```

需要 `_src/d1920.html`（线上 1920 宽度下的 DOM dump）；脚本会重新下载缺失的图片/字体并重写 `index.html`，已有的本地资源不会重复下载。详细说明见 [`2025-front-final-project/README.md`](2025-front-final-project/README.md)。

## 九、说明

- 页面参照的 vivo 官网内容抓取时间约为 2026-11，官网后续改版后与本仓库内容可能存在差异。
- 本仓库是课程练习作品，不是 vivo 官方站点；所有商标、图片、文案和外部链接归原权利人所有。
