#!/usr/bin/env python3
"""为「想法 → PRD → 原型」项目创建输出目录并生成骨架。

用法：
    python scripts/scaffold.py <项目名> [--mode single|multi|mobile] [--out <输出目录>]
                               [--with-prd] [--force]

示例：
    python scripts/scaffold.py seal-point --mode multi --with-prd --out ./outputs
    python scripts/scaffold.py login-flow --mode single
    python scripts/scaffold.py patrol-app --mode mobile --with-prd --out ./outputs

模式选择：
    single  页面数 <= 2，单文件 index.html
    multi   页面数 >= 3 或交互复杂，index.html + style.css + script.js + pages/
    mobile  移动端 / H5，430px 手机外壳，含底部 Tab 与卡片式列表
"""

import argparse
import shutil
import sys
from pathlib import Path

TEMPLATES = Path(__file__).resolve().parent.parent / "templates"

PRD_TEMPLATE = """# {name} · 产品需求文档

> 骨架按 `references/prd-template.md` 的 12 章结构生成，逐章填写，不跳章。
> **第 4 / 5 / 6 章的表格列头不得删减**——少一列，`check_prd.py` 就会报 ERROR。
> 其余章节的填写要求见 `references/prd-template.md`。
> 第 12 章仅在触发过卡壳检索兜底时填写；未检索则写明「本期未做外部检索，所有内容来自用户输入与推导」，不编造引用。

---

## 1. 问题定义

### 用户与场景
【角色】在【场景】下需要【做的事】

### 当前问题
- 现状：
- 痛点：（用行为描述，不用感受描述）
- 影响范围：

### 为什么现在做

---

## 2. 目标与非目标

### 目标（Goals）
| # | 目标 | 衡量方式 |
|---|------|----------|
| G1 | | |

### 非目标（Non-goals）
本期**明确不做**（至少 3 条，具体到「不做 X」）：
-

---

## 3. 用户与角色

| 角色 | 目标 | 可做 | 不可做 | 数据范围 | 量级 |
|------|------|------|--------|----------|------|
| | | | | | |

---

## 4. 用户故事与验收标准

### US-1 ·【故事名】（覆盖需求：R1）

作为【角色】，我希望【行为】，以便【价值】

#### 验收标准
- [ ] **AC-01**（正常）Given【前置条件】When【操作】Then【可测量的结果】
- [ ] **AC-02**（边界）Given【边界输入】When【操作】Then【可测量的结果】
- [ ] **AC-03**（异常）Given【故障/越权条件】When【操作】Then【可测量的结果】

> 故事格式、AC 编号规则与可测量判据见 `references/prd-template.md` 第 4 章。
> 每条 AC 期望结果必须可测量——禁止「响应迅速」「提示合理」，必须给出数值、状态或具体文案。

#### 验收标准索引表（必写，是「每条需求都有验收标准」的唯一凭证）

| AC 编号 | 关联需求 | 场景类型 | 前置条件 | 操作 | 期望结果（可测量） |
|---------|----------|----------|----------|------|--------------------|
| AC-01 | R1 | 正常 | | | |

---

## 5. 功能范围

| 编号 | 需求 | 优先级 | 前置依赖 | 验收标准 | 来源 | 说明 |
|------|------|--------|----------|----------|------|------|
| R1 | | P0 | — | AC-01 | 原文 / 推导 / 推测 / 外部参考 | |

> 「前置依赖」填需求编号（如 R2）或外部依赖编号（第 10 章 D-x）；无依赖填 —；依赖必须无环。
> 「验收标准」填第 4 章 AC 编号，多个用顿号分隔。**每条 R-x 都必须有 AC**。
> 优先级为模型建议，需你确认。

---

## 6. 关键流程与状态机

### 主流程
（步骤序列）

### 状态机
| 状态 | 说明 | 可流转到 | 触发条件 | 可执行角色 |
|------|------|----------|----------|------------|
| | | | | |

### 异常分支
| 异常 | 系统行为 | 用户可见 |
|------|----------|----------|
| | | |

### 边界场景清单（B-x，测试可直接转用例）

| 编号 | 场景 | 触发条件 | 期望系统行为（可测量） | 关联需求 | 关联 AC |
|------|------|----------|------------------------|----------|---------|
| B-01 | 必填项为空 | | | R1 | AC-02 |

> 覆盖：空值 / 越界 / 超长 / 重复提交 / 空数据 / 大数据量 / 网络异常 / 并发冲突。不适用的写明「本页无此场景」。

### 权限场景清单（P-x，角色 × 功能矩阵）

| 编号 | 场景 | 触发条件 | 期望系统行为 | 关联需求 |
|------|------|----------|--------------|----------|
| P-01 | 水平越权 | | | R1 |

> 覆盖：水平越权 / 垂直越权 / 会话过期 / 数据范围。

---

## 7. 成功指标

### 北极星指标
（指标名 —— 基线 X → 目标 Y，时间窗）

### 驱动指标
| 指标 | 定义 | 基线 | 目标 | 观测方式 |
|------|------|------|------|----------|
| | | | | |

### 健康指标
| 指标 | 警戒线 | 说明 |
|------|------|------|
| | | |

---

## 8. 竞品对标

| 维度 | 我们 | 竞品 A | 竞品 B | 差距判断 |
|------|------|--------|--------|----------|
| | | | | |

### 结论
- 必须对齐：
- 可差异化：
- 不跟进：

---

## 9. 数据埋点方案

| 事件名 | 触发时机 | 关键参数 | 对应指标 |
|--------|----------|----------|----------|
| | | | |

> 涉及个人信息的功能需标注合规风险（个人信息保护法）。

---

## 10. 发布计划与依赖里程碑

### 灰度计划
| 阶段 | 范围 | 观察指标 | 回滚条件 |
|------|------|----------|----------|
| | | | |

### 依赖
| 依赖项 | 责任方 | 需要时间 | 风险 |
|--------|--------|----------|------|
| | | | |

### 里程碑
| 节点 | 时间（D+N） | 交付物 |
|------|-------------|--------|
| PRD 评审通过 | D+3 | 本文档 |
| | | |

---

## 11. 风险与 Open Questions

### 风险
| # | 风险 | 概率 | 影响 | 应对 |
|---|------|------|------|------|
| | | | | |

### Open Questions
| # | 问题 | 影响 | 责任人 | 需何时澄清 |
|---|------|------|--------|------------|
| Q1 | | | | |

### 待验证假设
| # | 假设 | 验证方式 |
|---|------|----------|
| A1 | | |

---

## 12. 外部参考与依据

> 卡壳检索兜底的留痕区。未做外部检索时填：「本期未做外部检索，所有内容来自用户输入与推导」，不要编造引用。

### 检索记录
| # | 卡点 | 查询词 | 检索层 | 轮次 | 结果 |
|---|------|--------|--------|------|------|
| 1 | | | L3规范 / L1产品 / L2方案 / L4实现 | 第 1 轮 | |

### 引用清单
| # | 来源（标题 + URL） | 类型 | 时间 | 可信度 | 采纳结论 | 采纳内容 |
|---|-------------------|------|------|--------|----------|----------|
| E1 | | 官方 / 行业 / 社区 / 营销 | | 高 / 中 / 低 | 已采纳 → R-x / 仅参考 / 不采纳 | |

### 未被采纳的记录
-
"""

DOC_TEMPLATE = """# {name} · 原型说明

## 一、功能解释

### 页面清单

| # | 页面 | 类型 | 核心功能 | 来源规则 | 优先级 |
|---|------|------|----------|----------|--------|
| 1 | | 列表页 / 详情页 / 表单页 / 概览页 | | R-x / V-x | P0 |

### 跳转关系

| 起点 | 触发动作 | 终点 | 备注 |
|------|----------|------|------|
| 列表页 | 点击「新建」 | 新建弹窗 | 提交成功后回列表并 Toast |
| 列表页 | 点击行内「详情」 | 详情页 | |

### 共用组件

跨页复用的部件，写在这里避免各页不一致：

- 顶部导航（Logo + 主导航 + 用户区）：
- 侧边栏（如有）：
- 面包屑：
- 角色切换器（角色 ≥2 时必配）：
- 底部 Tab（移动端）：

### 交互路径

```
列表页 --点击"新建"--> 表单弹窗 --提交成功--> 列表页（Toast + 新行置顶）
```

---

## 二、设计思路

### 形态与设计令牌

| 项 | 取值 |
|----|------|
| 形态 | PC（内容区 ≤960px 居中）/ 移动端（430px 居中）/ 两者兼顾 |
| 主色 | #1677FF（默认）／ 用户指定： |
| 辅助色 / 语义色 | |
| 字体栈 | 系统字体栈，无外链字体 |
| 信息密度 | B 端密（表格/表单为主）/ C 端疏 |
| 圆角 / 阴影 | 仅为层级服务，克制使用 |

### 布局与取舍

（信息层级如何对齐业务场景；为什么这样分组；密度与留白的取舍；与「无 AI 味道」基线的对应关系——未出现渐变 hero、玻璃拟态、emoji 当图标、假插画等套路）

---

## 三、需求覆盖矩阵

| 需求 | 页面 | 组件 / 交互 | 状态 |
|------|------|-------------|------|
| R1 | | | 已覆盖 |

覆盖率：已覆盖 X / 部分 Y / 未覆盖 Z（共 N 条）

> 未覆盖项必须写明原因（PRD 未定义 / 信息不足 / 超出范围），禁止静默跳过或硬凑成「已覆盖」。

---

## 四、假设清单与走查结论

### 假设清单（可默认项与推测项）

- 列表默认按创建时间倒序
- 分页每页 20 条
- 【图像输入时补】加载/错误/无权限态为设计稿未提供，按设计系统补齐

### 未定项（来自草图/截图的问号、涂改、空白区）

| # | 位置 | 标记 | Open Question |
|---|------|------|---------------|
| | | | |

### 走查结论

| 级别 | 维度 | 位置 | 问题描述 | 改进建议 |
|------|------|------|----------|----------|
| P0 | | | | |
| P1 | | | | |

### 走查总结

- 问题总数：X ｜ P0:X P1:X P2:X P3:X
- 最需优先 3 项：
- 整体评价：（一句话）
- 已自修复项：
- 残留 P2/P3 优化项：

### 待优化（P2/P3）

-
"""


def parse_args():
    p = argparse.ArgumentParser(description="初始化「想法 → PRD → 原型」项目目录与骨架")
    p.add_argument("name", help="项目名，用作输出目录名")
    p.add_argument("--mode", choices=["single", "multi", "mobile"], default="single",
                   help="single: 页面数 <=2；multi: 页面数 >=3 或交互复杂；mobile: 移动端/H5")
    p.add_argument("--out", default=".", help="输出父目录，默认当前目录")
    p.add_argument("--with-prd", action="store_true", help="同时生成 PRD.md 骨架（12 章）")
    p.add_argument("--force", action="store_true", help="目标目录非空时覆盖")
    return p.parse_args()


def main():
    args = parse_args()
    if not TEMPLATES.is_dir():
        print(f"[x] 找不到模板目录：{TEMPLATES}", file=sys.stderr)
        return 1

    target = Path(args.out).resolve() / args.name
    if target.exists() and any(target.iterdir()) and not args.force:
        print(f"[x] 目录已存在且非空：{target}", file=sys.stderr)
        print("    加 --force 覆盖，或换一个项目名。", file=sys.stderr)
        return 1

    target.mkdir(parents=True, exist_ok=True)
    src = TEMPLATES / ("single.html" if args.mode == "single" else args.mode)

    if args.mode == "single":
        shutil.copy2(TEMPLATES / "single.html", target / "index.html")
    else:
        # 模板已拍平为 <mode>__<子目录>__<文件名> 的扁平命名，此处还原为目录结构
        prefix = args.mode + "__"
        for item in sorted(TEMPLATES.glob(prefix + "*")):
            parts = item.name[len(prefix):].split("__")
            filename = parts.pop()
            subdir = "/".join(parts)
            dest_dir = target / subdir if subdir else target
            dest_dir.mkdir(parents=True, exist_ok=True)
            shutil.copy2(item, dest_dir / filename)

    (target / "说明.md").write_text(DOC_TEMPLATE.format(name=args.name), encoding="utf-8")

    if args.with_prd:
        (target / "PRD.md").write_text(PRD_TEMPLATE.format(name=args.name), encoding="utf-8")

    files = sorted(p.relative_to(target).as_posix() for p in target.rglob("*") if p.is_file())
    print(f"[ok] 已在 {target} 生成 {args.mode} 模式骨架"
          f"{'（含 PRD）' if args.with_prd else ''}：")
    for f in files:
        print(f"     - {f}")
    print("\n下一步：先填 PRD.md 并让用户确认，再按 references/design-system.md 改写原型骨架，"
          "最后用 references/walkthrough-checklist.md 走查。")
    return 0


if __name__ == "__main__":
    sys.exit(main())
