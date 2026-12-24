# vivo 官网首页 · 纯静态复刻

> 仓库级的网站板块、技术实现与成员分工说明见根目录 [README.md](../README.md)；本文件主要保留构建与还原说明。

原站：<https://www.vivo.com.cn/>（2026-11 抓取）
产物：`index.html` + `assets/`（页面可见图片、CSS 与图标字体本地化，**零 JavaScript**）

## 打开方式

直接双击 `index.html` 即可（`file://` 下已实测正常，无跨域问题）。
若想用本地服务器：

```powershell
python -m http.server 8000
# 然后访问 http://127.0.0.1:8000/
```

## 目录结构

```
index.html            静态页面（约 120 KB，无 <script>）
assets/
  css/                官方 5 个样式表 + custom.css 补丁
    entry.css  default.css  index.css  header.css  vicon.css
  img/                34 张本地图片（约 7.3 MB）
  fonts/              12 个字体文件（图标字体）
build_site.py         构建脚本（从 _src/d1920.html 重新生成 index.html）
preview-top.png       1440×900 首屏截图
preview-full.png      1440×4200 整页截图
_src/                 原始抓取件（线上 DOM dump、参考截图），仅供重建时用
```

## 做法

1. 用 headless Edge 打开线上页面，`--dump-dom` 拿到 **JS 执行后的完整 DOM**，这样动态 DOM、懒加载图片、导航结构都已经是最终态。
2. 保留官方 5 个 CSS 文件（含图标字体），把其中 `url()` 引用的字体/图片一并下载、改成相对路径。
3. 删掉全部 `<script>`、`<link rel=preload/modulepreload>`，页面因此完全不跑 JS。
4. 图片：`img[src]` / `srcset` / `<source>` 的地址全部下载到 `assets/img/` 后改写成本地路径，`<source>`（webp 多尺寸）已移除，只保留 `<img>` 兜底，避免浏览器回头去请求线上 webp。
5. 入场动画：原站每个模块内联了 `transform: translateY(70px); opacity: 0.7` 这类动画初态（滚动时才由 JS 抹掉）。构建时只对带 `data-animate-pc-prop` 的元素清除这些属性，其他 transform 一律保留（否则固定定位的搜索面板会飞到页面左上角）。
6. `html` 的 `font-size: 71.1111px` 是原站桌面端的 rem 基准，原样保留，布局比例才能对上。

## 还原精度

| 对比 | 结果 |
|---|---|
| 1920×1080 首屏（含顶栏、导航、大 banner） | 像素完全一致（差 0.00%） |
| 1440×4200 整页（含“发现更多”“探索 vivo”卡片与页脚） | 差异 0.13%，集中在卡片阴影/圆角抗锯齿 |

对比用同一版本 Edge 同尺寸截图后逐像素计算，方法见 `build_site.py` 注释。

## 与线上页面的差异（都是 JS 交互，非静态可还原部分）

1. **顶部巨型下拉菜单**：原站 hover「X系列 / S系列 …」会展开带产品列表的面板。静态版保留了 5 组产品列表、40 张产品图的 DOM，但由 CSS `.vp-head-menu{display:none}` 隐藏，不响应 hover；导航只保留悬停文字变色。
2. **搜索面板**：原站点击放大镜弹出搜索浮层（含联想、热词），已删除该浮层节点——它的图标来自运行时注入的 SVG sprite，静态页里会显示成两个巨大字形。
3. **返回顶部**：原站是 `div` + 滚动监听，这里改成 `<a href="#top">` 锚点，配合 `scroll-behavior: smooth` 平滑回顶。
4. **「向下滑动」提示的呼吸动画**：原站由入场动画驱动，静态页里常显（CSS 里已兜底）。

其余版式、字体、颜色、间距、图片裁剪方式与线上一致。

## 重建

```powershell
# 需要 _src/d1920.html（线上 1920 宽度下的 DOM dump）
python build_site.py
```

脚本会重新下载缺失的图片/字体并重写 `index.html`；已有的本地资源不会重复下载。
