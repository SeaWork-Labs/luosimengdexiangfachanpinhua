#!/usr/bin/env python3
"""原型自检：静态扫描生成的 HTML 原型，抓最容易静默失效的问题。

用法：
    python check_proto.py <原型目录>          # 检查目录下所有 .html
    python check_proto.py <原型目录>/index.html

检查项（按严重度排序）：
    ERROR   外链          零外链是硬约束，图标字体 / CDN 一律不允许
    ERROR   ID 重复       id 重复会让 getElementById 命中错的元素
    ERROR   悬挂引用      data-page / data-open / data-submit / data-state 指向不存在的 id
    ERROR   页面缺标题    <section class="page"> 缺 data-title，导航栏会变空白
    WARN    状态区重名    多页下 home-loading / board-loading 不能都叫 state-loading
    WARN    缺 tabbar     移动端原型没有底部 Tab（也可能是单页应用，自行判断）
    WARN    图标外链      检查 <img src="http..."> 形式的图标

退出码：有 ERROR 返回 1，否则 0。
"""

import re
import sys
from pathlib import Path

ID_RE = re.compile(r'\sid="([^"]+)"')
REF_ATTRS = ('data-page', 'data-open', 'data-submit', 'data-state', 'data-sheet')
EXT_LINK_RE = re.compile(r'(?:src|href)\s*=\s*"https?://[^"]+"')
IMG_EXT_RE = re.compile(r'<img[^>]+src\s*=\s*"https?://[^"]+"')
PAGE_RE = re.compile(r'<section[^>]*class="[^"]*\bpage\b[^"]*"([^>]*)>', re.S)
STATE_RE = re.compile(r'class="[^"]*\bstate\b[^"]*"\s+id="([^"]+)"')


def check_file(path: Path):
    html = path.read_text(encoding='utf-8')
    errors, warns, infos = [], [], []

    # 1. 外链（硬约束）
    for m in EXT_LINK_RE.finditer(html):
        errors.append(f'外链（零外链约束）：{m.group(0)}')
    for m in IMG_EXT_RE.finditer(html):
        warns.append(f'图标用外链图片，应改内联 SVG：{m.group(0)[:60]}')

    # 2. ID 重复
    ids = ID_RE.findall(html)
    dup = sorted({i for i in ids if ids.count(i) > 1})
    for d in dup:
        errors.append(f'id 重复：#{d}')

    id_set = set(ids)

    # 3. 悬挂引用
    for attr in REF_ATTRS:
        for m in re.finditer(attr + r'="([^"]+)"', html):
            v = m.group(1)
            if v in id_set:
                continue
            # data-state 允许简写：写 "loading" 会去找 #state-loading
            if attr == 'data-state' and f'state-{v}' in id_set:
                continue
            errors.append(f'{attr}="{v}" 指向不存在的 id')

    # 4. 页面结构
    pages = PAGE_RE.findall(html)
    if pages:
        for attrs in pages:
            if 'data-title' not in attrs:
                mid = re.search(r'id="([^"]+)"', attrs)
                errors.append(f'页面 {mid.group(1) if mid else attrs[:30]} 缺 data-title')
        infos.append(f'多页原型，{len(pages)} 个页面')
    else:
        infos.append('单页结构（未发现 section.page）')

    # 5. 状态区命名
    state_ids = STATE_RE.findall(html)
    if len(pages) > 1:
        generic = [s for s in state_ids if re.fullmatch(r'state-(loading|empty|error|list)', s)]
        if generic:
            warns.append(
                '多页下状态区用了通用 ID（' + '、'.join(generic) +
                '），容易跨页重名；建议改为「页面名-状态名」，如 home-loading'
            )
    if state_ids:
        infos.append(f'状态区 {len(state_ids)} 个')

    # 6. 缺 <title>：多文件子页最容易漏，浏览器标签会显示文件名
    if '<title>' not in html.lower():
        warns.append(f'缺 <title>，浏览器标签会显示文件名')

    # 7. 移动端 Tab 栏：Tab 由 .tabbar .tab 识别，写 data-page 才切页
    if 'class="tabbar"' in html and 'class="tab' not in html and 'data-tab' not in html:
        warns.append('有 tabbar 但没有 .tab 元素，Tab 点击不会有反应')
    elif 'class="tab' in html and 'data-page' not in html:
        warns.append('有 Tab 但没有任何 data-page，Tab 点击只高亮不切页')

    return errors, warns, infos


def main():
    if len(sys.argv) < 2:
        print(__doc__)
        return 2

    target = Path(sys.argv[1])
    files = [target] if target.is_file() else sorted(target.rglob('*.html'))
    if not files:
        print(f'没找到 HTML：{target}')
        return 2

    total_err = 0
    for f in files:
        errors, warns, infos = check_file(f)
        total_err += len(errors)
        print(f'\n── {f.name} ' + '─' * max(4, 46 - len(f.name)))
        for i in infos:
            print(f'  ·  {i}')
        for w in warns:
            print(f'  !  {w}')
        for e in errors:
            print(f'  ✗  {e}')
        if not errors and not warns:
            print('  ✓  无问题')

    print('\n' + ('✗ 有 %d 个错误，必须修' % total_err if total_err else '✓ 自检通过，可以交付'))
    return 1 if total_err else 0


if __name__ == '__main__':
    sys.exit(main())
