# -*- coding: utf-8 -*-
"""管理系统工程 · 静态复习资料站生成脚本
运行：python _build/build_site.py
输出：../index.html, ../unit/*.html, ../md/*.md
内容源：content_a.py ~ content_d.py
"""
import re
import html as html_lib
from pathlib import Path
from urllib.parse import quote
from content_exam import EXAM_MAP, EXAM_LEGEND, EXAM_DISTRIBUTION
from content_mnemonics import MNEMONICS
BUILD = Path(__file__).resolve().parent
ROOT = BUILD.parent
UNIT_DIR = ROOT / 'unit'
MD_DIR = ROOT / 'md'
# ─────────────────────────────────────────────────────────────
# 原始 PDF 归属表：每个单元对应哪些原始资料
# 路径以 unit/*.html 为基准（原件统一存放于站点 pdf/ 目录）
# 元组：(显示名, 相对路径, 说明)
# ─────────────────────────────────────────────────────────────
UNIT_PDFS = {
    1: [('第一讲 · 绪论', '../pdf/第一讲-绪论.pdf', '26 页 · 课程讲义')],
    2: [('第二讲 · 系统与系统思想', '../pdf/第二讲-系统与系统思想.pdf', '27 页 · 课程讲义')],
    3: [('第三讲 · 系统工程概述', '../pdf/第三讲-系统工程概述.pdf', '19 页 · 课程讲义')],
    4: [('第四讲 · 系统工程方法论', '../pdf/第四讲-系统工程方法论.pdf', '70 页 · 课程讲义')],
    5: [('第五讲 · 系统结构化模型', '../pdf/第五讲-系统结构化模型.pdf', '76 页 · 课程讲义')],
    6: [('第六讲 · 系统动力学模型', '../pdf/第六讲-系统动力学模型.pdf', '26 页 · 课程讲义')],
    7: [('曼哈顿计划', '../pdf/曼哈顿计划-S.pdf', '15 页 · 案例材料')],
    8: [('贝尔电话实验室', '../pdf/贝尔电话实验室-S.pdf', '17 页 · 案例材料')],
    9: [
        ('青城山与都江堰 · 课堂讨论课 1', '../pdf/课堂讨论课1《青城山与都江堰》.pdf', '4 页 · 讨论课材料 · 19 道分组题'),
        ('ISM 课堂讨论', '../pdf/ISM课堂讨论.pdf', '1 页 · 6 道分组建模题与建模约定'),
    ],
    10: [
        ('翻转课堂教学效果影响因素分析（课程论文）', '../pdf/基于ISM模型的翻转课堂教学效果影响因素分析.pdf', '10 页 · 汇报范例正文'),
        ('翻转课堂教学效果影响因素分析（PPT 汇报）', '../pdf/基于ISM模型的翻转课堂教学效果影响因素分析-PPT.pdf', '13 页 · 幻灯片'),
        ('医院经营效益的解释结构模型', '../pdf/医院经营效益的解释结构模型.pdf', '2 页 · 应用论文'),
        ('国际原油价格影响因素解释结构模型分析', '../pdf/国际原油价格影响因素解释结构模型分析.pdf', '5 页 · 扫描版，无文字层'),
        ('基于解释结构模型的城市轨道交通系统优化', '../pdf/基于解释结构模型的城市轨道交通系统优化.pdf', '7 页 · 应用论文'),
        ('基于解释结构模型的煤矿安全主要影响因素分析', '../pdf/基于解释结构模型的煤矿安全主要影响因素分析.pdf', '3 页 · 应用论文'),
        ('基于解释结构模型的电子商务项目风险分析', '../pdf/基于解释结构模型的电子商务项目风险分析.pdf', '3 页 · 应用论文'),
    ],
    11: [('系统工程（第 4 版）· 汪应洛', '../pdf/系统工程_第4版_╱（汪应洛西安交大）.pdf', '267 页 · 课程参考教材（扫描版，无文字层）')],
}
# 只提供下载、不做 iframe 预览的附属资料（如 PPTX）
UNIT_DOWNLOADS = {
    9: [('港珠澳大桥讨论 PPT', '../pdf/珠港澳大桥讨论.pptx', '1 页 · 讨论课 PPT（浏览器无法直接预览，请下载）')],
}

def pdf_url(path):
    """把含中文/特殊字符的相对路径转成 URL，保留斜杠。"""
    return quote(path, safe='/')
# ─────────────────────────────────────────────────────────────
# 单元页共享样式（沿用财务管理复习站的纸面感视觉）
# ─────────────────────────────────────────────────────────────
UNIT_CSS = r'''
  @import url('https://fonts.googleapis.com/css2?family=Noto+Serif+SC:wght@400;600;700&family=Noto+Sans+SC:wght@300;400;500;600&display=swap');
  :root {
    --ink:#1a1410; --red:#c0392b; --red-light:#f9edec;
    --gold:#a07800; --gold-light:#fdf8e8;
    --blue:#1a4a7a; --blue-light:#eaf1f8;
    --green:#1a5c3a; --green-light:#eaf5ef;
    --border:#d4c8b8; --bg:#faf8f4; --paper:#fffefb;
  }
  * { box-sizing:border-box; margin:0; padding:0; }
  body { font-family:'Noto Sans SC','PingFang SC',sans-serif; background:var(--bg); color:var(--ink); font-size:15px; line-height:1.85; }
  .header { background:linear-gradient(135deg,#1a3a5c 0%,#1a4a7a 60%,#2a5a8a 100%); color:#fff; padding:44px 48px 34px; position:relative; overflow:hidden; }
  .header::before { content:''; position:absolute; top:-50px; right:-50px; width:260px; height:260px; border-radius:50%; background:rgba(255,255,255,.05); }
  .header::after { content:''; position:absolute; bottom:-70px; left:80px; width:180px; height:180px; border-radius:50%; background:rgba(255,255,255,.04); }
  .header .chapter-tag { font-size:11px; letter-spacing:4px; color:rgba(255,255,255,.6); margin-bottom:11px; text-transform:uppercase; }
  .header h1 { font-family:'Noto Serif SC',serif; font-size:29px; font-weight:700; letter-spacing:2px; position:relative; }
  .header .subtitle { margin-top:9px; color:rgba(255,255,255,.68); font-size:13px; letter-spacing:1px; position:relative; }
  .nav { display:flex; background:var(--paper); border-bottom:2px solid var(--border); padding:0 30px; overflow-x:auto; gap:2px; position:sticky; top:0; z-index:20; }
  .nav-tab { padding:13px 17px; font-size:13px; font-weight:500; color:#999; cursor:pointer; border-bottom:3px solid transparent; white-space:nowrap; transition:color .2s,border-color .2s; margin-bottom:-2px; user-select:none; }
  .nav-tab:hover { color:var(--blue); }
  .nav-tab.active { color:var(--blue); border-bottom-color:var(--red); font-weight:600; }
  .main { max-width:960px; margin:0 auto; padding:34px 24px 100px; }
  .section { display:none; }
  .section.active { display:block; }
  .sec-title { font-family:'Noto Serif SC',serif; font-size:18px; font-weight:700; color:var(--blue); border-left:4px solid var(--red); padding-left:14px; margin:34px 0 16px; }
  .sec-title:first-child { margin-top:0; }
  .sub-title { font-size:14px; font-weight:600; color:var(--ink); margin:18px 0 9px; padding-left:10px; border-left:3px solid var(--gold); }
  p { margin:9px 0; font-size:14px; line-height:1.9; }
  .lead { font-size:14.5px; color:#444; background:var(--blue-light); border-left:4px solid var(--blue); border-radius:0 6px 6px 0; padding:13px 17px; margin:14px 0 20px; }
  .card { background:var(--paper); border:1px solid var(--border); border-radius:8px; padding:18px 22px; margin-bottom:15px; }
  .card-title { font-weight:600; font-size:15px; margin-bottom:10px; display:flex; align-items:center; gap:8px; flex-wrap:wrap; }
  .badge { display:inline-block; padding:2px 9px; border-radius:20px; font-size:11px; font-weight:600; letter-spacing:.3px; flex-shrink:0; }
  .badge-red { background:var(--red-light); color:var(--red); }
  .badge-gold { background:var(--gold-light); color:var(--gold); }
  .badge-blue { background:var(--blue-light); color:var(--blue); }
  .badge-green { background:var(--green-light); color:var(--green); }
  .badge-grey { background:#eeeae4; color:#6b6257; }
  .concept-grid { display:grid; grid-template-columns:1fr 1fr; gap:12px; margin-bottom:16px; }
  .concept-item { background:var(--paper); border:1px solid var(--border); border-radius:6px; padding:13px 16px; }
  .concept-item .term { font-weight:600; color:var(--blue); font-size:13.5px; margin-bottom:5px; }
  .concept-item .def { font-size:13px; color:#555; line-height:1.78; }
  .concept-item .def em { color:var(--red); font-style:normal; font-weight:600; }
  .keypoint { display:flex; gap:12px; margin-bottom:11px; align-items:flex-start; }
  .keypoint-num { flex-shrink:0; width:24px; height:24px; background:var(--red); color:#fff; border-radius:50%; font-size:11px; font-weight:700; display:flex; align-items:center; justify-content:center; }
  .keypoint-num.blue { background:var(--blue); } .keypoint-num.gold { background:var(--gold); } .keypoint-num.green { background:var(--green); }
  .keypoint-body { flex:1; font-size:14px; line-height:1.8; }
  .keypoint-body strong { color:var(--red); }
  .formula-box { background:#f2f6fb; border:1px solid #c2d3e8; border-left:4px solid var(--blue); border-radius:6px; padding:13px 17px; margin:12px 0; }
  .formula-name { font-size:11px; color:var(--blue); font-weight:700; letter-spacing:1.3px; margin-bottom:6px; }
  .formula-body { font-family:'Noto Serif SC','Courier New',serif; font-size:14.5px; color:var(--ink); line-height:2; white-space:pre-wrap; }
  .formula-note { font-size:12.5px; color:#666; margin-top:7px; line-height:1.8; }
  pre.eq { font-family:Consolas,'Courier New',monospace; font-size:13px; line-height:1.85; background:#f7f9fc; border:1px dashed #c2d3e8; border-radius:6px; padding:12px 15px; overflow-x:auto; margin:10px 0; color:#1a3550; }
  .alert { border-radius:6px; padding:12px 16px; margin:12px 0; font-size:13.5px; line-height:1.85; }
  .alert-red { background:var(--red-light); border-left:4px solid var(--red); color:#7a1c12; }
  .alert-gold { background:var(--gold-light); border-left:4px solid var(--gold); color:#6a4f00; }
  .alert-green { background:var(--green-light); border-left:4px solid var(--green); color:#0f3d25; }
  .alert-blue { background:var(--blue-light); border-left:4px solid var(--blue); color:#0f2f54; }
  table { width:100%; border-collapse:collapse; font-size:13.5px; margin:12px 0; }
  th { background:var(--blue); color:#fff; padding:9px 12px; text-align:left; font-weight:600; }
  td { padding:8px 12px; border-bottom:1px solid #e8e0d8; vertical-align:top; line-height:1.75; }
  tr:nth-child(even) td { background:#f8f7f4; }
  tr:hover td { background:var(--blue-light); }
  table.matrix { width:auto; min-width:60%; font-family:Consolas,'Courier New',monospace; text-align:center; }
  table.matrix th, table.matrix td { text-align:center; padding:6px 10px; }
  table.matrix th { background:#e6edf5; color:var(--blue); }
  ul.styled { padding-left:20px; font-size:14px; line-height:1.95; margin:8px 0; }
  ul.styled li::marker { color:var(--red); }
  ol.styled { padding-left:22px; font-size:14px; line-height:1.95; margin:8px 0; }
  ol.styled li::marker { color:var(--blue); font-weight:600; }
  .qa-item { border:1px solid var(--border); border-radius:8px; margin-bottom:11px; overflow:hidden; }
  .qa-q { background:#f5f3ef; padding:12px 16px; font-weight:600; font-size:13.5px; cursor:pointer; display:flex; align-items:flex-start; gap:10px; }
  .qa-q:hover { background:var(--blue-light); }
  .qa-q::before { content:'Q'; flex-shrink:0; width:22px; height:22px; background:var(--red); color:#fff; border-radius:4px; font-size:11px; font-weight:700; display:flex; align-items:center; justify-content:center; margin-top:1px; }
  .qa-a { padding:13px 17px; font-size:13.5px; line-height:1.9; color:#333; border-top:1px solid var(--border); background:var(--paper); display:none; }
  .qa-a.open { display:block; }
  .qa-a strong { color:var(--blue); }
  .pq-item { border:1px solid var(--border); border-radius:7px; margin-bottom:10px; overflow:hidden; }
  .pq-q { padding:11px 15px; font-size:13.5px; cursor:pointer; display:flex; align-items:flex-start; gap:10px; background:#f7f5f1; }
  .pq-q:hover { background:var(--blue-light); }
  .pq-q > div:nth-child(2) { flex:1; min-width:0; }
  .pq-q::after { content:'+'; margin-left:auto; flex-shrink:0; width:20px; height:20px; border:1px solid var(--border); border-radius:4px; background:var(--paper); color:var(--blue); font-size:14px; font-weight:700; line-height:18px; text-align:center; }
  .pq-item.open .pq-q::after { content:'−'; background:var(--blue); border-color:var(--blue); color:#fff; }
  .pq-num { flex-shrink:0; min-width:26px; height:22px; background:var(--blue); color:#fff; border-radius:4px; font-size:11px; font-weight:700; display:flex; align-items:center; justify-content:center; padding:0 4px; }
  .pq-a { padding:10px 16px 12px 52px; font-size:13px; color:#333; border-top:1px dashed var(--border); background:var(--paper); display:none; line-height:1.85; }
  .pq-a.open { display:block; }
  .pq-a .ans-tag { display:inline-block; background:var(--green); color:#fff; font-size:11px; font-weight:700; padding:1px 8px; border-radius:3px; margin-right:6px; }
  .mindmap { background:var(--paper); border:1px solid var(--border); border-radius:8px; padding:20px; margin-bottom:16px; }
  .mindmap-center { text-align:center; font-family:'Noto Serif SC',serif; font-size:17px; font-weight:700; color:var(--blue); padding-bottom:13px; border-bottom:2px solid var(--border); margin-bottom:16px; }
  .mindmap-branches { display:grid; grid-template-columns:1fr 1fr; gap:13px; }
  .branch { border:1px solid var(--border); border-radius:6px; overflow:hidden; }
  .branch-head { padding:8px 13px; font-weight:600; font-size:13px; }
  .branch-head.red { background:var(--red); color:#fff; } .branch-head.blue { background:var(--blue); color:#fff; }
  .branch-head.gold { background:var(--gold); color:#fff; } .branch-head.green { background:var(--green); color:#fff; }
  .branch-body { padding:9px 13px; font-size:12.5px; color:#444; line-height:1.9; }
  .branch-body li { list-style:none; padding:1px 0; } .branch-body li::before { content:'› '; color:var(--red); font-weight:700; }
  .compare-grid { display:grid; grid-template-columns:1fr 1fr 1fr; gap:12px; margin:12px 0; }
  .compare-card { border:1px solid var(--border); border-radius:6px; overflow:hidden; }
  .compare-head { padding:8px 12px; font-size:13px; font-weight:600; }
  .compare-head.r { background:var(--red); color:#fff; } .compare-head.b { background:var(--blue); color:#fff; } .compare-head.g { background:var(--green); color:#fff; }
  .compare-body { padding:10px 12px; font-size:12.5px; color:#444; line-height:1.85; }
  .compare-body li { list-style:none; padding:1px 0; } .compare-body li::before { content:'· '; color:#999; }
  .steps { counter-reset:st; margin:12px 0; }
  .step { position:relative; padding:11px 14px 11px 48px; background:var(--paper); border:1px solid var(--border); border-radius:6px; margin-bottom:8px; font-size:13.5px; line-height:1.8; }
  .step::before { counter-increment:st; content:counter(st); position:absolute; left:12px; top:11px; width:24px; height:24px; background:var(--blue); color:#fff; border-radius:50%; font-size:11px; font-weight:700; display:flex; align-items:center; justify-content:center; }
  .flow { display:flex; flex-wrap:wrap; align-items:center; gap:6px; margin:14px 0; }
  .flow span { background:var(--blue-light); border:1px solid #c2d3e8; color:var(--blue); border-radius:5px; padding:5px 11px; font-size:12.5px; font-weight:600; }
  .flow i { color:var(--red); font-style:normal; font-weight:700; }
  .timeline { border-left:3px solid var(--border); margin:14px 0 18px 8px; padding-left:20px; }
  .tl-item { position:relative; margin-bottom:15px; }
  .tl-item::before { content:''; position:absolute; left:-27px; top:7px; width:11px; height:11px; background:var(--red); border:2px solid var(--paper); border-radius:50%; box-shadow:0 0 0 1px var(--red); }
  .tl-date { font-size:12px; font-weight:700; color:var(--red); letter-spacing:.5px; }
  .tl-body { font-size:13.5px; line-height:1.8; }
  .layer { display:flex; align-items:stretch; gap:10px; margin-bottom:9px; }
  .layer-tag { flex-shrink:0; width:92px; background:var(--blue); color:#fff; border-radius:5px; display:flex; align-items:center; justify-content:center; font-size:12.5px; font-weight:600; text-align:center; padding:8px 4px; }
  .layer-tag.l2 { background:#2a5a8a; } .layer-tag.l3 { background:#4a7aa8; } .layer-tag.l4 { background:#6f96bb; }
  .layer-body { flex:1; border:1px solid var(--border); border-radius:5px; background:var(--paper); padding:9px 14px; font-size:13.5px; line-height:1.8; }
  .src-note { margin-top:38px; padding-top:14px; border-top:1px dashed var(--border); font-size:12px; color:#8a8073; line-height:1.8; }
  code.inline { font-family:Consolas,'Courier New',monospace; background:#f0f2f5; border-radius:3px; padding:1px 5px; font-size:12.5px; color:#1a4a7a; }
  /* ── 原件预览 ── */
  .pdf-block { margin-bottom:28px; }
  .pdf-head { display:flex; align-items:center; justify-content:space-between; gap:12px; flex-wrap:wrap;
    background:var(--paper); border:1px solid var(--border); border-radius:8px 8px 0 0; padding:11px 16px; }
  .pdf-name { font-weight:600; font-size:14.5px; color:var(--blue); }
  .pdf-meta { font-size:12px; color:#888; margin-top:2px; line-height:1.6; }
  .pdf-actions { display:flex; gap:8px; flex-wrap:wrap; }
  .pdf-btn { display:inline-flex; align-items:center; padding:6px 13px; border:1px solid var(--border);
    border-radius:5px; color:var(--blue); text-decoration:none; font-size:12.5px; background:var(--bg); white-space:nowrap; }
  .pdf-btn:hover { background:var(--blue-light); }
  .pdf-btn.primary { background:var(--red); border-color:var(--red); color:#fff; }
  .pdf-btn.primary:hover { background:#a83224; }
  .pdf-viewer { display:block; width:100%; height:78vh; min-height:600px;
    border:1px solid var(--border); border-top:none; border-radius:0 0 8px 8px; background:var(--paper); }
  .pdf-slot { width:100%; min-height:600px; }
  .pdf-slot::before { content:'📄 加载中…'; display:flex; align-items:center; justify-content:center;
    min-height:600px; color:#999; font-size:13px; letter-spacing:.5px;
    border:1px dashed var(--border); border-top:none; border-radius:0 0 8px 8px; background:var(--paper); }
  .pdf-slot.busy::before, .pdf-slot.loaded::before { content:none; }
  .pdf-slot.loaded { border:none; padding:0; box-shadow:none; }
  /* 原件在线预览 */
  .pdfjs-wrap { border:1px solid var(--border); border-top:none; border-radius:0 0 8px 8px; overflow:hidden; }
  .pdfjs-toolbar { display:flex; align-items:center; justify-content:space-between; gap:10px; flex-wrap:wrap;
    padding:8px 14px; background:var(--blue-light); border-bottom:1px solid var(--border);
    font-size:13px; color:var(--ink); }
  .pdfjs-toolbar-group { display:flex; align-items:center; gap:6px; }
  .pdfjs-btn { display:inline-flex; align-items:center; padding:4px 10px; background:var(--paper);
    border:1px solid var(--border); border-radius:4px; cursor:pointer; font-size:13px;
    color:var(--ink); font-family:inherit; text-decoration:none; }
  .pdfjs-btn:hover { background:var(--blue); color:#fff; border-color:var(--blue); }
  .pdfjs-btn:disabled { opacity:.5; cursor:not-allowed; }
  .pdfjs-info { color:var(--blue); font-weight:600; }
  .pdfjs-container { width:100%; height:78vh; min-height:600px; overflow:auto;
    background:var(--paper); text-align:center; }
  .pdfjs-page-slot { display:flex; align-items:center; justify-content:center; overflow:hidden; }
  .pdfjs-page { display:block; max-width:100%; max-height:100%; width:auto; height:auto;
    box-shadow:0 1px 4px rgba(0,0,0,.08); background:#fff; }
  .pdfjs-loading { display:flex; align-items:center; justify-content:center; height:78vh;
    min-height:600px; color:#999; font-size:13px; }
  .dl-only { background:var(--paper); border:1px solid var(--border); border-left:4px solid var(--gold);
    border-radius:6px; padding:11px 16px; margin-bottom:12px; display:flex; align-items:center;
    justify-content:space-between; gap:12px; flex-wrap:wrap; }
  @media (max-width:640px) {
    .header { padding:26px 18px 20px; } .header h1 { font-size:21px; }
    .nav { padding:0 8px; } .main { padding:22px 12px 60px; }
    .concept-grid, .mindmap-branches, .compare-grid { grid-template-columns:1fr; }
    .layer { flex-direction:column; } .layer-tag { width:100%; padding:5px; }
    .pdf-viewer, .pdfjs-container, .pdfjs-loading { height:60vh; min-height:400px; }
    .pdf-slot::before { min-height:400px; }
    .pdf-head { flex-direction:column; align-items:flex-start; }
    .exam-banner, .exam-legend { flex-direction:column; align-items:flex-start; }
  }
  /* ── 考点星级 ── */
  .star { font-weight:700; letter-spacing:1px; white-space:nowrap; }
  .star.s3 { color:var(--red); }
  .star.s2 { color:var(--gold); }
  .star.s1 { color:#8a8073; }
  .topic-star { display:inline-block; padding:0 .45em; border-radius:4px; font-size:.85em; line-height:1.55; }
  .topic-star.s3 { background:var(--red-light); }
  .topic-star.s2 { background:var(--gold-light); color:#795b00; }
  .topic-star.s1 { background:#f0ece6; color:#695e51; }
  .qa-q > .topic-star { flex-shrink:0; margin-top:2px; }
  .exam-banner { background:var(--red-light); border-left:4px solid var(--red); border-radius:0 6px 6px 0;
    padding:11px 16px; margin:0 0 20px; font-size:13.5px; color:#7a1c12; display:flex; gap:10px;
    flex-wrap:wrap; align-items:center; }
  .exam-banner strong { color:var(--red); }
  .exam-legend { display:flex; gap:10px; flex-wrap:wrap; margin:12px 0 16px; }
  .exam-legend div { background:var(--paper); border:1px solid var(--border); border-radius:6px;
    padding:8px 13px; font-size:12.5px; line-height:1.7; }
  table.exam-table th:nth-child(2), table.exam-table td:nth-child(2) { white-space:nowrap; }
  /* ── 速记口诀 ── */
  .mnemonic { background:var(--paper); border:1px solid var(--border); border-left:3px solid var(--gold);
    border-radius:0 6px 6px 0; padding:10px 14px; margin:10px 0; }
  .mn-head { font-weight:700; font-size:14px; color:var(--blue); margin-bottom:5px; }
  .mn-key { color:var(--red); }
  .mn-map { font-size:13px; line-height:1.9; }
  .mn-link { font-size:12.5px; color:#6f6050; margin-top:5px; }
'''
UNIT_JS = r'''
  // 按需渲染原件，切走后保留已渲染结果
  function ensurePdfLoaded(sectionEl){
    if(!sectionEl) return;
    sectionEl.querySelectorAll('.pdf-slot').forEach(function(slot){
      if(slot.dataset.state) return;
      var src = slot.dataset.pdf;
      if(!src) return;
      slot.dataset.state = 'busy';
      slot.classList.add('busy');
      slot.innerHTML = '<div class="pdfjs-loading">⏳ 正在加载…</div>';
      renderPdf(slot, src);
    });
  }

  function fallbackViewer(slot, src){
    slot.innerHTML = '';
    var f = document.createElement('iframe');
    f.className = 'pdf-viewer';
    f.src = src;
    f.title = slot.dataset.title || '预览';
    slot.appendChild(f);
    slot.classList.add('loaded');
    slot.dataset.state = 'done';
  }

  function waitForPdfJs(){
    if(window.pdfjsLib) return Promise.resolve(true);
    return new Promise(function(resolve){
      var n = 0;
      var timer = setInterval(function(){
        n++;
        if(window.pdfjsLib){ clearInterval(timer); resolve(true); }
        else if(n > 160){ clearInterval(timer); resolve(false); }
      }, 50);
    });
  }

  async function renderPdf(slot, src){
    var ready = await waitForPdfJs();
    if(!ready){ fallbackViewer(slot, src); return; }
    try{
      pdfjsLib.GlobalWorkerOptions.workerSrc = 'https://cdnjs.cloudflare.com/ajax/libs/pdf.js/3.11.174/pdf.worker.min.js';
      var pdf = await pdfjsLib.getDocument({ url: src }).promise;
      var total = pdf.numPages;
      slot.innerHTML = '';
      var wrap = document.createElement('div'); wrap.className = 'pdfjs-wrap';
      var bar = document.createElement('div'); bar.className = 'pdfjs-toolbar';
      bar.innerHTML = '<div class="pdfjs-toolbar-group">'
        + '<span class="pdfjs-info"><span class="cur">1</span> / ' + total + '</span>'
        + '</div><div class="pdfjs-toolbar-group">'
        + '<button class="pdfjs-btn" data-act="out">− 缩小</button>'
        + '<span class="pdfjs-info zoom">120%</span>'
        + '<button class="pdfjs-btn" data-act="in">+ 放大</button>'
        + '<a class="pdfjs-btn" href="' + src + '" download>↓ 下载</a>'
        + '</div>';
      wrap.appendChild(bar);
      var box = document.createElement('div'); box.className = 'pdfjs-container';
      wrap.appendChild(box);
      slot.appendChild(wrap);

      var st = { pdf:pdf, box:box, total:total, scale:1.2, cur:1, gen:0,
                 zoomSpan:bar.querySelector('.zoom'), curSpan:bar.querySelector('.cur'),
                 rendered:{}, pending:{}, slots:[], pageW:0, pageH:0, slotH:0, fit:1 };
      var firstPage = await pdf.getPage(1);

      function measure(){
        var vp = firstPage.getViewport({ scale: st.scale });
        st.pageW = vp.width; st.pageH = vp.height;
        var avail = st.box.clientWidth - 16;
        st.fit = (avail > 0) ? Math.min(1, avail / st.pageW) : 1;
        st.slotH = Math.max(60, st.pageH * st.fit + 16);
      }

      function drawPage(n){
        if(n < 1 || n > st.total || st.rendered[n] || st.pending[n]) return;
        var gen = st.gen;
        st.pending[n] = true;
        (async function(){
          try{
            var page = await st.pdf.getPage(n);
            if(gen !== st.gen) return;
            var vp = page.getViewport({ scale: st.scale });
            var cv = document.createElement('canvas'); cv.className = 'pdfjs-page';
            cv.width = vp.width; cv.height = vp.height;
            var ph = st.slots[n-1];
            if(!ph) return;
            ph.innerHTML = '';
            ph.appendChild(cv);
            await page.render({ canvasContext: cv.getContext('2d'), viewport: vp }).promise;
            if(gen !== st.gen) return;
            st.rendered[n] = cv;
          }catch(e){}
          delete st.pending[n];
        })();
      }

      function release(n){
        var ph = st.slots[n-1];
        if(ph) ph.innerHTML = '';
        delete st.rendered[n];
      }

      function update(){
        var top = st.box.scrollTop, h = st.box.clientHeight;
        var first = Math.max(1, Math.floor(top / st.slotH) - 1);
        var last = Math.min(st.total, Math.ceil((top + h) / st.slotH) + 1);
        st.cur = Math.max(1, Math.min(st.total, Math.floor((top + h/2) / st.slotH) + 1));
        st.curSpan.textContent = st.cur;
        for(var n = first; n <= last; n++) drawPage(n);
        Object.keys(st.rendered).forEach(function(k){
          var m = +k;
          if(m < first - 2 || m > last + 2) release(m);
        });
      }

      function layout(){
        st.gen++;
        measure();
        st.box.innerHTML = '';
        st.rendered = {}; st.pending = {}; st.slots = [];
        var frag = document.createDocumentFragment();
        for(var i = 1; i <= st.total; i++){
          var ph = document.createElement('div');
          ph.className = 'pdfjs-page-slot';
          ph.style.height = st.slotH + 'px';
          frag.appendChild(ph);
          st.slots.push(ph);
        }
        st.box.appendChild(frag);
        st.zoomSpan.textContent = Math.round(st.scale * 100) + '%';
        st.box.scrollTop = (st.cur - 1) * st.slotH;
        update();
      }

      var scrollTimer = null;
      st.box.addEventListener('scroll', function(){
        clearTimeout(scrollTimer);
        scrollTimer = setTimeout(update, 60);
      });
      bar.querySelector('[data-act="out"]').addEventListener('click', function(){
        st.scale = Math.max(0.5, st.scale - 0.2); layout();
      });
      bar.querySelector('[data-act="in"]').addEventListener('click', function(){
        st.scale = Math.min(3.0, st.scale + 0.2); layout();
      });

      layout();
      slot.classList.add('loaded');
      slot.dataset.state = 'done';
    }catch(e){
      fallbackViewer(slot, src);
    }
  }

  function switchTab(id){
    document.querySelectorAll('.section').forEach(function(s){ s.classList.toggle('active', s.id === 'section-'+id); });
    document.querySelectorAll('.nav-tab').forEach(function(t){ t.classList.toggle('active', t.dataset.tab === id); });
    ensurePdfLoaded(document.getElementById('section-'+id));
    window.scrollTo(0,0);
    try { parent.postMessage({type:'unitTab', tab:id}, '*'); } catch(e) {}
  }
  document.addEventListener('DOMContentLoaded', function(){
    var s = document.querySelector('.section.active');
    if(s) ensurePdfLoaded(s);
  });
  function toggleAns(el){
    var a = el.nextElementSibling;
    if(!a) return;
    var open = a.classList.toggle('open');
    if(el.parentElement) el.parentElement.classList.toggle('open', open);
  }
'''
PAGE = '''<!DOCTYPE html>
<html lang="zh-CN">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>__TITLE__ · 管理系统工程复习资料</title>
<style>
__CSS__
</style>
</head>
<body>
<div class="header">
  <div class="chapter-tag">Management Systems Engineering · __TAG__</div>
  <h1>__TITLE__</h1>
  <div class="subtitle">__SUBTITLE__</div>
</div>
<div class="nav">
__NAVTABS__
</div>
<div class="main">
__SECTIONS__
</div>
<script src="https://cdnjs.cloudflare.com/ajax/libs/pdf.js/3.11.174/pdf.min.js" async></script>
<script>
__JS__
</script>
</body>
</html>
'''

def _star_class(level):
    return 's3' if level == '★★★' else ('s2' if level == '★★' else 's1')

def render_topic_stars(unit_id, body):
    """用本单元考点清单的星级渲染知识点标记。"""
    levels = {key: level for level, _, _, _, key in EXAM_MAP.get(unit_id, {}).get('rows', [])}
    labels = {level: name for level, name, _ in EXAM_LEGEND}

    def badge(match):
        level = levels[match[1]]
        label = f'{len(level)} 星 · {labels[level]}'
        return (f' <span class="star topic-star {_star_class(level)}" role="img"'
                f' title="{label}" aria-label="{label}">{level}</span>')

    return re.sub(r'\[\[考点:([a-z0-9-]+)\]\]', badge, body)

def exam_banner(unit_id):
    """知识框架标签顶部的星级统计横幅。"""
    d = EXAM_MAP.get(unit_id)
    if not d:
        return ''
    n3 = sum(1 for r in d['rows'] if r[0] == '★★★')
    n2 = sum(1 for r in d['rows'] if r[0] == '★★')
    n1 = sum(1 for r in d['rows'] if r[0] == '★')
    return ('<div class="exam-banner"><span class="star s3">★★★</span>'
            '<strong>必考核心 %d 项</strong><span class="star s2">★★</span>'
            '<span>重点掌握 %d 项</span><span class="star s1">★</span>'
            '<span>了解 %d 项</span></div>' % (n3, n2, n1))

def render_mnemonics(unit_id):
    """按考点清单顺序生成速记口诀卡片；网页、md 源稿与合订 PDF 共用。"""
    d = EXAM_MAP.get(unit_id)
    if not d:
        return ''
    parts = []
    for level, name, typ, req, key in d['rows']:
        m = MNEMONICS.get(key)
        if not m:
            continue
        phrase, items, link = m
        parts.append('<div class="mnemonic">')
        parts.append('  <div class="mn-head"><span class="star %s">%s</span> %s'
                     ' <span class="mn-key">口诀「%s」</span></div>' %
                     (_star_class(level), level, html_lib.escape(name), html_lib.escape(phrase)))
        parts.append('  <div class="mn-map">%s</div>' % html_lib.escape('；'.join(items)))
        parts.append('  <div class="mn-link">串记：%s</div>' % html_lib.escape(link))
        parts.append('</div>')
    return '\n'.join(parts)

def build_exam_tab(unit_id):
    """生成「考点星级」标签：等级图例、考点表、必考精讲、速记口诀。"""
    d = EXAM_MAP.get(unit_id)
    if not d:
        return None
    parts = ['  <div class="sec-title">考点等级</div>', '<div class="exam-legend">']
    for level, name, desc in EXAM_LEGEND:
        parts.append('<div><span class="star %s">%s</span> %s · %s</div>' %
                     (_star_class(level), level, name, desc))
    parts.append('</div>')
    parts.append('  <div class="sec-title">考点清单</div>')
    parts.append('<table class="exam-table"><tr><th>考点</th><th>等级</th><th>题型</th><th>掌握要求</th></tr>')
    for level, name, typ, req, _ in d['rows']:
        parts.append('<tr><td>%s</td><td><span class="star %s">%s</span></td><td>%s</td><td>%s</td></tr>' %
                     (html_lib.escape(name), _star_class(level), level, html_lib.escape(typ), html_lib.escape(req)))
    parts.append('</table>')
    if unit_id == 11:
        parts.append('  <div class="sec-title">题型与分值分布</div>')
        parts.append('<table><tr><th>题型</th><th>分值</th><th>考查内容</th></tr>')
        for typ, score, desc in EXAM_DISTRIBUTION:
            parts.append('<tr><td>%s</td><td>%s</td><td>%s</td></tr>' %
                         (html_lib.escape(typ), html_lib.escape(score), html_lib.escape(desc)))
        parts.append('</table>')
    parts.append('  <div class="sec-title">速记口诀</div>')
    parts.append(render_mnemonics(unit_id))
    if d.get('notes'):
        parts.append('  <div class="sec-title">必考精讲</div>')
        parts.append(d['notes'].strip())
    return '\n'.join(parts)

def build_pdf_tab(unit_id):
    """生成「原始讲义」标签页内容：懒加载 iframe + 新窗口/下载按钮。"""
    pdfs = UNIT_PDFS.get(unit_id, [])
    dls = UNIT_DOWNLOADS.get(unit_id, [])
    if not pdfs and not dls:
        return None
    parts = ['  <div class="sec-title">原始资料</div>']
    for name, path, note in pdfs:
        url = pdf_url(path)
        fn = Path(path).name
        disp = html_lib.escape(name)
        parts.append('''<div class="pdf-block">
  <div class="pdf-head">
    <div class="pdf-name">📄 %s</div>
    <div class="pdf-actions">
      <a class="pdf-btn" href="%s" target="_blank" rel="noopener">↗ 新窗口打开</a>
      <a class="pdf-btn primary" href="%s" download="%s">↓ 下载 PDF</a>
    </div>
  </div>
  <div class="pdf-slot" data-pdf="%s" data-title="%s"></div>
</div>''' % (disp, url, url, html_lib.escape(fn), url, disp))
    for name, path, note in dls:
        url = pdf_url(path)
        fn = Path(path).name
        parts.append('''<div class="dl-only">
  <div class="pdf-name">📎 %s</div>
  <a class="pdf-btn primary" href="%s" download="%s">↓ 下载</a>
</div>''' % (html_lib.escape(name), url, html_lib.escape(fn)))
    return '\n'.join(parts)

def build_unit_page(unit):
    navtabs = []
    sections = []
    tabs = list(unit['tabs'])
    pdf_tab = build_pdf_tab(unit['id'])
    if pdf_tab:
        tabs.append(('pdf', '📄 原始讲义', pdf_tab))
    exam_tab = build_exam_tab(unit['id'])
    if exam_tab:
        tabs.insert(1, ('exam', '🎯 考点星级', exam_tab))
    banner = exam_banner(unit['id'])
    for i, (tid, label, body) in enumerate(tabs):
        active = ' active' if i == 0 else ''
        if i == 0 and banner:
            body = banner + '\n' + body
        navtabs.append('  <div class="nav-tab%s" data-tab="%s" onclick="switchTab(\'%s\')">%s</div>' % (active, tid, tid, label))
        sections.append('<div class="section%s" id="section-%s">\n\n%s\n\n</div>' % (active, tid, render_topic_stars(unit['id'], body.strip())))
    out = (PAGE.replace('__TITLE__', unit['title'])
               .replace('__TAG__', unit.get('tag', str(unit['id'])))
               .replace('__SUBTITLE__', unit['subtitle'])
               .replace('__CSS__', UNIT_CSS)
               .replace('__NAVTABS__', '\n'.join(navtabs))
               .replace('__SECTIONS__', '\n\n'.join(sections))
               .replace('__JS__', UNIT_JS))
    return out

# ─────────────────────────────────────────────────────────────
# md/ 源稿：从页面内容反向生成可编辑的复习稿
# ─────────────────────────────────────────────────────────────
def _table_to_md(match):
    rows = re.findall(r'<tr[^>]*>(.*?)</tr>', match.group(1), flags=re.S)
    lines = []
    for i, row in enumerate(rows):
        cells = re.findall(r'<t[hd][^>]*>(.*?)</t[hd]>', row, flags=re.S)
        cells = [re.sub(r'<[^>]+>', '', c).strip().replace('\n', ' ') for c in cells]
        if not cells:
            continue
        lines.append('| ' + ' | '.join(cells) + ' |')
        if i == 0:
            lines.append('| ' + ' | '.join(['---'] * len(cells)) + ' |')
    return '\n' + '\n'.join(lines) + '\n'

def html_to_md(fragment):
    s = fragment
    # 表格先整体转成 Markdown 表格，避免后续去标签时行列错位
    s = re.sub(r'<table[^>]*>(.*?)</table>', _table_to_md, s, flags=re.S)
    s = re.sub(r'<div class="sec-title"[^>]*>(.*?)</div>', r'\n### \1\n', s, flags=re.S)
    s = re.sub(r'<div class="sub-title"[^>]*>(.*?)</div>', r'\n#### \1\n', s, flags=re.S)
    s = re.sub(r'<div class="card-title"[^>]*>(.*?)</div>', r'\n**\1**\n', s, flags=re.S)
    s = re.sub(r'<div class="keypoint-num[^"]*">(.*?)</div>', r'\1. ', s, flags=re.S)
    s = re.sub(r'<div class="pq-num">(.*?)</div>', r'**\1** ', s, flags=re.S)
    s = re.sub(r'<div class="step">', '\n- ', s)
    s = re.sub(r'<div class="(?:formula-name|tl-date|layer-tag[^"]*|branch-head[^"]*|mn-head)"[^>]*>(.*?)</div>', r'\n**\1**\n', s, flags=re.S)
    s = re.sub(r'<div class="concept-item"[^>]*>\s*<div class="term">(.*?)</div>\s*<div class="def">(.*?)</div>\s*</div>',
               lambda m: '\n- **%s**：%s' % (re.sub('<[^>]+>', '', m.group(1)), re.sub('<[^>]+>', '', m.group(2))), s, flags=re.S)
    s = re.sub(r'<li[^>]*>', '\n- ', s)
    s = re.sub(r'</li>', '', s)
    s = re.sub(r'</(p|div|tr|pre|h[1-6]|table|ul|ol)>', '\n', s)
    s = re.sub(r'<br\s*/?>', '\n', s)
    s = re.sub(r'<[^>]+>', '', s)
    s = html_lib.unescape(s)
    s = re.sub(r'\n{3,}', '\n\n', s)
    s = re.sub(r'\n\n(?=- )', '\n', s)
    lines = [ln.strip() for ln in s.split('\n')]
    lines = [re.sub(r'\s+$', '', ln) for ln in lines]
    out, blank = [], False
    for ln in lines:
        if not ln:
            if not blank and out:
                out.append('')
            blank = True
        else:
            out.append(ln)
            blank = False
    return '\n'.join(out).strip()

def build_md(unit):
    parts = ['# %s' % unit['title'], '']
    tabs = list(unit['tabs'])
    exam_tab = build_exam_tab(unit['id'])
    if exam_tab:
        tabs.insert(1, ('exam', '🎯 考点星级', exam_tab))
    banner = exam_banner(unit['id'])
    for i, (tid, label, body) in enumerate(tabs):
        if i == 0 and banner:
            body = banner + '\n' + body
        parts.append('---')
        parts.append('')
        parts.append('## 【%s】%s' % (tid, re.sub(r'^[^\u4e00-\u9fa5A-Za-z]+', '', label).strip() or label))
        parts.append('')
        parts.append(html_to_md(render_topic_stars(unit['id'], body)))
        parts.append('')
    # 同步原件清单
    pdfs = UNIT_PDFS.get(unit['id'], [])
    dls = UNIT_DOWNLOADS.get(unit['id'], [])
    if pdfs or dls:
        parts.extend(['---', '', '## 【pdf】原始资料', ''])
        for name, path, note in pdfs + dls:
            parts.append('- %s' % name)
    return '\n'.join(parts) + '\n'

# ─────────────────────────────────────────────────────────────
# index.html 总入口
# ─────────────────────────────────────────────────────────────
INDEX = r'''<!DOCTYPE html>
<html lang="zh-CN">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>管理系统工程 · 复习资料汇总</title>
<style>
  @import url('https://fonts.googleapis.com/css2?family=Noto+Serif+SC:wght@400;600;700&family=Noto+Sans+SC:wght@300;400;500;600&display=swap');
  :root {
    --ink:#1a1410; --red:#c0392b; --red-light:#f9edec; --gold:#a07800; --gold-light:#fdf8e8;
    --blue:#1a4a7a; --blue-light:#eaf1f8; --green:#1a5c3a; --green-light:#eaf5ef;
    --border:#d4c8b8; --bg:#faf8f4; --paper:#fffefb; --sidebar-width:286px;
  }
  * { box-sizing:border-box; margin:0; padding:0; }
  body { font-family:'Noto Sans SC','PingFang SC',sans-serif; background:var(--bg); color:var(--ink); font-size:15px; line-height:1.85; height:100vh; overflow:hidden; }
  .header { background:linear-gradient(135deg,#1a3a5c 0%,#1a4a7a 60%,#2a5a8a 100%); color:#fff; padding:20px 34px; height:76px; display:flex; align-items:center; position:relative; overflow:hidden; }
  .header::before { content:''; position:absolute; top:-50px; right:-50px; width:260px; height:260px; border-radius:50%; background:rgba(255,255,255,.05); }
  .header h1 { font-family:'Noto Serif SC',serif; font-size:23px; font-weight:700; letter-spacing:2px; z-index:1; }
  .header .subtitle { margin-left:20px; color:rgba(255,255,255,.65); font-size:12.5px; letter-spacing:1px; z-index:1; }
  .container { display:flex; height:calc(100vh - 76px); }
  .sidebar { width:var(--sidebar-width); background:var(--paper); border-right:2px solid var(--border); flex-shrink:0; display:flex; flex-direction:column; transition:width .3s ease; }
  .sidebar.collapsed { width:70px; }
  .sidebar-header { padding:18px 22px 14px; border-bottom:1px solid var(--border); background:linear-gradient(180deg,#f8f6f2,var(--paper)); min-height:70px; display:flex; flex-direction:column; justify-content:center; }
  .sidebar-title { font-family:'Noto Serif SC',serif; font-size:15.5px; font-weight:700; color:var(--blue); white-space:nowrap; }
  .sidebar.collapsed .sidebar-header > * { display:none; }
  .nav-list { padding:10px 0; flex:1; overflow-y:auto; overflow-x:hidden; }
  .nav-group { padding:13px 24px 5px; font-size:11px; font-weight:700; letter-spacing:1.5px; color:#a09585; white-space:nowrap; }
  .sidebar.collapsed .nav-group { display:none; }
  .nav-item { padding:11px 22px; font-size:13.5px; color:#666; cursor:pointer; border-left:4px solid transparent; display:flex; align-items:center; gap:11px; position:relative; transition:all .2s; }
  .nav-item:hover { background:var(--blue-light); color:var(--blue); }
  .nav-item.active { background:linear-gradient(90deg,rgba(26,74,122,.09),transparent); color:var(--blue); border-left-color:var(--red); font-weight:600; }
  .nav-item .nav-icon { width:24px; height:24px; background:var(--blue); color:#fff; border-radius:6px; font-size:11px; font-weight:700; display:flex; align-items:center; justify-content:center; flex-shrink:0; }
  .nav-item.active .nav-icon { background:var(--red); }
  .nav-item .nav-text { flex:1; line-height:1.5; white-space:nowrap; overflow:hidden; }
  .sidebar.collapsed .nav-item { padding:11px 12px; justify-content:center; }
  .sidebar.collapsed .nav-item .nav-text { display:none; }
  .sidebar.collapsed .nav-item::after { content:attr(data-title); position:absolute; left:100%; top:50%; transform:translateY(-50%); background:var(--ink); color:#fff; padding:6px 12px; border-radius:6px; font-size:13px; white-space:nowrap; opacity:0; visibility:hidden; z-index:1000; margin-left:8px; pointer-events:none; transition:all .2s; }
  .sidebar.collapsed .nav-item:hover::after { opacity:1; visibility:visible; }
  .nav-home { border-bottom:1px solid var(--border); margin-bottom:6px; padding-bottom:14px; }
  .sidebar-footer { border-top:1px solid var(--border); padding:6px 0; }
  .content { flex:1; position:relative; overflow:hidden; }
  .iframe-container { position:absolute; inset:0; opacity:0; transition:opacity .25s; pointer-events:none; }
  .iframe-container.active { opacity:1; pointer-events:auto; }
  .iframe-container iframe { width:100%; height:100%; border:none; background:var(--bg); }
  .welcome { position:absolute; inset:0; overflow-y:auto; background:var(--bg); display:flex; align-items:flex-start; justify-content:center; }
  .welcome-inner { max-width:760px; padding:56px 34px 80px; width:100%; }
  .wc-icon { width:70px; height:70px; background:linear-gradient(135deg,var(--blue),#2a5a8a); color:#fff; border-radius:18px; font-size:32px; display:flex; align-items:center; justify-content:center; margin:0 auto 20px; box-shadow:0 8px 24px rgba(26,74,122,.2); }
  .welcome h2 { font-family:'Noto Serif SC',serif; font-size:25px; color:var(--blue); text-align:center; margin-bottom:10px; }
  .wc-grid { display:grid; grid-template-columns:repeat(auto-fit,minmax(215px,1fr)); gap:12px; margin-bottom:30px; }
  .wc-card { background:var(--paper); border:1px solid var(--border); border-radius:8px; padding:15px 17px; cursor:pointer; transition:.2s; }
  .wc-card:hover { border-color:var(--blue); background:var(--blue-light); transform:translateY(-2px); }
  .wc-card .n { font-family:'Noto Serif SC',serif; font-size:12px; color:var(--red); font-weight:700; letter-spacing:1px; }
  .wc-card .t { font-size:14px; font-weight:600; color:var(--blue); margin:4px 0 3px; }
  .wc-card .d { font-size:12.5px; color:#777; line-height:1.7; }
  .wc-note { background:var(--gold-light); border-left:4px solid var(--gold); border-radius:0 6px 6px 0; padding:13px 17px; font-size:13px; color:#6a4f00; line-height:1.9; margin-bottom:18px; }
  .wc-legend { font-size:12.5px; color:#888; line-height:1.9; border-top:1px dashed var(--border); padding-top:14px; }
  .mobile-toggle { display:none; position:fixed; bottom:20px; left:20px; width:50px; height:50px; background:var(--blue); color:#fff; border:none; border-radius:50%; font-size:20px; cursor:pointer; box-shadow:0 4px 12px rgba(0,0,0,.2); z-index:1000; align-items:center; justify-content:center; }
  .sidebar::-webkit-scrollbar { width:6px; } .sidebar::-webkit-scrollbar-thumb { background:var(--border); border-radius:3px; }
  @media (max-width:768px) {
    .header { padding:14px 18px; height:60px; } .header h1 { font-size:17px; } .header .subtitle { display:none; }
    .container { height:calc(100vh - 60px); }
    .sidebar { position:fixed; left:-100%; top:60px; height:calc(100vh - 60px); z-index:999; transition:left .3s; box-shadow:4px 0 20px rgba(0,0,0,.1); }
    .sidebar.open { left:0; } .mobile-toggle { display:flex; }
    .welcome-inner { padding:34px 18px 70px; }
  }
</style>
</head>
<body>
<div class="header">
  <h1>管理系统工程 · 复习资料汇总</h1>
  <div class="subtitle">Management Systems Engineering Study Guide</div>
</div>
<div class="container">
  <div class="sidebar" id="sidebar">
    <div class="sidebar-header">
        <div class="sidebar-title">📚 单元导航</div>
      </div>
    <div class="nav-list" id="navList">
      <div class="nav-item nav-home" data-title="回到主页" onclick="showWelcome()">
        <div class="nav-icon" style="background:var(--gold)">🏠</div><div class="nav-text">回到主页</div>
      </div>
    </div>
    <div class="sidebar-footer">
      <div class="nav-item" data-title="折叠导航栏" onclick="toggleSidebarCollapse()">
        <div class="nav-icon" style="background:var(--blue)">◀</div><div class="nav-text">折叠</div>
      </div>
    </div>
  </div>
  <div class="content" id="content">
    <div class="welcome" id="welcome">
      <div class="welcome-inner">
        <div class="wc-icon">📖</div>
        <h2>管理系统工程 · 复习资料</h2>
        <div class="wc-grid" id="wcGrid"></div>
      </div>
    </div>
  </div>
</div>
<button class="mobile-toggle" id="mobileToggle" onclick="toggleSidebar()">☰</button>
<script>
// ══ 单元配置：新增或调整单元时只需改动此数组 ══
const units = [
__UNITS__
];
let currentUnit = null;
let iframeCache = {};
// 站点基准目录：兼容 /new、/new/、/new/index.html 等入口形态，避免相对路径被解析到域名根
function siteBase(){
  if (window.location.protocol === 'file:') return '';
  var p = window.location.pathname;
  if (/index\.html$/.test(p)) p = p.replace(/index\.html$/, '');
  if (p.charAt(p.length - 1) !== '/') p += '/';
  return p;
}
function init(){
  renderNavigation();
  renderWelcomeCards();
  setupKeyboardNavigation();
  initSidebarState();
  const p = new URLSearchParams(window.location.search);
  const id = p.get('unit');
  if(id) loadUnit(id);
}
function renderNavigation(){
  const navList = document.getElementById('navList');
  const home = navList.querySelector('.nav-home');
  navList.innerHTML = '';
  if(home) navList.appendChild(home);
  let lastGroup = null;
  units.forEach(function(u){
    if(u.group && u.group !== lastGroup){
      const g = document.createElement('div');
      g.className = 'nav-group'; g.textContent = u.group;
      navList.appendChild(g); lastGroup = u.group;
    }
    const item = document.createElement('div');
    item.className = 'nav-item';
    item.dataset.id = u.id; item.dataset.title = u.title;
    item.onclick = function(){ loadUnit(u.id); };
    item.innerHTML = '<div class="nav-icon">' + u.icon + '</div><div class="nav-text">' + u.title + '</div>';
    navList.appendChild(item);
  });
}
function renderWelcomeCards(){
  const grid = document.getElementById('wcGrid');
  grid.innerHTML = units.map(function(u){
    return '<div class="wc-card" onclick="loadUnit(\'' + u.id + '\')"><div class="n">' + (u.group || '单元') + '</div><div class="t">' + u.title + '</div><div class="d">' + (u.desc || '') + '</div></div>';
  }).join('');
}
function loadUnit(id){
  const u = units.find(function(x){ return String(x.id) === String(id); });
  if(!u) return;
  currentUnit = u.id;
  document.querySelectorAll('.nav-item').forEach(function(it){ it.classList.toggle('active', String(it.dataset.id) === String(u.id)); });
  const url = new URL(window.location); url.searchParams.set('unit', u.id);
  window.history.pushState({}, '', url);
  document.getElementById('welcome').style.display = 'none';
  if(iframeCache[u.id]) showIframe(u.id); else createIframe(u);
  if(window.innerWidth <= 768) document.getElementById('sidebar').classList.remove('open');
}
function createIframe(u){
  document.querySelectorAll('.iframe-container').forEach(function(c){ c.classList.remove('active'); });
  const c = document.createElement('div'); c.className = 'iframe-container'; c.id = 'iframe-' + u.id;
  const f = document.createElement('iframe'); f.src = siteBase() + u.file; f.title = u.title;
  f.onload = function(){ c.classList.add('active'); iframeCache[u.id] = c; };
  c.appendChild(f);
  document.getElementById('content').appendChild(c);
}
function showIframe(id){
  document.querySelectorAll('.iframe-container').forEach(function(c){ c.classList.remove('active'); });
  if(iframeCache[id]) iframeCache[id].classList.add('active');
}
function showWelcome(){
  currentUnit = null;
  document.getElementById('welcome').style.display = 'flex';
  document.querySelectorAll('.nav-item').forEach(function(it){ it.classList.remove('active'); });
  document.querySelectorAll('.iframe-container').forEach(function(c){ c.classList.remove('active'); });
  const url = new URL(window.location); url.searchParams.delete('unit');
  window.history.pushState({}, '', url);
}
function setupKeyboardNavigation(){
  document.addEventListener('keydown', function(e){
    if(e.target && /INPUT|TEXTAREA/.test(e.target.tagName)) return;
    if(e.key === 'Escape'){ showWelcome(); return; }
    if(currentUnit === null || currentUnit === undefined) return;
    const i = units.findIndex(function(x){ return String(x.id) === String(currentUnit); });
    if(e.key === 'ArrowLeft' && i > 0) loadUnit(units[i-1].id);
    if(e.key === 'ArrowRight' && i >= 0 && i < units.length - 1) loadUnit(units[i+1].id);
  });
}
function toggleSidebar(){ document.getElementById('sidebar').classList.toggle('open'); }
function toggleSidebarCollapse(){
  const sb = document.getElementById('sidebar');
  const btn = document.querySelector('.sidebar-footer .nav-item');
  const on = sb.classList.toggle('collapsed');
  btn.querySelector('.nav-icon').textContent = on ? '▶' : '◀';
  btn.querySelector('.nav-text').textContent = on ? '展开' : '折叠';
  btn.dataset.title = on ? '展开导航栏' : '折叠导航栏';
  localStorage.setItem('mseSidebarCollapsed', on);
}
function initSidebarState(){
  const on = localStorage.getItem('mseSidebarCollapsed') === 'true';
  if(on){
    const btn = document.querySelector('.sidebar-footer .nav-item');
    document.getElementById('sidebar').classList.add('collapsed');
    btn.querySelector('.nav-icon').textContent = '▶';
    btn.querySelector('.nav-text').textContent = '展开';
    btn.dataset.title = '展开导航栏';
  }
}
init();
</script>
</body>
</html>
'''

def main():
    from content_a import UNITS as A
    from content_b import UNITS as B
    from content_c import UNITS as C
    from content_d import UNITS as D
    units = A + B + C + D
    UNIT_DIR.mkdir(parents=True, exist_ok=True)
    MD_DIR.mkdir(parents=True, exist_ok=True)
    # 校验所有原始资料路径确实存在，避免生成出失效链接
    missing = []
    for uid, items in list(UNIT_PDFS.items()) + list(UNIT_DOWNLOADS.items()):
        for name, path, note in items:
            if not (UNIT_DIR / path).resolve().exists():
                missing.append('unit %s: %s -> %s' % (uid, name, path))
    if missing:
        print('⚠ 原始资料路径缺失:\n  ' + '\n  '.join(missing))
    else:
        print('原始资料路径校验：全部存在（%d 个 PDF + %d 个附属文件）' % (
            sum(len(v) for v in UNIT_PDFS.values()),
            sum(len(v) for v in UNIT_DOWNLOADS.values())))
    for u in units:
        page = build_unit_page(u)
        (ROOT / u['file']).write_text(page, encoding='utf-8')
        (MD_DIR / (Path(u['file']).stem + '.md')).write_text(build_md(u), encoding='utf-8')
        n_tabs = page.count('class="nav-tab')
        n_sections = page.count('class="section')
        print('unit %-28s tabs=%d sections=%d bytes=%d' % (Path(u['file']).name, n_tabs, n_sections, len(page.encode('utf-8'))))
    lines = []
    for u in units:
        lines.append("  { id: %d, title: '%s', file: '%s', icon: '%s', group: '%s', desc: '%s' }," % (
            u['id'], u['title'], u['file'], u['icon'], u.get('group', ''), u.get('desc', '')))
    exam_nums = set()
    exam_dir = ROOT / 'exam'
    if exam_dir.is_dir():
        for p in exam_dir.glob('*.pdf'):
            if '无答案' in p.name:
                continue
            m = re.search(r'模拟(?:试卷|试题)\s*(\d+)', p.name)
            if m:
                exam_nums.add(int(m.group(1)))
    lines.append("  { id: 'exam', title: '模拟试题', file: 'unit/exam.html', icon: '📝', group: '模拟试题', desc: '%d 套试卷' }," % len(exam_nums))
    idx = INDEX.replace('__UNITS__', '\n'.join(lines))
    (ROOT / 'index.html').write_text(idx, encoding='utf-8')
    print('index.html bytes=%d' % len(idx.encode('utf-8')))
    print('TOTAL units=%d' % len(units))

if __name__ == '__main__':
    main()
