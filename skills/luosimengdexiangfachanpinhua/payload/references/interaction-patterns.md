# Interaction Patterns 交互模式库

## 概述

本文件定义了原型生成中常见的交互模式，供阶段5 规划页面交互时参考使用。所有模式均基于原生 JavaScript 实现，不依赖外部框架。

---

## 1. 列表页模式 (List Page Pattern)

### 1.1 标准列表页

**页面结构**：
```
[页面标题 + 操作按钮（新建）]
[筛选区域：搜索框 + 筛选条件 + 重置按钮]
[数据表格：表头 + 行数据 + 行操作]
[分页组件]
```

**交互行为**：
- 点击"新建"按钮 → 跳转到表单页或弹出创建弹窗
- 搜索框输入后按 Enter 或失焦触发搜索（添加 debounce 300ms）
- 筛选条件变更后自动触发筛选
- 点击"重置"清除所有筛选条件，恢复初始列表
- 表格行悬停显示操作按钮（编辑/删除/查看）
- 分页点击切换页码，保持当前筛选条件
- 列表为空时显示空状态插画 + 引导文案

**必须实现的元素**：
- [ ] 搜索框（支持 placeholder、清空按钮）
- [ ] 筛选条件（下拉选择/日期范围/状态标签）
- [ ] 数据表格（支持排序、列宽调整）
- [ ] 行内操作（编辑/删除/查看详情按钮）
- [ ] 分页组件（上一页/下一页/页码跳转/每页条数选择）
- [ ] 空状态（插画 + "暂无数据"文案 + "新建"引导按钮）
- [ ] 加载状态（表格区域显示骨架屏或 loading 动画）

### 1.2 卡片列表页

**适用场景**：内容型列表（如文章、商品、项目卡片）

**页面结构**：
```
[页面标题 + 操作按钮]
[筛选/排序栏]
[卡片网格布局：2-4列]
[分页或无限滚动]
```

**交互行为**：
- 卡片悬停显示阴影提升 + 操作按钮
- 点击卡片进入详情页
- 排序切换后重新排列卡片

---

## 2. 表单页模式 (Form Page Pattern)

### 2.1 标准表单页

**页面结构**：
```
[面包屑导航]
[页面标题 + 副标题说明]
[表单区域：分组标题 + 表单项]
[底部操作栏：取消 + 保存/提交]
```

**交互行为**：
- 表单项失焦时触发校验（非提交时）
- 提交时全量校验，错误项滚动到视口并高亮
- 必填项标记红色星号 *
- 取消操作需确认（如有未保存修改）
- 提交成功后显示 Toast 提示并跳转
- 提交失败显示错误提示，保持表单数据

**必须实现的元素**：
- [ ] 表单分组（用卡片或分割线分隔不同分组）
- [ ] 必填标记（红色星号 + 底部说明"* 为必填项"）
- [ ] 输入校验（实时校验 + 提交校验）
- [ ] 错误提示（输入框下方红色文案）
- [ ] 提交 loading（按钮显示 loading 状态 + 禁用）
- [ ] 取消确认（未保存时弹出确认弹窗）
- [ ] 成功提示（Toast 通知）

### 2.2 分步表单

**适用场景**：步骤较多、需要分阶段填写的场景

**页面结构**：
```
[步骤指示器：Step 1 → Step 2 → Step 3]
[当前步骤表单内容]
[底部操作：上一步 + 下一步/提交]
```

**交互行为**：
- 步骤指示器显示当前/已完成/待完成状态
- 点击"下一步"时校验当前步骤表单
- "上一步"返回时保留已填数据
- 最后一步显示"提交"按钮
- 提交后显示成功页

---

## 3. 详情页模式 (Detail Page Pattern)

### 3.1 标准详情页

**页面结构**：
```
[面包屑导航]
[页面标题 + 操作按钮组（编辑/删除/返回）]
[信息卡片：基础信息网格展示]
[关联内容区域（如子列表、操作记录）]
```

**交互行为**：
- 点击"编辑"进入编辑模式（同表单页）
- 点击"删除"弹出确认弹窗
- 关联内容支持展开/收起
- 关键信息用标签/badge 展示状态

### 3.2 编辑态详情页

**交互行为**：
- 页面切换为表单编辑模式
- 字段变为可编辑输入框
- 底部出现"保存"和"取消"按钮
- 取消时恢复为只读态

---

## 4. 弹窗/模态框模式 (Modal Pattern)

### 4.1 确认弹窗

**适用场景**：删除确认、操作确认

**结构**：
```
[标题：确认删除？]
[内容：删除后不可恢复，是否继续？]
[操作：取消 + 确认删除（危险按钮）]
```

**交互**：
- 点击遮罩或按 ESC 关闭（等同于取消）
- 确认操作后显示 loading，完成后关闭弹窗 + Toast 提示

### 4.2 表单弹窗

**适用场景**：新建/编辑操作在弹窗中完成

**结构**：
```
[标题：新建XXX]
[表单内容区域]
[底部操作：取消 + 确定]
```

### 4.3 详情弹窗

**适用场景**：快速查看详情，不跳转页面

**交互**：
- 从列表行点击"查看"触发
- 弹窗内展示详情信息
- 支持弹窗内编辑

---

## 5. Tab 切换模式 (Tab Pattern)

### 5.1 页面级 Tab

**结构**：
```
[Tab 栏：Tab1 | Tab2 | Tab3（当前高亮）]
[Tab 内容区域]
```

**交互**：
- 点击 Tab 切换内容，当前 Tab 底部高亮线
- Tab 内容使用 `display:none/block` 切换
- 切换时保持页面位置

### 5.2 卡片内 Tab

**结构**：同页面级 Tab，但尺寸更小，适用于卡片内部

---

## 6. 导航模式 (Navigation Pattern)

### 6.1 顶部导航 + 侧边栏布局

**结构**：
```
[顶部导航栏：Logo + 主导航 + 用户菜单]
[侧边栏：菜单树（可收起）]
[内容区域：面包屑 + 页面内容]
```

**交互**：
- 侧边栏可收起/展开（点击汉堡菜单）
- 当前页面菜单项高亮
- 子菜单点击展开/收起
- 用户菜单下拉显示（个人设置/退出登录）

### 6.2 面包屑导航

**结构**：`首页 > 一级菜单 > 当前页面`

**交互**：
- 除当前页外均可点击跳转
- hover 时显示下划线

---

## 7. 搜索与筛选模式 (Search & Filter Pattern)

### 7.1 全局搜索

**交互**：
- 搜索框聚焦时展开（加宽或显示高级搜索选项）
- 输入时显示搜索建议下拉
- 支持关键词高亮

### 7.2 筛选栏

**结构**：
```
[搜索框] [筛选条件1 ▼] [筛选条件2 ▼] [日期范围] [重置] [查询]
```

**交互**：
- 筛选条件变更后自动触发（或点击查询按钮）
- 已选筛选项以标签形式显示，可单独清除
- 重置按钮清除所有条件

---

## 8. 分页模式 (Pagination Pattern)

### 8.1 标准分页

**结构**：
```
[共 X 条] [< 上一页] [1] [2] [3] ... [10] [下一页 >] [10条/页 ▼]
```

**交互**：
- 页码点击跳转
- 上一页/下一页按钮（边界禁用）
- 每页条数切换（10/20/50/100）

### 8.2 简化分页

**结构**：
```
[< 上一页] 第 X 页 [下一页 >]
```

---

## 9. 状态反馈模式 (Feedback Pattern)

### 9.1 Toast 提示

**类型与样式**：

| 类型 | 背景色 | 图标 | 自动消失 |
|------|--------|------|----------|
| Success | `#52C41A` | ✓ | 3秒后 |
| Error | `#FF4D4F` | ✗ | 不消失/5秒后 |
| Warning | `#FAAD14` | ! | 4秒后 |
| Info | `#1677FF` | i | 3秒后 |

**位置**：页面右上角，最多同时显示 3 个，新消息从上方推入

### 9.2 空状态

**结构**：
```
[空状态插画/图标]
[标题：暂无数据]
[描述：点击按钮添加第一条数据]
[操作按钮（可选）]
```

### 9.3 加载状态

| 场景 | 实现方式 |
|------|----------|
| 页面加载 | 全屏骨架屏或 loading 动画 |
| 表格加载 | 表格区域骨架行（3-5行灰色条纹）|
| 按钮提交 | 按钮内显示 spinner + loading 文案 |
| 异步操作 | 局部遮罩 + loading 图标 |

### 9.4 错误状态

| 场景 | 展示方式 |
|------|----------|
| 页面级错误 | 错误插画 + 错误码 + 重试按钮 |
| 表单错误 | 输入框标红 + 下方错误文案 |
| 操作失败 | Toast 错误提示 |
| 网络错误 | 提示"网络异常，请检查连接"+ 重试 |

---

## 10. 数据展示模式 (Data Display Pattern)

### 10.1 统计卡片

**结构**：
```
[卡片]
  [图标 + 标题]
  [大数字统计值]
  [环比变化（↑/↓ + 百分比）]
```

### 10.2 信息网格

**结构**：标签: 值的网格布局，2-4 列

**样式**：标签灰色 Caption，值黑色 Body

---

## 11. 树形结构模式 (Tree Pattern)

**适用场景**：组织架构、分类目录、权限菜单

**交互**：
- 点击展开/收起箭头展开子节点
- 点击节点选中（高亮）
- 支持多选（复选框）

---

## 12. 上传模式 (Upload Pattern)

### 12.1 文件上传

**交互**：
- 点击上传区域选择文件
- 拖拽文件到上传区域
- 显示上传进度条
- 上传完成后显示文件列表（支持删除）
- 支持图片预览

### 12.2 图片上传

**交互**：
- 上传后显示缩略图
- 支持点击预览大图
- 支持删除和重新上传

---

## 13. 原生 JS 实现模板

### Tab 切换

```javascript
function initTabs(tabContainerId) {
  const container = document.getElementById(tabContainerId);
  const tabs = container.querySelectorAll('.tab-item');
  const panels = container.querySelectorAll('.tab-panel');
  
  tabs.forEach((tab, index) => {
    tab.addEventListener('click', () => {
      tabs.forEach(t => t.classList.remove('active'));
      panels.forEach(p => p.style.display = 'none');
      tab.classList.add('active');
      panels[index].style.display = 'block';
    });
  });
}
```

### 弹窗控制

```javascript
function openModal(modalId) {
  document.getElementById(modalId).style.display = 'flex';
  document.body.style.overflow = 'hidden';
}

function closeModal(modalId) {
  document.getElementById(modalId).style.display = 'none';
  document.body.style.overflow = '';
}

// 点击遮罩关闭
document.querySelectorAll('.modal-overlay').forEach(overlay => {
  overlay.addEventListener('click', (e) => {
    if (e.target === overlay) closeModal(overlay.parentElement.id);
  });
});

// ESC 关闭
document.addEventListener('keydown', (e) => {
  if (e.key === 'Escape') {
    document.querySelectorAll('.modal').forEach(m => {
      if (m.style.display === 'flex') closeModal(m.id);
    });
  }
});
```

### 表单校验

```javascript
function validateForm(formId) {
  const form = document.getElementById(formId);
  const inputs = form.querySelectorAll('[required]');
  let isValid = true;
  
  inputs.forEach(input => {
    const errorEl = input.parentElement.querySelector('.error-msg');
    if (!input.value.trim()) {
      isValid = false;
      input.classList.add('error');
      if (errorEl) errorEl.textContent = '此项为必填项';
    } else {
      input.classList.remove('error');
      if (errorEl) errorEl.textContent = '';
    }
  });
  
  return isValid;
}
```

### Toast 提示

```javascript
function showToast(message, type = 'info', duration = 3000) {
  const toast = document.createElement('div');
  toast.className = `toast toast-${type}`;
  toast.textContent = message;
  document.body.appendChild(toast);
  
  setTimeout(() => {
    toast.style.opacity = '0';
    setTimeout(() => toast.remove(), 300);
  }, duration);
}
```
