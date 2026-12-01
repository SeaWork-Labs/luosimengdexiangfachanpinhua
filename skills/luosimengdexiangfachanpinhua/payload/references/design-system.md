# Design System 设计系统规范

## 概述

本设计系统为阶段5 原型生成提供统一视觉规范，确保输出一致、专业、且**不显套路化**。主色采用品牌蓝 `#1677FF`（Ant Design 体系），同时满足 PC 端（960px）与移动端（430px）两种形态。

**改动说明**：v3.0.0 起以原「PM 原型生成与走查」的设计系统为基底（色彩/字体/间距/圆角/阴影/组件规范更完整），补入本技能原有的「可访问基础」「空 / 加载 / 错误态」两节。

**重要**：当用户未指定设计/风格要求时，自动套用下方「无 AI 味道」风格基线；用户已指定则以其为准。

---

## 风格基线（无 AI 味道）— 默认启用

当用户未给出任何设计/风格要求时，按此基线生成，**避免 AI 生成界面常见的套路化表现**：

### 禁止的 AI 套路（除非用户明确要求）
- 渐变 hero、玻璃拟态、滥用大圆角（>12px）+ 大范围柔和投影
- 居中留白堆砌、信息密度过低（B 端尤其要避免）
- emoji 当图标、假插画 / 占位图凑版面
- 千篇一律的"科技蓝紫"、Inter/Roboto 强行 letter-spacing
- "AI 助手"悬浮球、无意义装饰动画

### 默认基线（克制、贴业务）
- **单主色 + 中性灰阶**：语义色（成功/警告/错误）仅在表意时使用，不装饰
- **4px 间距体系 + 清晰字号层级**（见下文，沿用）
- **真实字段名与示例数据**：不写 lorem ipsum，用贴合业务的真实命名
- **按产品类型定密度**：B 端密（表格/表单为主）、C 端疏（留白更多）
- **系统字体栈**（见下文，沿用），不用外链字体
- **阴影/圆角只为层级服务**：克制使用，不堆砌

---

## 色彩体系

### 主色调

| 名称 | 色值 | 用途 |
|------|------|------|
| Primary | `#1677FF` | 主按钮、链接、强调元素、选中态 |
| Primary Hover | `#0958D9` | 主按钮悬停 / active 状态 |
| Primary Light | `#E6F0FF` | 主色浅背景、选中状态背景 |

### 中性色

| 名称 | 色值 | 用途 |
|------|------|------|
| Text Primary | `#1F2937` | 主要文字、标题 |
| Text Secondary | `#6B7280` | 次要文字、辅助说明 |
| Text Disabled | `#9CA3AF` | 禁用状态文字 |
| Border | `#E5E7EB` | 边框、分割线 |
| Background | `#F9FAFB` | 页面背景 |
| Surface | `#FFFFFF` | 卡片、弹窗、面板背景 |

### 功能色（Ant Design 语义）

| 名称 | 色值 | 用途 |
|------|------|------|
| Success | `#52C41A` | 成功状态、正向操作（涨） |
| Success Dark | `#389E0D` | 成功文字、hover |
| Warning | `#FAAD14` | 警告状态、需注意 |
| Warning Dark | `#D48806` | 警告文字、hover |
| Error | `#FF4D4F` | 错误状态、删除操作（跌） |
| Error Dark | `#D9363C` | 错误 hover |
| Info | `#1677FF` | 提示信息、中性通知（同主色） |

### 色彩使用规则

- 主色调使用比例不超过整体色彩的 20%
- 文字必须在白色背景上保证 4.5: 1 以上对比度
- 错误色仅用于错误提示和删除操作，不用于主按钮
- 禁用状态统一使用 `opacity: 0.5` 配合 `cursor: not-allowed`

---

## 字体规范

### 字体栈

```css
font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", "PingFang SC", "Microsoft YaHei", Roboto, "Helvetica Neue", Arial, sans-serif;
```

### 字号层级

| 层级 | 字号 | 字重 | 行高 | 用途 |
|------|------|------|------|------|
| H1 | 24px | 600 | 1.3 | 页面主标题 |
| H2 | 20px | 600 | 1.4 | 区块标题、卡片标题 |
| H3 | 16px | 600 | 1.5 | 小标题、表单分组标题 |
| Body | 14px | 400 | 1.6 | 正文内容 |
| Caption | 12px | 400 | 1.5 | 辅助文字、说明文字 |
| Label | 12px | 500 | 1.5 | 表单标签、徽章文字 |

### 字体规则

- 所有字号基于 14px 基准，使用 2px 递增（12/14/16/20/24）
- 标题使用 semibold(600) 字重，正文使用 regular(400)
- 中文场景下行高不低于 1.5
- 单行文字溢出使用 `text-overflow: ellipsis`

---

## 间距规范

### 基础间距

以 **4px** 为基准单位：

| Token | 值 | 用途 |
|-------|-----|------|
| space-1 | 4px | 图标与文字间距、紧凑内联间距 |
| space-2 | 8px | 小组件内间距、行内元素间距 |
| space-3 | 12px | 表单元素间距、列表项间距 |
| space-4 | 16px | 标准卡片内边距、表单组间距 |
| space-5 | 20px | 区块间距 |
| space-6 | 24px | 大卡片内边距、模态框内边距 |
| space-8 | 32px | 页面级区块间距 |
| space-10 | 40px | 页面头部与内容间距 |
| space-12 | 48px | 大区块分隔 |

### 布局规范

- **PC 端主内容区最大宽度：960px，居中显示**
- **移动端容器宽度：430px，居中显示**（模拟手机视口，页面外层用 `.mobile-frame` 包裹居中）
- 页面水平内边距：移动端 16px，桌面端 24px
- 卡片内边距：标准 16px，宽松 24px
- 表单项垂直间距：16px
- 按钮组水平间距：8px
- 网格间隙：16px（标准）、24px（宽松）

---

## 圆角规范

| Token | 值 | 用途 |
|-------|-----|------|
| radius-sm | 4px | 小按钮、输入框、标签 |
| radius-md | 8px | 标准按钮、卡片、弹窗 |
| radius-lg | 12px | 大卡片、面板、模态框 |
| radius-xl | 16px | 特殊容器、引导卡片 |
| radius-full | 9999px | 圆形按钮、头像、徽章 |

---

## 阴影规范

| Token | 值 | 用途 |
|-------|-----|------|
| shadow-sm | `0 1px 2px rgba(0,0,0,0.05)` | 轻微提升，如悬停状态 |
| shadow-md | `0 4px 6px rgba(0,0,0,0.07)` | 标准卡片 |
| shadow-lg | `0 10px 15px rgba(0,0,0,0.1)` | 下拉菜单、弹窗 |
| shadow-xl | `0 20px 25px rgba(0,0,0,0.1)` | 模态框、抽屉 |

---

## 组件样式规范

### 按钮

#### 主按钮（Primary）

```css
.btn-primary {
  background: #1677FF;
  color: #FFFFFF;
  padding: 8px 16px;
  border-radius: 8px;
  font-size: 14px;
  font-weight: 500;
  border: none;
  cursor: pointer;
}
.btn-primary:hover {
  background: #0958D9;
}
.btn-primary:active {
  background: #0958D9;
}
.btn-primary:disabled {
  opacity: 0.5;
  cursor: not-allowed;
}
```

#### 次要按钮（Secondary）

```css
.btn-secondary {
  background: #FFFFFF;
  color: #374151;
  padding: 8px 16px;
  border-radius: 8px;
  font-size: 14px;
  font-weight: 500;
  border: 1px solid #E5E7EB;
  cursor: pointer;
}
.btn-secondary:hover {
  background: #F9FAFB;
  border-color: #D1D5DB;
}
```

#### 文字按钮（Text）

```css
.btn-text {
  background: transparent;
  color: #1677FF;
  padding: 8px 16px;
  border: none;
  font-size: 14px;
  font-weight: 500;
  cursor: pointer;
}
.btn-text:hover {
  background: #E6F0FF;
}
```

#### 危险按钮（Danger）

```css
.btn-danger {
  background: #FF4D4F;
  color: #FFFFFF;
  padding: 8px 16px;
  border-radius: 8px;
  font-size: 14px;
  font-weight: 500;
  border: none;
  cursor: pointer;
}
.btn-danger:hover {
  background: #D9363C;
}
```

**按钮尺寸**：

| 尺寸 | 高度 | 水平内边距 | 字号 |
|------|------|------------|------|
| Small | 28px | 12px | 12px |
| Medium（默认） | 36px | 16px | 14px |
| Large | 44px | 24px | 16px |

### 输入框

```css
.input {
  height: 36px;
  padding: 8px 12px;
  border: 1px solid #E5E7EB;
  border-radius: 8px;
  font-size: 14px;
  color: #1F2937;
  background: #FFFFFF;
  width: 100%;
}
.input:focus {
  border-color: #1677FF;
  outline: 2px solid #BAE0FF;
  outline-offset: 0;
}
.input::placeholder {
  color: #9CA3AF;
}
.input:disabled {
  background: #F3F4F6;
  cursor: not-allowed;
}
```

**输入框状态**：

| 状态 | 样式 |
|------|------|
| 默认 | border: #E5E7EB |
| 聚焦 | border: #1677FF + outline: #BAE0FF |
| 错误 | border: #FF4D4F + 下方显示红色错误文案 |
| 禁用 | background: #F3F4F6, opacity: 0.5 |
| 只读 | background: #F9FAFB, border: #E5E7EB |

### 卡片

```css
.card {
  background: #FFFFFF;
  border-radius: 12px;
  padding: 16px;
  box-shadow: 0 4px 6px rgba(0,0,0,0.07);
  border: 1px solid #E5E7EB;
}
```

**卡片变体**：

| 变体 | 样式差异 |
|------|----------|
| 标准卡片 | 含阴影 + 边框 |
| 简洁卡片 | 仅边框，无阴影 |
| 可悬停卡片 | 标准样式 + hover 时 shadow-lg |
| 选中卡片 | border-color: #1677FF + 左上角蓝色标记 |

### 表格

```css
.table {
  width: 100%;
  border-collapse: collapse;
  font-size: 14px;
}
.table th {
  background: #F9FAFB;
  padding: 12px 16px;
  text-align: left;
  font-weight: 600;
  color: #374151;
  border-bottom: 1px solid #E5E7EB;
}
.table td {
  padding: 12px 16px;
  border-bottom: 1px solid #F3F4F6;
  color: #1F2937;
}
.table tr:hover td {
  background: #F9FAFB;
}
```

### 标签/徽章

```css
.badge {
  display: inline-flex;
  align-items: center;
  padding: 2px 8px;
  border-radius: 9999px;
  font-size: 12px;
  font-weight: 500;
}
.badge-primary { background: #E6F0FF; color: #0958D9; }
.badge-success { background: #F6FFED; color: #389E0D; }
.badge-warning { background: #FFFBE6; color: #D48806; }
.badge-error { background: #FFF1F0; color: #D9363C; }
```

### 导航栏

**顶部导航栏**：

```css
.navbar {
  height: 64px;
  background: #FFFFFF;
  border-bottom: 1px solid #E5E7EB;
  padding: 0 24px;
  display: flex;
  align-items: center;
  justify-content: space-between;
}
```

**侧边栏**：

```css
.sidebar {
  width: 240px;
  background: #FFFFFF;
  border-right: 1px solid #E5E7EB;
  padding: 16px 0;
}
.sidebar-item {
  padding: 10px 16px;
  color: #6B7280;
  cursor: pointer;
}
.sidebar-item:hover {
  background: #F9FAFB;
  color: #374151;
}
.sidebar-item.active {
  background: #E6F0FF;
  color: #1677FF;
  border-right: 3px solid #1677FF;
}
```

---

## 响应式与移动端

| 形态 | 容器宽度 | 说明 |
|------|----------|------|
| PC | 主内容区 ≤ 960px，居中 | 桌面端完整布局 |
| 移动端 | 容器 430px，居中 | 用 `.mobile-frame` 包裹，模拟手机视口（高可设 100%/固定高度） |

**移动端容器示例**：

```css
.mobile-frame {
  width: 430px;
  margin: 0 auto;
  background: #FFFFFF;
  min-height: 100vh;
  box-shadow: 0 4px 16px rgba(0,0,0,0.08);
  overflow-x: hidden;
}
```

**响应式断点（PC 自适应时）**：

| 断点 | 宽度 | 说明 |
|------|------|------|
| Mobile | < 640px | 单列布局，堆叠显示 |
| Tablet | 640px - 1024px | 双列布局，侧边栏可收起 |
| Desktop | > 1024px | 完整布局，960px 内容区居中 |

---

## 动画与过渡

| 场景 | 时长 | 缓动函数 |
|------|------|----------|
| 按钮悬停 | 150ms | ease-in-out |
| 卡片悬停提升 | 200ms | ease-out |
| 弹窗出现 | 200ms | cubic-bezier(0.16, 1, 0.3, 1) |
| 弹窗消失 | 150ms | ease-in |
| 页面切换 | 300ms | ease-in-out |
| Toast 提示 | 300ms | ease-out |

---

## Z-Index 层级

| 层级 | Z-Index | 元素 |
|------|---------|------|
| Base | 0 | 普通内容 |
| Sticky | 10 | 吸顶元素 |
| Dropdown | 50 | 下拉菜单 |
| Modal Backdrop | 100 | 弹窗遮罩 |
| Modal | 110 | 弹窗内容 |
| Toast | 200 | 全局提示 |
| Tooltip | 300 | 工具提示 |
| Debug | 310 | 角色切换器等调试浮层 |

---

## 墨刀导入约束（硬性）

- 仅使用标准 HTML5 标签（div / section / button / input / table 等）。
- **禁止任何外部 CDN、外链字体、外链图片、外链脚本**（含 unpkg、jsdelivr、Google Fonts）。所有 CSS/JS 内联或多文件随包。
- 多文件时 `index.html` 必须位于 zip 根目录；相对路径引用（`./style.css`、`pages/xxx.html`）。
- 不使用需要运行时的框架（React/Vue 等）；仅原生 JS。
- 原型必须能**离线双击打开**——零外链同时服务于「墨刀可导入」与「本地可预览」两个目标。

---

## 可访问基础

- `img` 必须有 `alt`（装饰性 SVG 用 `aria-hidden="true"`）
- `label` 的 `for` 与输入框 `id` 关联
- 可点击元素有 `:focus-visible` 样式（默认 2px 主色描边即可）
- 颜色不作为唯一信息载体（状态必须同时有文字）
- 表格用 `<th scope="col">`

---

## 空 / 加载 / 错误态

```html
<div class="empty">
  <svg width="48" height="48" viewBox="0 0 48 48"><!-- 线性图标，非插画 --></svg>
  <p>暂无密封点数据</p>
  <button class="btn btn-primary">新建密封点</button>
</div>
```

空状态必须给出下一步动作按钮，不能只写「暂无数据」。

| 状态 | 触发 | 要求 |
|------|------|------|
| 空 | 列表无数据 | 引导文案 + 下一步动作按钮 |
| 加载 | 异步查询中 | 骨架屏或 loading 提示，不是空白 |
| 错误 | 请求失败 | 明确错误原因 + 重试入口 |
| 无权限 | 角色越权 | 明确提示，不是空白页 |

写操作同理三态：成功（Toast + 数据更新）/ 失败（原因可辨）/ 校验中（按钮禁用）。
