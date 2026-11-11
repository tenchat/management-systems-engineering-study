# -*- coding: utf-8 -*-
"""生成试卷单元页 unit/exam.html，作为主站 ?unit=exam 的 iframe 内容。

运行：python _build/build_exam_page.py
输出：../unit/exam.html（主站单元页）、../exam.html（旧地址跳转）
新增试卷只需把 PDF 放进 exam/ 后重跑本脚本，再重跑 build_site.py。
"""
import re
import sys
from pathlib import Path
from urllib.parse import unquote

BUILD = Path(__file__).resolve().parent
ROOT = BUILD.parent
UNIT_DIR = ROOT / 'unit'
EXAM_DIR = ROOT / 'exam'
OUT = UNIT_DIR / 'exam.html'
JUMP = ROOT / 'exam.html'

sys.path.insert(0, str(BUILD))
import build_site

EXAM_CSS = '''
  /* 试卷单元 */
  .exam-list { display:grid; grid-template-columns:repeat(auto-fit,minmax(215px,1fr)); gap:12px; margin:16px 0 24px; }
  .exam-card { display:block; background:var(--paper); border:1px solid var(--border); border-radius:8px;
    padding:15px 17px; cursor:pointer; transition:.2s; text-decoration:none; }
  .exam-card:hover { border-color:var(--blue); background:var(--blue-light); transform:translateY(-2px); }
  .exam-title { font-size:14px; font-weight:600; color:var(--blue); margin-bottom:6px; }
  .exam-meta { display:flex; gap:10px; font-size:12.5px; color:#777; flex-wrap:wrap; }
  .paper-block { margin-bottom:28px; }
  .paper-head { display:flex; align-items:center; justify-content:space-between; gap:12px; flex-wrap:wrap;
    background:var(--paper); border:1px solid var(--border); border-radius:8px 8px 0 0; padding:11px 16px; }
  .paper-name { font-weight:600; font-size:14.5px; color:var(--blue); }
  .paper-actions { display:flex; gap:8px; flex-wrap:wrap; }
  .paper-btn { display:inline-flex; align-items:center; padding:6px 13px; border:1px solid var(--border);
    border-radius:5px; color:var(--blue); text-decoration:none; font-size:12.5px;
    background:var(--bg); white-space:nowrap; }
  .paper-btn:hover { background:var(--blue-light); }
  .paper-btn.primary { background:var(--red); border-color:var(--red); color:#fff; }
  .paper-btn.primary:hover { background:#a83224; }
  @media (max-width:640px) {
    .paper-head { flex-direction:column; align-items:flex-start; }
    .exam-list { grid-template-columns:1fr; }
  }
'''


def scan():
    groups = {}
    for p in sorted(EXAM_DIR.glob('*.pdf')):
        m = re.search(r'模拟(?:试卷|试题)\s*(\d+)', p.name)
        if not m or '无答案' in p.name:
            continue
        groups[int(m.group(1))] = p
    return groups, sorted(groups)


def paper_block(num, filename):
    rel = '../exam/' + filename
    u = build_site.pdf_url(rel)
    return '''<div class="paper-block">
  <div class="paper-head">
    <div class="paper-name">试卷 %d</div>
    <div class="paper-actions">
      <a class="paper-btn" href="%s" target="_blank" rel="noopener">↗ 新窗口打开</a>
      <a class="paper-btn primary" href="%s" download="%s">↓ 下载 PDF</a>
    </div>
  </div>
  <div class="pdf-slot" data-pdf="%s"></div>
</div>''' % (num, u, u, build_site.html_lib.escape(filename), u)


def main():
    groups, nums = scan()
    if not nums:
        print('exam/ 下没有可识别的试卷 PDF')
        return

    tabs = []
    cards = []
    for n in nums:
        cards.append('''<a class="exam-card" onclick="switchTab('p%d')">
  <div class="exam-title">📘 试卷 %d</div>
</a>''' % (n, n))
    tabs.append(('overview', '📋 全部试卷',
                 '<div class="sec-title">全部试卷</div>\n<div class="exam-list">\n' + '\n'.join(cards) + '\n</div>'))

    n_slots = 0
    for n in nums:
        blocks = [paper_block(n, groups[n].name)]
        n_slots += 1
        tabs.append(('p%d' % n, '试卷 %d' % n,
                     '\n'.join(blocks)))

    unit = {
        'id': 'exam',
        'file': 'unit/exam.html',
        'icon': '📝',
        'group': '模拟试题',
        'title': '模拟试题',
        'tag': 'Exam',
        'subtitle': '%d 套试卷' % len(nums),
        'source': 'exam',
        'desc': '%d 套试卷' % len(nums),
        'tabs': tabs,
    }

    # 追加试卷专用样式后再套用主站单元页模板，保证视觉与交互一致
    build_site.UNIT_CSS = build_site.UNIT_CSS + EXAM_CSS
    page = build_site.build_unit_page(unit)
    UNIT_DIR.mkdir(parents=True, exist_ok=True)
    OUT.write_text(page, encoding='utf-8')

    # 旧地址保留为跳转，避免直接访问 exam.html 时看到旧版独立页
    JUMP.write_text('''<!DOCTYPE html>
<html lang="zh-CN">
<head>
<meta charset="UTF-8">
<meta http-equiv="refresh" content="0;url=index.html?unit=exam">
<title>模拟试题 · 管理系统工程</title>
</head>
<body></body>
</html>
''', encoding='utf-8')

    print('生成 %s' % OUT)
    print('生成 %s（跳转）' % JUMP)
    print('试卷套数=%d | 标签=%d | PDF 槽=%d | 页面 %.1f KB' % (
        len(nums), len(tabs), n_slots, len(page.encode('utf-8')) / 1024))
    miss = [u for u in re.findall(r'data-pdf="([^"]+)"', page)
            if not (UNIT_DIR / unquote(u)).resolve().exists()]
    print('失效引用:', miss or '无')


if __name__ == '__main__':
    main()
