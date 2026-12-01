#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""check_prd.py —— PRD 可验收性静态自检

对应 walkthrough-checklist.md「第零层 · PRD 需求质量」，把规范变成可执行检查。

检查项：
  1. 第 5 章需求表是否有「验收标准」「前置依赖」列
  2. 每条 R-x 是否有 AC 覆盖（验收标准列，或第 4 章索引表关联需求列）
  3. 前置依赖是否成环；是否有依赖的需求被排入同一优先级批次
  4. 第 4 章 AC 期望结果是否含不可测量的模糊词
  5. 第 6 章是否输出边界场景清单（B-x）与权限场景清单（P-x）

用法：
    python check_prd.py <PRD.md>

退出码：0=通过（可能有 WARN）；1=有 ERROR（须修复后再进原型阶段）；2=用法/文件错误
"""
import re
import sys

# 不可测量的模糊词（出现在 AC 期望结果里即为不合格）
VAGUE_WORDS = ["迅速", "快速响应", "友好", "合理", "完善", "流畅", "较好地",
               "尽可能", "适当", "及时", "高效", "优化体验", "用户体验好",
               "稳定", "优雅", "简洁", "美观"]

AC_RE = re.compile(r"\bAC-\d{2,}")
R_RE = re.compile(r"\bR(\d+)\b")
B_RE = re.compile(r"\bB-\d{2,}")
P_RE = re.compile(r"\bP-\d{2,}")

CHAPTER_SPLIT = re.compile(r"^##\s*(\d+)[.、]\s*(.*)$", re.M)


def split_chapters(text):
    """按 '## N. 标题' 切分章节，返回 {序号: (标题, 正文)}"""
    marks = [(m.start(), int(m.group(1)), m.group(2).strip())
             for m in CHAPTER_SPLIT.finditer(text)]
    if not marks:
        return {}
    chapters = {}
    for i, (pos, num, title) in enumerate(marks):
        end = marks[i + 1][0] if i + 1 < len(marks) else len(text)
        chapters[num] = (title, text[pos:end])
    return chapters


def parse_table_rows(block):
    """提取 markdown 表格数据行（跳过表头与分隔行），返回 cell 列表的列表。"""
    rows = []
    for line in block.splitlines():
        s = line.strip()
        if not s.startswith("|"):
            continue
        cells = [c.strip() for c in s.strip("|").split("|")]
        if not cells:
            continue
        if re.fullmatch(r"[-:\s|]+", s.replace("|", "")):
            continue
        rows.append(cells)
    return rows


def find_header(rows):
    """在表格前几行里找表头（含'编号'或'需求'的行），返回 (列索引字典, 表头行下标)。"""
    for idx, cells in enumerate(rows[:3]):
        low = [c.lower() for c in cells]
        if any("编号" in c for c in low) and any("需求" in c for c in low):
            cols = {}
            for i, c in enumerate(cells):
                if "编号" in c:
                    cols["编号"] = i
                elif "需求" in c:
                    cols["需求"] = i
                elif "优先级" in c:
                    cols["优先级"] = i
                elif "前置依赖" in c or "依赖" in c:
                    cols["前置依赖"] = i
                elif "验收标准" in c or "验收" in c:
                    cols["验收标准"] = i
            return cols, idx
    return {}, -1


def cell(row, cols, key):
    i = cols.get(key)
    if i is None or i >= len(row):
        return ""
    return row[i]


def has_cycle(deps):
    """返回构成环的节点集合（简单 DFS），无环返回空列表。"""
    color = {}
    cycles = []

    def visit(node, stack):
        color[node] = 1
        stack.append(node)
        for nxt in deps.get(node, []):
            if color.get(nxt) == 1:
                cycles.append(" → ".join(stack[stack.index(nxt):] + [nxt]))
            elif color.get(nxt, 0) == 0:
                visit(nxt, stack)
        stack.pop()
        color[node] = 2

    for node in list(deps):
        if color.get(node, 0) == 0:
            visit(node, [])
    return cycles


def main():
    if len(sys.argv) < 2:
        sys.stderr.write(__doc__ + "\n")
        return 2
    path = sys.argv[1]
    try:
        with open(path, encoding="utf-8") as fh:
            text = fh.read()
    except OSError as exc:
        sys.stderr.write("无法读取文件：%s\n" % exc)
        return 2

    chapters = split_chapters(text)
    if not chapters:
        print("WARN  未识别到标准章节标题（## N. 标题），部分检查跳过")

    errors, warns, infos = [], [], []

    # ---- 第 4 章：AC 编号、索引表关联需求、模糊词 ----
    ch4 = chapters.get(4, ("", ""))[1]
    ac_ids = set(AC_RE.findall(ch4))
    ac_in_index = set()
    if ch4:
        rows = parse_table_rows(ch4)
        for r in rows:
            joined = " | ".join(r)
            found = AC_RE.findall(joined)
            if found:
                for token in R_RE.findall(joined):
                    if found:
                        ac_in_index.add("R" + token)
    else:
        warns.append("未识别到第 4 章，跳过 AC 检查")

    # 模糊词：只在含 AC 编号的行里查
    vague_hits = []
    for line in ch4.splitlines():
        if AC_RE.search(line) or re.search(r"^\s*-\s*\[[ x]\]", line):
            for w in VAGUE_WORDS:
                if w in line:
                    vague_hits.append((w, line.strip()[:90]))
                    break

    # ---- 第 5 章：需求表 ----
    ch5 = chapters.get(5, ("", ""))[1]
    req_rows, cols = [], {}
    if ch5:
        rows = parse_table_rows(ch5)
        cols, hidx = find_header(rows)
        if hidx >= 0:
            req_rows = [r for r in rows[hidx + 1:] if cell(r, cols, "编号").upper().startswith("R")]
        else:
            warns.append("第 5 章未识别到需求表头（需含「编号」「需求」列）")
    else:
        warns.append("未识别到第 5 章，跳过需求表检查")

    if "验收标准" not in cols:
        errors.append("第 5 章需求表缺少「验收标准」列 —— 每条 R-x 必须能追溯到 AC")
    if "前置依赖" not in cols:
        errors.append("第 5 章需求表缺少「前置依赖」列 —— 无法做依赖拓扑与排期")

    # 逐条需求检查
    missing_ac, deps, prio = [], {}, {}
    for r in req_rows:
        rid = cell(r, cols, "编号").strip()
        ac_cell = cell(r, cols, "验收标准")
        has_ac = bool(AC_RE.search(ac_cell)) or rid in ac_in_index
        if not has_ac:
            missing_ac.append(rid)
        dep_cell = cell(r, cols, "前置依赖")
        dep_list = ["R" + n for n in R_RE.findall(dep_cell)] if dep_cell else []
        deps[rid] = [d for d in dep_list if d != rid]
        prio[rid] = cell(r, cols, "优先级").strip().upper()

    if missing_ac:
        errors.append("以下需求没有任何验收标准（AC）：%s —— 未定义完的需求不得进入开发排期"
                      % "、".join(missing_ac))
    if req_rows:
        infos.append("需求数 %d，有 AC 覆盖 %d" % (len(req_rows), len(req_rows) - len(missing_ac)))

    cyc = has_cycle(deps)
    if cyc:
        errors.append("前置依赖存在环：%s —— 需求拆分有问题，回去重拆" % "；".join(cyc[:3]))

    # 优先级倒挂：被依赖的需求优先级更低 → 排期矛盾（低优先级必须先做）
    order = {"P0": 0, "P1": 1, "P2": 2, "P3": 3}
    inverted = []
    for rid, dl in deps.items():
        for d in dl:
            if d in prio and rid in prio and prio[d] in order and prio[rid] in order:
                if order[prio[d]] > order[prio[rid]]:
                    inverted.append("%s(%s) 依赖 %s(%s)" % (rid, prio[rid], d, prio[d]))
    if inverted:
        warns.append("优先级倒挂，被依赖的需求优先级更低，需先做：%s"
                     % "、".join(inverted[:5]))

    # ---- 第 6 章：场景清单 ----
    ch6 = chapters.get(6, ("", ""))[1]
    if ch6:
        if not B_RE.search(ch6):
            errors.append("第 6 章缺少边界场景清单（B-x）—— 测试无法直接转用例")
        else:
            infos.append("边界场景 %d 条" % len(set(B_RE.findall(ch6))))
        if not P_RE.search(ch6):
            errors.append("第 6 章缺少权限场景清单（P-x）—— 越权类用例无依据")
        else:
            infos.append("权限场景 %d 条" % len(set(P_RE.findall(ch6))))
    else:
        warns.append("未识别到第 6 章，跳过场景清单检查")

    if vague_hits:
        warns.append("AC 期望结果含不可测量表述 %d 处，例如：%s"
                     % (len(vague_hits), "；".join("%s → %s" % h for h in vague_hits[:3])))

    # ---- 输出 ----
    print("PRD 可验收性自检：%s" % path)
    print("-" * 60)
    for i in infos:
        print("INFO  %s" % i)
    for w in warns:
        print("WARN  %s" % w)
    for e in errors:
        print("ERROR %s" % e)
    print("-" * 60)
    if errors:
        print("结论：%d 个 ERROR，修复后再进入原型阶段。" % len(errors))
        return 1
    print("结论：无 ERROR%s。" % ("，%d 个 WARN 建议处理" % len(warns) if warns else "，通过"))
    return 0


if __name__ == "__main__":
    sys.exit(main())
