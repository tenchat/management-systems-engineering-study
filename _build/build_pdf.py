# -*- coding: utf-8 -*-
"""把全站复习内容合并导出为一份可打印的 PDF。
运行：python _build/build_pdf.py
输出：../管理系统工程复习资料.pdf
"""
import re
import shutil
import subprocess
import tempfile
from pathlib import Path
import build_site
from content_a import UNITS as A
from content_b import UNITS as B
from content_c import UNITS as C
from content_d import UNITS as D
BUILD = Path(__file__).resolve().parent
ROOT = BUILD.parent
UNITS = A + B + C + D
PRINT_CSS = r'''
@page { size: A4; margin: 15mm 14mm 16mm 14mm; }
* { -webkit-print-color-adjust: exact !important; print-color-adjust: exact !important; }
body { font-family:'Microsoft YaHei','PingFang SC',sans-serif; font-size:10.5pt; line-height:1.65; background:#fff; }
.main { max-width:none !important; margin:0 !important; padding:0 !important; }
.cover { page-break-after:always; height:235mm; display:flex; flex-direction:column; align-items:center; justify-content:center; text-align:center; }
.cover h1 { font-family:'Microsoft YaHei',sans-serif; font-size:30pt; color:#1a4a7a; letter-spacing:4px; margin-bottom:14px; }
.cover .line { width:70px; height:3px; background:#c0392b; margin:20px auto; }
.cover .sub { font-size:14pt; color:#555; line-height:2.1; }
.toc { page-break-after:always; }
.toc h2 { font-size:18pt; color:#1a4a7a; border-left:5px solid #c0392b; padding-left:12px; margin-bottom:18px; }
.toc ol { padding-left:24px; font-size:12pt; line-height:2.3; }
.chapter { page-break-before:always; }
.chapter-h1 { font-family:'Microsoft YaHei',sans-serif; font-size:21pt; color:#1a4a7a; border-bottom:3px solid #c0392b; padding-bottom:9px; margin:0 0 5px; }
.chapter-sub { font-size:10pt; color:#777; margin-bottom:20px; }
.tab-head { font-size:14pt; color:#fff; background:#1a4a7a; padding:7px 13px; border-radius:4px; margin:26px 0 14px; break-after:avoid; }
.section { display:block !important; }
.sec-title { margin:20px 0 10px; font-size:13pt; break-after:avoid; }
.sub-title { break-after:avoid; }
.qa-a, .pq-a { display:block !important; }
.pq-q, .qa-q { cursor:default; }
.pq-q::after { display:none !important; }
.nav, .nav-tab, .header, .pdf-block, .dl-only, .pdf-slot, .pdf-viewer, .toolbar { display:none !important; }
.card, .qa-item, .pq-item, .concept-item, .formula-box, .alert, .keypoint, .step,
.layer, .branch, .compare-card, .pq-q, .qa-q, .mnemonic, tr { break-inside:avoid; }
.mnemonic { margin:8px 0; padding:7px 12px; }
.mn-head { font-size:11pt; }
.mn-map { font-size:9.5pt; line-height:1.55; }
.mn-link { font-size:9pt; line-height:1.5; }
table { font-size:9.5pt; }
pre.eq { font-size:8.5pt; }
.concept-grid { gap:8px; }
.card { padding:12px 15px; margin-bottom:10px; }
.timeline, .flow { break-inside:auto; }
.steps, .mindmap-branches, .concept-grid { break-inside:avoid; }
'''
HTML = '''<!DOCTYPE html>
<html lang="zh-CN">
<head>
<meta charset="UTF-8">
<title>管理系统工程 · 复习资料</title>
<style>
__CSS__
</style>
</head>
<body>
<div class="main">
<div class="cover">
  <h1>管理系统工程</h1>
  <div class="line"></div>
  <div class="sub">复习资料<br>第一讲 — 第六讲 · 案例研讨 · 课堂讨论 · ISM 应用 · 速查</div>
</div>
<div class="toc">
  <h2>目录</h2>
  <ol>__TOC__</ol>
</div>
__BODY__
</div>
</body>
</html>
'''

def main():
    toc, body = [], []
    for u in UNITS:
        toc.append('<li>%s</li>' % u['title'])
        parts = ['<div class="chapter">',
                 '<h1 class="chapter-h1">%s</h1>' % u['title'],
                 '<div class="chapter-sub">%s</div>' % u['subtitle']]
        for tid, label, content in u['tabs']:
            parts.append('<h2 class="tab-head">%s</h2>' % label)
            parts.append('<div class="section">%s</div>' % build_site.render_topic_stars(u['id'], content.strip()))
        mn = build_site.render_mnemonics(u['id'])
        if mn:
            parts.append('<h2 class="tab-head">速记口诀</h2>')
            parts.append('<div class="section">%s</div>' % mn)
        parts.append('</div>')
        body.append('\n'.join(parts))
    out = (HTML.replace('__CSS__', build_site.UNIT_CSS + '\n' + PRINT_CSS)
               .replace('__TOC__', '\n'.join(toc))
               .replace('__BODY__', '\n'.join(body)))
    print_html = BUILD / '_print.html'
    print_html.write_text(out, encoding='utf-8')
    print('合并页面: %s (%.1f KB, %d 个单元)' % (print_html.name, len(out.encode('utf-8')) / 1024, len(UNITS)))
    edge = Path(r'C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe')
    if not edge.exists():
        raise SystemExit('未找到 Edge，无法导出 PDF')
    tmp_pdf = BUILD / '_out.pdf'
    with tempfile.TemporaryDirectory() as td:
        cmd = [str(edge), '--headless', '--disable-gpu', '--no-pdf-header-footer',
               '--user-data-dir=' + td,
               '--print-to-pdf=' + str(tmp_pdf),
               print_html.resolve().as_uri()]
        r = subprocess.run(cmd, capture_output=True, timeout=300)
        if not tmp_pdf.exists():
            raise SystemExit('PDF 导出失败：' + r.stderr.decode('utf-8', 'ignore')[-600:])
    target = ROOT / '管理系统工程复习资料.pdf'
    shutil.move(str(tmp_pdf), str(target))
    print('导出完成: %s (%.1f MB)' % (target.name, target.stat().st_size / 1024 / 1024))

if __name__ == '__main__':
    main()
