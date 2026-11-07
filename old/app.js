(() => {
  const C = window.COURSE;
  const $ = id => document.getElementById(id);
  const esc = value => String(value ?? '').replace(/[&<>"']/g, c => ({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c]));
  const read = (key, fallback) => { try { return JSON.parse(localStorage.getItem('mse-'+key)) ?? fallback; } catch { return fallback; } };
  const write = (key, value) => { try { localStorage.setItem('mse-'+key, JSON.stringify(value)); } catch {} };
  const getView = () => {
    const [id, module] = location.hash.slice(1).split('/');
    const saved = read('view', ['ch1','overview']);
    return [C.chapters.some(x=>x.id===id)?id:saved[0], C.modules.some(x=>x.id===module)?module:saved[1]];
  };
  let [chapterId, moduleId] = getView();
  const expandedChapters = new Set([chapterId]);
  let filter = '';
  let quizType = 'all';
  let showWrong = false;
  let toastTimer;
  const chapter = () => C.chapters.find(x=>x.id===chapterId) || C.chapters[0];
  const done = () => read('done', []);
  const wrong = () => read('wrong', []);
  const cite = (source, suffix='') => `<small class="source-note">来源：${esc(source)}${suffix?` · ${esc(suffix)}`:''}</small>`;
  const section = (eyebrow, title, lede, body) => `<div class="page-wrap"><div class="eyebrow">${esc(eyebrow)}</div><h1 class="page-title">${esc(title)}</h1><p class="page-lede">${esc(lede)}</p>${body}</div>`;
  const heading = (title, note='') => `<div class="section-heading"><h2>${esc(title)}</h2><p>${esc(note)}</p></div>`;
  const notice = (title, body) => `<div class="notice"><strong>${esc(title)}</strong>${esc(body)}</div>`;
  const showToast = message => { const el=$('toast'); el.textContent=message; el.classList.add('show'); clearTimeout(toastTimer); toastTimer=setTimeout(()=>el.classList.remove('show'),2200); };
  const changeView = (id, module) => {
    chapterId=id; moduleId=module; filter=''; showWrong=false;
    expandedChapters.add(id);
    write('view',[id,module]);
    location.hash=`${id}/${module}`;
    render();
    document.body.classList.remove('menu-open');
    window.scrollTo({top:0,behavior:'smooth'});
  };
  function renderNav() {
    const ch=chapter();
    $('module-nav').innerHTML=C.modules.map(m=>`<button type="button" data-module="${m.id}" class="${m.id===moduleId?'active':''}" ${m.id===moduleId?'aria-current="page"':''}>${esc(m.label)}</button>`).join('');
    const complete=done();
    $('chapter-nav').innerHTML=C.chapters.map(x=>{
      const open=expandedChapters.has(x.id);
      return `<section class="chapter-group ${x.id===chapterId?'selected':''} ${open?'is-expanded':''}"><div class="chapter-group-head"><button type="button" class="chapter-group-title" data-chapter="${x.id}" aria-current="${x.id===chapterId?'page':'false'}"><span class="chapter-number">${complete.includes(x.id)?'✓':String(x.n).padStart(2,'0')}</span><span>第${x.n}章 · ${esc(x.short)}</span></button><button type="button" class="chapter-expand" data-expand="${x.id}" aria-label="${open?'收起':'展开'}第${x.n}章模块" aria-expanded="${open}" aria-controls="modules-${x.id}">${open?'−':'+'}</button></div><div id="modules-${x.id}" class="chapter-module-list" ${open?'':'inert'}>${C.modules.map(m=>`<button type="button" class="chapter-module-link ${x.id===chapterId&&m.id===moduleId?'active':''}" data-module="${m.id}" data-chapter="${x.id}"><span>${esc(m.label)}</span><span aria-hidden="true">↗</span></button>`).join('')}</div></section>`;
    }).join('');
    $('progress-label').textContent=`${complete.length} / ${C.chapters.length}`;
    $('progress-bar').style.width=`${100*complete.length/C.chapters.length}%`;
  }
  function overview() {
    const ch=chapter();
    const route=C.chapters.map(x=>`<div class="route-step"><strong>${esc(x.title)}</strong><small>${esc(x.source)}</small></div>`).join('');
    const cards=C.chapters.map(x=>`<article class="card chapter-card"><span class="chapter-kicker">LECTURE ${String(x.n).padStart(2,'0')}</span><h3>${esc(x.title)}</h3><p>${esc(x.intro)}</p><button type="button" data-chapter="${x.id}" data-module="chapters">进入讲解 →</button></article>`).join('');
    const map=C.chapters.map(x=>`<details><summary>第${x.n}章 · ${esc(x.title)}</summary><div class="mind-children">${x.model.map(t=>`<span class="mind-chip">${esc(t)}</span>`).join('')}</div></details>`).join('');
    const modules=C.modules.map((m,i)=>`<button type="button" class="chapter-module-card" data-chapter="${ch.id}" data-module="${m.id}"><span>${String(i+1).padStart(2,'0')}</span><strong>${esc(m.label)}</strong><small>进入本章 →</small></button>`).join('');
    return section('COURSE MAP','课程总览与学习地图','先建立全课程脉络，再按章学习、回忆和练习。',
      `<section class="hero"><div class="eyebrow">MANAGEMENT SYSTEMS ENGINEERING</div><h1>用系统的眼光<br>理解复杂管理问题</h1><p>从问题界定与系统思想出发，经系统分析、结构建模，走向反馈仿真。所有学习陈述按现有课件与案例资料整理。</p><div class="hero-meta"><span class="pill">6 讲主课件</span><span class="pill">19 份资料</span><span class="pill">9 个学习板块 / 章</span></div></section>`+
      heading(`本章学习入口 · 第${ch.n}章 ${ch.title}`,'每个板块独立导航')+`<div class="chapter-module-cards">${modules}</div>`+
      heading('课程路线','从概念到方法，再到模型')+`<div class="route-list">${route}</div>`+
      heading('知识地图','展开查看关键步骤')+`<div class="mind-tree">${map}</div>`+
      heading('六讲导读')+`<div class="grid three">${cards}</div>`+
      heading('资料与复核')+notice('重要边界','扫描教材 267 页和原油价格论文 5 页没有可提取文字；多张课件图、矩阵和公式仍待人工复核。详细状态见下方报告。')+`<p class="report-links"><a href="转换报告.md">转换报告</a> · <a href="资料覆盖对照表.md">资料覆盖对照表</a> · <a href="README.md">使用说明</a></p>`);
  }
  function chapters() {
    const ch=chapter();
    const points=ch.core.map(([text,pages],i)=>`<li><p>${esc(text)}</p>${cite(ch.source,pages)}</li>`).join('');
    const model=ch.model.map((x,i)=>`<span>${String(i+1).padStart(2,'0')} · ${esc(x)}</span>`).join('');
    const notes=ch.focus.map(x=>`<li>${esc(x)}</li>`).join('');
    return section('LEARN BY CHAPTER',`第${ch.n}章 · ${ch.title}`,ch.intro,
      `<article class="chapter-article" open><div class="article-body"><div class="toolbar"><label class="progress-check"><input type="checkbox" data-progress="${ch.id}" ${done().includes(ch.id)?'checked':''}> 标记本章已学</label><span class="tag">${esc(ch.source)}</span></div><h3>本章问题</h3><p>${esc(ch.intro)}</p><h3>核心知识</h3><ol>${points}</ol><h3>分析框架</h3><div class="framework"><strong>按课程材料整理</strong><div class="framework-grid">${model}</div></div><h3>应用方法</h3><p>${esc(ch.application)}</p><h3>核对提醒</h3><ul>${notes}</ul><h3>本章小结</h3><p>${esc(ch.core.map(x=>x[0].split('。')[0]).slice(0,3).join('；'))}。</p><div class="notice neutral"><strong>自测</strong>${esc(ch.qa[0][0])}</div></div></article>`);
  }
  function dictionary() {
    const ch=chapter(); const items=C.terms.filter(x=>x.chapter===ch.n && [x.term,x.definition,x.contrast].join(' ').toLowerCase().includes(filter.toLowerCase()));
    return section('REFERENCE',`第${ch.n}章 · 概念速查`,'按当前章节筛选，输入中文关键词可即时定位。',
      `<div class="toolbar"><label for="dict-filter">本章搜索</label><input id="dict-filter" type="search" placeholder="搜索术语、定义、易混点" value="${esc(filter)}"><span class="tag">${items.length} 个词条</span></div><div class="dictionary-list">${items.map(x=>`<article class="card term-card"><div class="term-head"><h3>${esc(x.term)}</h3><span class="term-letter">第${x.chapter}章</span></div><dl><dt>定义</dt><dd>${esc(x.definition)}</dd><dt>来源</dt><dd>${esc(x.source)}</dd><dt>特征 / 用法</dt><dd>${esc(x.definition.split('，')[0])}</dd><dt>易混点</dt><dd>${esc(x.contrast)}</dd><dt>章节关联</dt><dd>第${x.chapter}章 ${esc(ch.short)}</dd></dl></article>`).join('')||'<div class="empty-state">没有匹配词条。</div>'}</div>`);
  }
  function memory() {
    const ch=chapter();
    return section('RECALL',`第${ch.n}章 · 背诵指南`,'重点等级和记忆句是编辑性复习建议，不代表教师公布的考纲。',
      `<div class="flashcard-grid">${ch.core.slice(0,3).map(([text,pages],i)=>`<button type="button" class="flashcard" aria-pressed="false" aria-label="翻转闪卡：${esc(ch.model[i]||ch.short)}"><span class="flash-inner"><span class="flash-face"><strong>${esc(ch.model[i]||ch.short)}</strong><small>点击或按 Enter / 空格翻面</small></span><span class="flash-face flash-back"><strong>${esc(ch.model[i]||ch.short)}</strong><span>${esc(text)}</span><small>${esc(ch.source)} ${esc(pages)}</small></span></span></button>`).join('')}</div>`+
      heading('必记框架','编辑性分级')+`<div class="grid three"><article class="card"><span class="priority">① 核心概念</span><h3>定义与边界</h3><p>${esc(ch.core[0][0])}</p></article><article class="card"><span class="priority p2">② 方法步骤</span><h3>按序复述</h3><p>${esc(ch.model.join(' → '))}</p></article><article class="card"><span class="priority p3">③ 应用与核对</span><h3>解释条件</h3><p>${esc(ch.focus[0])}</p></article></div>`+
      heading('一页纸速记')+`<div class="card quick-memory-card"><p>${esc(ch.remember)}</p>${cite(ch.source)}</div>`);
  }
  function qa() {
    const ch=chapter();
    return section('EXAM PRACTICE',`第${ch.n}章 · 重点问答`,'参考答案依据课程材料整理；分点为学习提示。',
      `<div class="notice neutral"><strong>作答顺序</strong>先定义对象，再说明模型、机制与适用条件，最后给有条件的结论。</div>${ch.qa.map(([q,a,pages])=>`<details class="card qa-card"><summary>${esc(q)}</summary><div class="qa-answer"><p><strong>参考答案</strong></p><p>${esc(a)}</p><p><strong>复述提示：</strong>定义 → 关键步骤 → 应用或边界。</p>${cite(ch.source,pages)}</div></details>`).join('')}`);
  }
  function quizCard(q) {
    const objective=Array.isArray(q.answer); const prior=read('graded',{})[q.id];
    const controls=objective?`<div class="quiz-options">${q.options.map((o,i)=>`<label class="quiz-option"><input type="${q.type==='multi'?'checkbox':'radio'}" name="${q.id}" value="${esc(o)}"><span>${String.fromCharCode(65+i)}. ${esc(o)}</span></label>`).join('')}</div>`:'<textarea rows="3" class="answer-input" placeholder="先写下自己的回答，再展开参考要点。"></textarea>';
    return `<article class="card quiz-question" id="quiz-${q.id}" data-question="${q.id}"><div class="term-foot"><span>${esc(q.type==='single'?'单选':q.type==='multi'?'多选':q.type==='judge'?'判断':'简答')} · ${esc(q.difficulty)}</span><span>第${q.chapter}章</span></div><h3>${esc(q.prompt)}</h3>${controls}<div class="quiz-actions">${objective?`<button type="button" class="primary-button" data-grade="${q.id}">提交判分</button>`:`<button type="button" class="secondary-button" data-answer="${q.id}">查看参考答案</button><button type="button" class="quiet-button" data-save-wrong="${q.id}">加入复习</button>`}</div><div class="feedback-slot">${prior?`<div class="quiz-feedback ${prior.correct?'correct':'incorrect'}">上次${prior.correct?'答对':'答错'} · ${esc(q.explain)}</div>`:''}</div><div class="answer-slot" hidden><div class="quiz-feedback neutral"><strong>参考答案：</strong>${esc(Array.isArray(q.answer)?q.answer.join('；'):q.answer)}<br>${esc(q.explain)}<br>${esc(q.source)}</div></div>${cite(q.source)}</article>`;
  }
  function quiz() {
    const ch=chapter(); const all=C.quiz.filter(q=>q.chapter===ch.n); const items=showWrong?all.filter(q=>wrong().includes(q.id)):all.filter(q=>quizType==='all'||q.type===quizType);
    const types=[['all','全部'],['single','单选'],['multi','多选'],['judge','判断'],['short','简答']];
    return section('PRACTICE',`第${ch.n}章 · 练习题库`,'客观题即时判分；简答题显示依据与解析，供自评。',
      `<div class="toolbar"><button type="button" class="filter-button ${!showWrong?'active':''}" data-pane="bank">本章题库 · ${all.length}</button><button type="button" class="filter-button ${showWrong?'active':''}" data-pane="wrong">本章错题 · ${all.filter(q=>wrong().includes(q.id)).length}</button></div>${showWrong?'':`<div class="toolbar">${types.map(([id,label])=>`<button type="button" class="filter-button ${quizType===id?'active':''}" data-type="${id}">${label}</button>`).join('')}</div>`}${items.map(quizCard).join('')||'<div class="empty-state">当前没有题目。</div>'}`);
  }
  function focus() {
    const ch=chapter();
    return section('FOCUS AREAS',`第${ch.n}章 · 重难点`,'对比概念、检查计算和明确资料边界。',
      `<div class="grid two">${ch.focus.map((x,i)=>`<article class="card"><span class="priority ${i?'p2':''}">${i?'待核对 / 边界':'核心比较'}</span><h3>${i?'复核提醒':'理解要点'}</h3><p>${esc(x)}</p>${cite(ch.source)}</article>`).join('')}</div>`+heading('综合题拆解')+`<div class="card"><ol><li>先定义系统目标与边界。</li><li>按本章框架识别要素、关系、方案或反馈。</li><li>写明分析依据与条件，必要时回查原 PDF 页码。</li><li>得出有条件的判断，并说明未核实信息。</li></ol></div>`);
  }
  function cases() {
    const ch=chapter(), items=C.cases.filter(x=>x.chapter===ch.n);
    return section('CASE LIBRARY',`第${ch.n}章 · 案例库`,'案例摘要只记录资料可支持的内容；课堂讨论题不提供虚构标准结论。',
      `<div class="grid two">${items.map(x=>`<article class="card case-card"><span class="case-meta">${esc(x.status)}</span><h3>${esc(x.title)}</h3><p>${esc(x.summary)}</p><div><strong>分析框架</strong><div class="tag-row">${x.steps.map(s=>`<span class="tag">${esc(s)}</span>`).join('')}</div></div>${cite(x.source)}</article>`).join('')}</div>`);
  }
  function sprint() {
    const ch=chapter(), items=C.quiz.filter(x=>x.chapter===ch.n);
    return section('FINAL REVIEW',`第${ch.n}章 · 考前冲刺`,'本章内容可打印；复习优先级为编辑性建议。',
      `<section class="hero sprint-hero"><div class="eyebrow">LAST REVIEW · CH ${String(ch.n).padStart(2,'0')}</div><h1>${esc(ch.short)}<br>一页速记</h1><p>${esc(ch.remember)}</p><div class="hero-meta"><span class="pill">${esc(ch.source)}</span><span class="pill">${items.length} 道自测题</span></div></section>`+
      heading('本章知识主线')+`<div class="card"><ol class="quick-sheet">${ch.core.map(([x,p])=>`<li>${esc(x)} ${cite(ch.source,p)}</li>`).join('')}</ol></div>`+
      heading('考前核对')+`<div class="grid two">${ch.focus.map(x=>`<div class="card"><p>${esc(x)}</p></div>`).join('')}</div>`+
      heading('三题自测')+`<div class="card"><ol>${items.map(x=>`<li>${esc(x.prompt)}</li>`).join('')}</ol><button type="button" class="primary-button" data-module="quiz" data-chapter="${ch.id}">进入在线练习 →</button></div>`);
  }
  const views={overview,chapters,dictionary,memory,qa,quiz,focus,cases,sprint};
  function applySettings() {
    document.body.classList.toggle('dark',read('dark',false));
    const scale=read('scale',1);
    $('content').style.zoom=String(scale);
    $('font-size-label').textContent=`${Math.round(scale*100)}%`;
  }
  function render() {
    renderNav(); $('content').innerHTML=(views[moduleId]||overview)(); buildToc(); applySettings();
    document.title=`第${chapter().n}章 ${chapter().short} · ${C.modules.find(x=>x.id===moduleId)?.label} · ${C.title}`;
  }
  function grade(id) {
    const q=C.quiz.find(x=>x.id===id); if(!q)return;
    const selected=[...document.querySelectorAll(`[name="${id}"]:checked`)].map(x=>x.value).sort();
    if(!selected.length){showToast('请先选择答案');return;}
    const expected=[...q.answer].sort(); const correct=JSON.stringify(selected)===JSON.stringify(expected);
    const state=read('graded',{});state[id]={correct};write('graded',state);
    if(!correct){const ids=wrong();write('wrong',[...new Set([...ids,id])]);}
    const slot=document.querySelector(`#quiz-${id} .feedback-slot`);
    slot.innerHTML=`<div class="quiz-feedback ${correct?'correct':'incorrect'}"><strong>${correct?'回答正确':'再复习一下'}</strong> · ${esc(q.explain)}<br>参考答案：${esc(q.answer.join('；'))}</div>`;
  }
  function searchItems(query) {
    const needle=query.trim().toLowerCase();if(!needle)return [];
    const found=[];
    C.chapters.forEach(x=>{if([x.title,x.intro,...x.core.map(y=>y[0]),...x.qa.map(y=>y[0])].join(' ').toLowerCase().includes(needle))found.push({title:x.title,detail:`第${x.n}章 · 章节讲解`,chapter:x.id,module:'chapters'});});
    C.terms.forEach(x=>{if([x.term,x.definition,x.contrast].join(' ').toLowerCase().includes(needle))found.push({title:x.term,detail:`第${x.chapter}章 · 概念速查`,chapter:`ch${x.chapter}`,module:'dictionary'});});
    C.cases.forEach(x=>{if([x.title,x.summary,...x.steps].join(' ').toLowerCase().includes(needle))found.push({title:x.title,detail:`第${x.chapter}章 · 案例库`,chapter:`ch${x.chapter}`,module:'cases'});});
    C.quiz.forEach(x=>{if([x.prompt,x.explain].join(' ').toLowerCase().includes(needle))found.push({title:x.prompt,detail:`第${x.chapter}章 · 练习题库`,chapter:`ch${x.chapter}`,module:'quiz'});});
    return found.slice(0,12);
  }
  document.addEventListener('click',e=>{
    const nav=e.target.closest('[data-module]');
    if(nav){changeView(nav.dataset.chapter||chapterId,nav.dataset.module);return;}
    const chapterButton=e.target.closest('[data-chapter]');
    if(chapterButton){changeView(chapterButton.dataset.chapter,'overview');return;}
    const expand=e.target.closest('[data-expand]');if(expand){
      const id=expand.dataset.expand, open=!expandedChapters.has(id);
      if(open)expandedChapters.add(id);else expandedChapters.delete(id);
      const group=expand.closest('.chapter-group'), list=group.querySelector('.chapter-module-list');
      group.classList.toggle('is-expanded',open); list.inert=!open;
      expand.setAttribute('aria-expanded',String(open));
      const n=C.chapters.find(x=>x.id===id).n;
      expand.setAttribute('aria-label',`${open?'收起':'展开'}第${n}章模块`);
      expand.textContent=open?'−':'+'; return;
    }
    const gradeButton=e.target.closest('[data-grade]');if(gradeButton){grade(gradeButton.dataset.grade);return;}
    const answer=e.target.closest('[data-answer]');if(answer){const slot=document.querySelector(`#quiz-${answer.dataset.answer} .answer-slot`);slot.hidden=!slot.hidden;return;}
    const save=e.target.closest('[data-save-wrong]');if(save){write('wrong',[...new Set([...wrong(),save.dataset.saveWrong])]);showToast('已加入本机复习');return;}
    const type=e.target.closest('[data-type]');if(type){quizType=type.dataset.type;render();return;}
    const pane=e.target.closest('[data-pane]');if(pane){showWrong=pane.dataset.pane==='wrong';render();return;}
    const flash=e.target.closest('.flashcard');if(flash){flash.classList.toggle('flipped');flash.setAttribute('aria-pressed',String(flash.classList.contains('flipped')));return;}
    const result=e.target.closest('[data-search-chapter]');if(result){changeView(result.dataset.searchChapter,result.dataset.searchModule);$('search-results').hidden=true;$('global-search').value='';return;}
    if(!e.target.closest('.top-actions'))$('search-results').hidden=true;
  });
  document.addEventListener('change',e=>{
    if(e.target.matches('[data-progress]')){const current=done(),id=e.target.dataset.progress;write('done',e.target.checked?[...new Set([...current,id])]:current.filter(x=>x!==id));renderNav();}
  });
  document.addEventListener('input',e=>{
    if(e.target.id==='dict-filter'){filter=e.target.value;const pos=e.target.selectionStart;dictionaryRerender();$('dict-filter').focus();$('dict-filter').setSelectionRange(pos,pos);}
    if(e.target.id==='global-search'){const items=searchItems(e.target.value);$('search-results').hidden=!e.target.value.trim();$('search-results').innerHTML=items.map(x=>`<button type="button" class="search-result" data-search-chapter="${x.chapter}" data-search-module="${x.module}"><strong>${esc(x.title)}</strong><small>${esc(x.detail)}</small></button>`).join('')||'<div class="search-empty">没有匹配内容</div>';}
  });
  function buildToc() {
    const headings=[...$('content').querySelectorAll('.section-heading h2, .article-body h3')];
    $('page-toc-nav').replaceChildren();
    headings.forEach((heading,i)=>{
      heading.id=`section-${i+1}`;
      const link=document.createElement('a'); link.href=`#section-${i+1}`; link.textContent=heading.textContent;
      link.addEventListener('click',e=>{e.preventDefault();heading.scrollIntoView({behavior:'smooth',block:'start'});});
      $('page-toc-nav').append(link);
    });
    document.querySelector('.page-toc').hidden=!headings.length;
  }
  function dictionaryRerender(){if(moduleId==='dictionary'){$('content').innerHTML=dictionary();buildToc();applySettings();}}
  window.addEventListener('hashchange',()=>{[chapterId,moduleId]=getView();expandedChapters.add(chapterId);render();});
  $('theme-toggle').addEventListener('click',()=>{write('dark',!read('dark',false));applySettings();});
  $('print-button').addEventListener('click',()=>window.print());
  $('menu-toggle').addEventListener('click',()=>document.body.classList.toggle('menu-open'));
  $('sidebar-collapse').addEventListener('click',()=>{
    const collapsed=document.body.classList.toggle('sidebar-collapsed');
    $('sidebar-collapse').textContent=collapsed?'›':'‹';
    $('sidebar-collapse').setAttribute('aria-expanded',String(!collapsed));
    $('sidebar-collapse').setAttribute('aria-label',collapsed?'展开章节目录':'收起章节目录');
  });
  $('font-toggle').addEventListener('click',()=>{const panel=$('font-panel');panel.hidden=!panel.hidden;$('font-toggle').setAttribute('aria-expanded',String(!panel.hidden));});
  const changeScale=delta=>{write('scale',Math.max(.85,Math.min(1.3,Math.round((read('scale',1)+delta)*100)/100)));applySettings();};
  $('font-smaller').addEventListener('click',()=>changeScale(-.05));
  $('font-larger').addEventListener('click',()=>changeScale(.05));
  $('font-reset').addEventListener('click',()=>{write('scale',1);applySettings();});
  document.addEventListener('keydown',e=>{if(e.key==='Escape'){$('search-results').hidden=true;$('font-panel').hidden=true;document.body.classList.remove('menu-open');}});
  render();
})();
