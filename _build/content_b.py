# -*- coding: utf-8 -*-
"""第四讲 ~ 第六讲"""
UNITS = [
{
 'id': 4, 'file': 'unit/4.html', 'icon': '4', 'group': '课程讲义',
 'title': '第四讲 系统工程方法论', 'tag': 'Lecture 4',
 'subtitle': '霍尔三维结构 · 切克兰德软系统方法论 · 系统分析原理 · 麦肯锡七步成诗',
 'source': '第四讲-系统工程方法论.pdf（70 页）',
 'desc': '霍尔与切克兰德对比、系统分析六要素与三大案例、七步成诗',
 'tabs': [
 ('overview', '📋 知识框架', r'''
  <div class="sec-title">本讲目录（讲义第 2 页）</div>
  <div class="flow"><span>1 霍尔三维结构</span><i>→</i><span>2 切克兰德方法论</span><i>→</i><span>3 系统分析原理及其应用问题</span><i>→</i><span>4 麦肯锡系统分析方法</span></div>
  <div class="sec-title">知识地图</div>
  <div class="mindmap"><div class="mindmap-center">第四讲 · 系统工程方法论</div>
    <div class="mindmap-branches">
      <div class="branch"><div class="branch-head red">方法论总述</div><ul class="branch-body">
        <li>定义：解决系统工程实践问题应遵循的步骤、程序和方法</li>
        <li>层次一：方法论层次（三维结构、切克兰德）</li>
        <li>层次二：技术层次（模型化、分析、评价、仿真）</li>
        <li>笛卡儿方法论四步骤：怀疑一切 → 分解 → 排序 → 综合检验[[考点:descartes]]</li>
      </ul></div>
      <div class="branch"><div class="branch-head blue">霍尔 vs 切克兰德[[考点:checkland]]</div><ul class="branch-body">
        <li>霍尔 1969：时间维 / 逻辑维 / 知识维，七阶段七步骤[[考点:hall]]</li>
        <li>强调明确目标、核心最优化、定量分析求最优解</li>
        <li>切克兰德 70 年代中期：调查学习、比较、非最优化</li>
        <li>硬系统（良好结构） vs 软系统（不良结构）</li>
        <li>三点区别：领域 / 核心 / 基本方法</li>
      </ul></div>
      <div class="branch"><div class="branch-head gold">系统分析 SA</div><ul class="branch-body">
        <li>概念与要素（6 项）、四项前提[[考点:sa-principles]]</li>
        <li>基本过程：初步 SA / 规范分析 / 综合分析[[考点:sa-diagram]]</li>
        <li>5W1H、可行方案 → 非劣方案 → 排序方案[[考点:initial-sa]]</li>
        <li>五个特点与原则[[考点:sa-principles]]</li>
        <li>三案例：火电厂 / 阿拉斯加原油 / 某锻造厂</li>
      </ul></div>
      <div class="branch"><div class="branch-head green">麦肯锡七步成诗[[考点:mckinsey]]</div><ul class="branch-body">
        <li>陈述问题 → 分解问题 → 淘汰非关键 → 工作计划</li>
        <li>关键分析 → 综合论证 → 讲述来龙去脉</li>
        <li>逻辑树、80/20、金字塔结构、选择方案树形图</li>
        <li>贯穿案例：公共图书馆</li>
      </ul></div>
    </div>
  </div>
  <div class="alert alert-blue">方法论定义：系统工程方法论就是解决系统工程实践中的问题所应遵循的<strong>步骤、程序和方法</strong>；是系统工程思考问题和处理问题的一般方法，把分析对象作为整体系统来考虑，进行分析、设计、制造和使用时的基本思想方法和工作方法。</div>
 '''),
 ('concepts', '📖 核心概念', r'''
  <div class="sec-title">一、两个层次</div>
  <div class="concept-grid">
    <div class="concept-item"><div class="term">① 方法论层次的方法</div><div class="def">系统工程方法论：研究、分析、处理系统工程问题运用的<em>思想、程序和基本原则</em>（一般方法和总体框架）。如霍尔的三维结构模型、切克兰德方法论等。</div></div>
    <div class="concept-item"><div class="term">② 技术层次的方法</div><div class="def">系统工程优化技术：处理复杂系统工程问题常用的<em>具体方法</em>。如模型化方法、系统分析方法、系统评价方法、系统仿真方法等。</div></div>
    <div class="concept-item"><div class="term">方法论（一般定义）</div><div class="def">人们认识世界、改造世界的一般方法，是人们用什么样的方式、方法（程序—思想方法）来观察事物和处理问题。<em>世界观主要解决世界「是什么」，方法论主要解决「怎么办」</em>。</div></div>
    <div class="concept-item"><div class="term">笛卡儿《方法论》（1637）</div><div class="def">著名哲学论著，对西方人的思维方式、思想观念和科学研究方法有极大影响；「有人曾说：欧洲人在某种意义上都是笛卡儿主义者」。笛卡儿是法国著名哲学家、数学家、物理学家，西方近代哲学奠基人之一。</div></div>
  </div>
  <div class="sub-title">笛卡儿四步骤（第 4–5 页，保留原始编号）[[考点:descartes]]</div>
  <div class="steps">
    <div class="step">永远不接受任何我自己不清楚的真理……只要没有经过自己切身体会的问题，不管有什么权威的结论，都可以怀疑。这就是著名的<strong>「怀疑一切」</strong>理论。原文举例：亚里士多德曾下结论说女人比男人少两颗牙齿，但事实并非如此。</div>
    <div class="step">可以将要研究的复杂问题，尽量分解为多个比较简单的小问题，一个一个地分开解决。</div>
    <div class="step">将这些小问题从简单到复杂排列，先从容易解决的问题着手。</div>
    <div class="step">将所有问题解决后，再综合起来检验，看是否完全，是否将问题彻底解决了。</div>
  </div>
  <div class="sec-title">二、系统分析（SA）核心概念（第 15 页）[[考点:sa-principles]]</div>
  <div class="concept-grid">
    <div class="concept-item"><div class="term">系统分析 SA</div><div class="def">在对系统问题现状及目标充分挖掘的基础上，运用建模及预测、优化、仿真、评价等方法，对系统的有关方面进行<em>定性与定量相结合</em>的分析，为决策者选择<em>满意的系统方案</em>提供决策依据的分析研究过程。<em>SA 是 SE 的核心内容、分析过程和基本方法</em>。</div></div>
    <div class="concept-item"><div class="term">系统</div><div class="def">由两个以上相互联系的要素所构成，且具有特定<em>功能、结构、环境</em>的整体。</div></div>
    <div class="concept-item"><div class="term">系统工程 SE</div><div class="def">用来<em>开发、运行、革新</em>一个大规模复杂系统所需思想、程序、方法的总和（或总称）。</div></div>
    <div class="concept-item"><div class="term">SA 的六项要素（第 16 页）</div><div class="def"><em>问题</em>（对象系统、现实与目标之间的差距）；<em>目的及目标</em>（目的唯一、目标可多个）；<em>方案</em>（达到目的及目标的途径）；<em>模型</em>（结构、数学、仿真）；<em>评价</em>（费用和效益、评价标准）；<em>决策者</em>（受益者和拥有者）。</div></div>
  </div>
  <div class="sec-title">三、软硬系统概念（第 12–13 页）</div>
  <div class="concept-grid">
    <div class="concept-item"><div class="term">硬系统 / 良好结构系统</div><div class="def">偏重工程、机理明显的<em>物理型硬系统，可定量描述</em>；对应良好结构系统。</div></div>
    <div class="concept-item"><div class="term">软系统 / 不良结构系统</div><div class="def">偏重社会、机理尚不清楚的<em>生物型软系统，较难定量描述</em>；对应不良结构系统。软系统（或称无结构系统）指机理不清、很难用明确的数学模型描述的系统，<em>如管理系统、社会系统和经济系统</em>。</div></div>
  </div>
  <div class="alert alert-gold">易混点：<strong>方法论层次＝一般方法/总体框架，技术层次＝具体优化技术</strong>；原文把系统分析、系统评价、系统仿真都归入技术层次。另一易混：<strong>良好结构/不良结构</strong>是按可否定量描述划分的，与「简单/复杂系统」不是同一分类。</div>
 '''),
 ('methods', '⚖️ 霍尔与切克兰德', r'''
  <div class="sec-title">一、霍尔三维结构（第 6–10 页）[[考点:hall]]</div>
  <p class="lead">由美国学者霍尔等人于 <strong>1969 年</strong>提出的一种系统工程方法论，为解决大型复杂系统的规划、组织、管理问题提供了一种统一的思想方法，在世界各国得到广泛应用。</p>
  <div class="card"><div class="card-title">结构：七个阶段 + 七个步骤 + 三维</div>
    <p>将系统工程整个活动过程分为<strong>前后紧密衔接的七个阶段和七个步骤</strong>，同时考虑为完成这些阶段和步骤所需的各种专业知识和技能，形成由<strong>时间维、逻辑维、知识维</strong>组成的三维空间结构。</p>
    <table><tr><th>维</th><th>含义</th><th>原文内容</th></tr>
      <tr><td>时间维 T</td><td>工作阶段，按时间排列的工作顺序</td><td>规划阶段、拟定方案、系统研制、生产阶段、安装阶段、运行阶段、更新阶段</td></tr>
      <tr><td>逻辑维 L</td><td>思维过程，每一阶段工作中应遵循的逻辑步骤（解决问题的逻辑过程）</td><td>决策、实施、最优化、弄清问题、目标选择、系统综合、系统分析</td></tr>
      <tr><td>知识维 K</td><td>专业科学知识，完成各阶段各思维步骤所需专业知识</td><td>管理、法律、工程技术……</td></tr>
    </table>
  </div>
  <div class="sub-title">小结与四个突出特点（第 10 页）</div>
  <ul class="styled">
    <li>强调<strong>明确目标</strong>，核心内容是<strong>最优化</strong>；认为现实问题基本上都可归纳成<strong>结构良好的工程系统问题</strong>，应用<strong>定量分析</strong>手段求得<strong>最优解</strong>。</li>
    <li>研究方法上的<strong>整体性（三维）</strong>；技术应用的<strong>综合性（知识维）</strong>；组织管理上的<strong>科学性（时间维和逻辑维）</strong>；系统工程工作的<strong>问题导向性（逻辑维）</strong>。</li>
    <li>适用条件（第 12 页）：20 世纪 40～60 年代系统工程主要寻求各种「战术」问题的最优策略、或组织管理大型工程建设项目，<strong>最适合应用霍尔方法论</strong>。</li>
  </ul>
  <div class="sec-title">二、切克兰德（软系统）方法论（第 11–13 页）[[考点:checkland]]</div>
  <div class="flow"><span>问题及其环境的识别与表达</span><i>→</i><span>建立概念模型 / 根底定义</span><i>→</i><span>比较</span><i>→</i><span>寻求改善途径</span><i>→</i><span>选择</span><i>→</i><span>设计</span><i>→</i><span>实施</span><i>→</i><span>评估</span></div>
  <div class="card"><div class="card-title">提出背景与核心</div>
    <p><strong>背景：</strong>进入 70 年代以来，系统工程越来越多用于研究社会经济发展战略和组织管理问题，涉及的人、信息和社会等因素相当复杂，使<strong>对象系统软化</strong>，许多因素难以量化。由<strong>英国兰卡斯特大学的切克兰德于 20 世纪 70 年代中期</strong>提出，是<strong>对霍尔方法论的修正</strong>。</p>
    <p><strong>核心：</strong>切克兰德的「<strong>调查学习</strong>」软方法的核心<strong>不是寻求最优化，而是「调查、比较」或说是学习</strong>，从模型和现状比较中，寻求改善现存系统的途径。它为解决社会、经济、管理问题提供了新的系统工作模式。</p>
  </div>
  <div class="sec-title">三、两种方法论的比较（第 14 页，重点）[[考点:checkland]]</div>
  <div class="alert alert-blue" style="margin-bottom:14px">共同前提：两者<strong>均为系统工程方法论，都是问题导向，具有相应的逻辑过程即注重程序及阶段</strong>。</div>
  <table><tr><th>序号</th><th>对比项</th><th>霍尔三维结构</th><th>切克兰德方法论</th></tr>
    <tr><td>（1）</td><td>领域</td><td>主要以<strong>工程系统</strong>为研究对象</td><td>更适合对<strong>社会经济和经营管理等「软」系统</strong>问题的研究</td></tr>
    <tr><td>（2）</td><td>核心</td><td><strong>优化分析</strong></td><td><strong>比较学习</strong></td></tr>
    <tr><td>（3）</td><td>基本方法</td><td>更多关注<strong>定量分析</strong>方法</td><td>比较强调<strong>定性或定性与定量的有机结合</strong></td></tr>
  </table>
 '''),
 ('analysis', '🔬 系统分析原理与案例', r'''
  <div class="sec-title">一、SA 的四项前提（第 16 页，保留原始编号）</div>
  <div class="steps">
    <div class="step">系统分析是决策的基础，是决策的辅助技术。<strong>谁决策谁承担责任</strong>。</div>
    <div class="step">系统分析要有一般性和适应性。</div>
    <div class="step">系统分析人员与决策者保持良好沟通，做到及时调整，准确把握。</div>
    <div class="step">要讲效率。注意时间长了情况就有变化，要经常汇报进展情况。（原文附注：「如果老总忘记了看报告，那你下次就会得到他的关照了。」）</div>
  </div>
  <div class="sec-title">二、SA 基本过程与程序图理解（第 17–18 页）[[考点:sa-diagram]]</div>
  <div class="flow"><span>认识问题</span><i>→</i><span>探寻目标</span><i>→</i><span>综合方案</span><i>→</i><span>模型化</span><i>→</i><span>仿真分析</span><i>→</i><span>系统评价</span><i>→</i><span>优化或决策（分析）</span></div>
  <p>带 Y/N 反馈回路，分为<strong>初步 SA / 规范分析 / 综合分析</strong>三段。原文明确两条：<strong>有些过程可以跳过</strong>；<strong>认识问题、综合方案、系统评价是必须的环节</strong>。</p>
  <div class="sub-title">程序图理解与应用的 5 点[[考点:initial-sa]]</div>
  <ol class="styled">
    <li>重视做好初步 SA。<strong>5W1H（What / Why / Who / Where / When / How）方法是做好这段工作的基本线索</strong>。</li>
    <li>在规范分析中一般需（或尽可应）建立<strong>结构模型、数学模型或仿真模型</strong>。</li>
    <li>每段结束后系统方案的变化轨迹：<strong>可行方案 → 非劣方案 → 经排序的非劣方案（选择性方案）</strong>。</li>
    <li><strong>环境分析贯穿 SA 全过程</strong>，在 SA 中是十分重要和必不可少的。</li>
    <li>在管理应用 SA 过程中，并不一定要（或能）遍历并完成每一个具体过程（原文设问「哪些必不可少？」——答案见第 17 页）。</li>
  </ol>
  <div class="sub-title">SA 的特点及原则（第 19 页，5 条）[[考点:sa-principles]]</div>
  <div class="card"><p>（1）问题导向；（2）以整体为目标（全面、重点）；（3）多方案模型分析和选「优」；（4）定量分析与定性分析相结合；（5）多次反复进行（多次反馈）。</p>
    <p style="margin-bottom:0">第 31 页补充要点：对系统分析的技术方法（所有）具有指导作用；充分发挥系统分析小组的作用（<strong>3 人</strong>）；问题应尽可能具体且贴近实际；注意对多目标和多方案的挖掘，并以此来检验问题；<strong>首先注重 SA 原理框架的应用</strong>。</p></div>
  <div class="sub-title">系统评价的概念与 5W1H 框架[[考点:evaluation-framework]]</div>
  <p>系统评价是对系统方案满足系统目标程度的综合分析及判定。5W1H 包括评价对象、主体、目的、时期、地点和方法。</p>
  <div class="sub-title">系统评价的四条原则[[考点:evaluation-principles]]</div>
  <p>保证评价的客观性与方案的可比性，使评价指标成系统，并符合国家及行业政策。</p>
  <div class="sec-title">三、案例 1 · 火电厂环境工程系统分析（第 20–21 页）</div>
  <p class="lead">目的：模拟烟囱排放的烟尘和 SO₂，据此提出最佳治理方案。图示要素：烟囱、锅炉、除尘器、煤。现状数据：<strong>烟尘超标 4.84 倍，SO₂ 超标 10.84 倍</strong>。</p>
  <table><tr><th>方案</th><th>内容与数据</th><th>评价</th></tr>
    <tr><td>①</td><td>修建高烟囱 120 m（目前 45 m），投资估算 22 万</td><td><strong>不可行</strong>（附近是机场）</td></tr>
    <tr><td>②</td><td>现用多管旋风加文丘里除尘器，效率 93.8%；改用电除尘器效率提高到 99%，投资 70 万；对 SO₂ 可用预洗或炉中添加石灰等方法</td><td>可行</td></tr>
    <tr><td>③</td><td>更换锅炉，投资 200 万，能降低大约 2/3 飞灰，对 SO₂ 没有减少；若燃烧效率降低 2% 计算，年经济损失 11.76 万元</td><td>不理想的可行方案</td></tr>
    <tr><td>④</td><td>改用外地优质煤（目前用本地区褐煤），煤尘与 SO₂ 排放量估算分别为 85.53 kg/h 和 129.7 kg/h，均小于标准量；还可节约燃料费 191.7 万元/年</td><td><strong>四个方案中比较理想的治理污染方案</strong></td></tr>
  </table>
  <div class="sec-title">四、案例 2 · 阿拉斯加原油运输（第 22–27 页）</div>
  <div class="card"><div class="card-title">背景与问题</div>
    <p>州面积 1,717,854 km²，占全国面积 20%，是美国面积最大的州；拥有全美 20 座最高山脉中的 17 座，6194 米的麦金利峰是北美最高峰；最大的马拉斯皮纳冰川流域面积 5703 km²；东南部与中南部为温带气候（全年约 0℃–15℃），内陆为大陆型气候（夏季极昼可达 26℃、冬季极夜可达 −15℃），西部与西南部受洋流影响寒冷风大，北极圈内为极地气候全年零下。</p>
    <p><strong>研究的问题（对象系统）：</strong>北坡普拉德霍湾油田位于北极圈内，最低气温达 −50℃，海湾常年冰封、陆地常年冰冻，<strong>如何将油田开采的原油向美国本土运输？</strong></p></div>
  <table><tr><th>方案</th><th>需考虑的要素（原文）</th></tr>
    <tr><td>方案 1 海路运油船运输</td><td>破冰：费用、安全</td></tr>
    <tr><td>方案 2 管道运输</td><td>起终点油库：建设、十日储备；优点：成熟管道输油技术；加热设施：管理、燃料供给；原油低温流动性；地上管道建设：费用</td></tr>
    <tr><td>方案 3</td><td>原油混合浓缩海水管道运输</td></tr>
    <tr><td>方案 4</td><td>天然气转换为甲醇加到原油中再管道运输</td></tr>
  </table>
  <div class="sec-title">五、案例 3 · 某锻造厂（第 28–30 页）</div>
  <div class="steps">
    <div class="step"><strong>背景：</strong>以生产解放、东风 140、东风 130 等汽车后半轴为主的小型企业，年生产能力 1.8 万根，年产值 130 万元；半轴生产工艺含锻造、热处理、机加工、喷漆等 23 道工序；设备陈旧，前几年更换改造效果不明显，厂领导委托 M 咨询公司。</div>
    <div class="step"><strong>限定问题：</strong>班产 120–190 根的有 9 道工序（主要是机加工设备）；班产 70–90 根的有 6 道工序（主要是淬火和矫直设备）；其余工序班产 30–45 根（都是锻造设备）。机加工和热处理能力大大超过锻造工序，前道工序成为<strong>「瓶颈」</strong>。真正问题：<strong>如何提高锻造设备能力？</strong></div>
    <div class="step"><strong>确定目标：</strong>通过对锻造设备的改造，使汽车半轴生产能力和年产值都<strong>提高 1 倍</strong>。</div>
    <div class="step"><strong>备选方案：</strong>新装一台平锻机；用轧筒代替原有夹板锤；用轧制机和碾压机代替原有夹板锤和空气锤；增加一台空气锤。</div>
    <div class="step"><strong>评价标准/约束：</strong>投资<strong>不能超过 20 万元</strong>；能与该厂技术水平相适应、便于维护；耗电量低；建设周期短、回收期快。</div>
    <div class="step"><strong>结论：</strong>第 1 方案技术先进但投资高、超过约束条件，予以淘汰；其余三个方案<strong>打分方式</strong>评比，<strong>第 4 方案（增加一台空气锤）</strong>被确定为最可行方案——成本低、投产周期短、耗电量低，技术上虽不够先进但符合小企业目前的要求。</div>
  </div>
 '''),
 ('mckinsey', '🏢 麦肯锡七步成诗', r'''
  <div class="sec-title">公司背景与「迷思」（第 32–33 页）</div>
  <div class="card"><p>由 <strong>James O'McKensey 于 1926 年</strong>创建，同时开创现代管理咨询新纪元；在全球 44 个国家和地区开设 84 间分公司或办事处；拥有 9000 多名咨询人员，分别来自 78 个国家，均具有世界著名学府的高等学位。解决问题的基本方法——<strong>「七步成诗」</strong>。</p>
    <div class="alert alert-gold" style="margin-bottom:0"><strong>迷思：</strong>「解决问题的高手是天生的，而不是培养出来的……这是一种天生的创造能力……是教不出来的。」<br><strong>事实：</strong>「善于解决问题的能力通常是<strong>缜密而系统化思维的产物</strong>，任何一个有才之士都能获得这种能力。有序的思维工作方式并不会扼杀灵感及创造力，反而会助长灵感及创造力的产生。」</div></div>
  <div class="sec-title">七个步骤（第 34 页，保留原始编号）[[考点:mckinsey]]</div>
  <div class="steps">
    <div class="step"><strong>步骤 1 陈述问题</strong>——清晰陈述问题的特点：一个主导性的问题或坚定的假设；具体，不笼统；有内容的（而非事实的罗列或一种无可争议的主张）；可行动的；以决策者下一步所需的行动为重点。「首要之务是对问题的准确了解」。</div>
    <div class="step"><strong>步骤 2 分解问题（问题树）</strong>——为什么使用逻辑树：①把工作分成智力上可解决的几个部分、可按轻重缓急区分、责任能分派到各人；②保证问题完整地解决（所分部分各不相同且包括各个方面，<strong>即没有重叠没有遗漏</strong>）；③使项目小组共同了解解决问题的框架；④协助重点使用组织框架及理论。</div>
    <div class="step"><strong>步骤 3 去掉所有非关键问题（漏斗法）</strong>——经常反复推敲第一步（假设/理论及数据之间来回穿梭），使用 <strong>80/20</strong> 的思考方式；重点努力解决最重要的问题；不仅要常问「那又会怎样」，还要问「你忘了什么」。</div>
    <div class="step"><strong>步骤 4 制定详细的工作计划</strong>——表格六列：问题 / 假设 / 分析工作 / 来源 / 职责·时间安排 / 最终产品。</div>
    <div class="step"><strong>步骤 5 进行关键分析</strong>——以假设和最终产品为导向；不要只拘泥于数字，要问「我要回答什么问题？」；尽可能地简化分析；对准「够精确」的目标即可，不需完美；从专家那里得到数据；随着迹象增多准备重新修改假设；同项目小组共享良计；检验你的观点；勇于创新，寻找突破性观点。</div>
    <div class="step"><strong>步骤 6 综合调查结果，并建构论证</strong>——<strong>金字塔结构</strong>用「情况—复杂性—解决方法」；或用<strong>选择方案树形图</strong>。</div>
    <div class="step"><strong>步骤 7 讲述来龙去脉</strong>——准备故事图解：画出所持论点的完整结构，以每张图表上方的讯息文字串连成合乎逻辑又具说服力的故事。</div>
  </div>
  <div class="sec-title">问题的背景情况 6 项（第 38 页）</div>
  <table><tr><th>序号</th><th>项目</th><th>原文要点</th></tr>
    <tr><td>1</td><td>决策者</td><td>哪些是你的听众？</td></tr>
    <tr><td>2</td><td>影响决策者的主要因素</td><td>哪些是他们比较关心的问题？如何解决互相冲突的问题？</td></tr>
    <tr><td>3</td><td>解决问题的时间</td><td>多快需要找出解答？</td></tr>
    <tr><td>4</td><td>成功的标准</td><td>决策者如何判断是否成功？他/她所关心的是什么？</td></tr>
    <tr><td>5</td><td>主要衡量标准</td><td>哪些是衡量成功的主要变数？</td></tr>
    <tr><td>6</td><td>所需的准确度</td><td>需要何种准确度？</td></tr>
  </table>
  <div class="sec-title">贯穿案例 · 公共图书馆[[考点:mckinsey]]</div>
  <div class="card"><div class="card-title">陈述问题的实例（第 37 页）</div>
    <p>四个陈述：①「公共图书馆面临着大家抱怨它不能提供信息服务的问题」；②「图书馆是否应努力改善对会员的服务？」；③「能否采取不同的图书馆管理方法以改善对会员的服务？」；④「图书馆有哪些改善会员服务的可能？是通过延长时间，更好地选择书刊，还是在现有的预算内改善编辑目录使借阅更加容易？」</p>
    <p>四个评价标签：<strong>事实的陈述 / 无可争议 / 太空泛 / 具体，可行动的</strong>。</p></div>
  <div class="card"><div class="card-title">背景情况实例（第 39 页）</div>
    <p><strong>决策者：</strong>图书馆馆长、理事会、市长。<strong>影响因素：</strong>馆长 12 个月后需由市长续聘并由理事会批准、已任职 7 年；市长将在 9 个月后重新选举，面临需增加赋税但服务不足的压力。<strong>时间：</strong>必须在 6 个月内改善，故须在 2 月内解决问题。<strong>成功标准：</strong>改革同图书馆使命一致、6 个月内可实施、6 个月内成果可衡量、工作人员是主要实施者须支持改革。<strong>主要衡量标准：</strong>不超出预算、客户满意度调查结果改善、发给市长/报纸或馆长的表扬信。<strong>所需准确度：</strong>对所需变革种类的强有力指导比细节精确度更重要，但不能超出预算。</p></div>
  <div class="card"><div class="card-title">步骤 4 工作计划实例（第 49 页）</div>
    <table><tr><th>问题</th><th>假设</th><th>分析工作</th><th>来源</th><th>职责/时间</th></tr>
      <tr><td>为什么业绩下降？</td><td>新图书馆大楼重新安排了图书馆藏书的位置</td><td>搬家前后平面图例；分析使用情况、进出馆模式、走动距离、所用路途；分析顾客抱怨的根本原因</td><td>图书馆平面图、蓝图；发行量记录·进出馆人次；抱怨图书馆记录·图书馆的步行路程·重点客户群</td><td>张三 8/31；李四 9/6；王二 9/2</td></tr>
    </table>
    <p style="margin-bottom:0"><strong>工作计划最佳做法（第 50 页）：</strong>提早（不要等数据搜集完毕才开始）、经常（随分析修改补充）、具体（具体分析、寻找具体来源）、综合（同小组成员一起检测、尝试其他假设）、里程碑（有序工作，用 80/20 方法按时交付）。</p></div>
  <div class="card"><div class="card-title">步骤 6 论证实例（第 66 页）</div>
    <p><strong>情况：</strong>尽管图书馆在社区里的地位不错，但越来越多的人抱怨不能从图书馆得到所需的资料。<strong>复杂性：</strong>新楼同旧楼截然不同；放书的架子是固定的，不像旧楼可移动；新楼占用了资金，后两年没有改造资金。<strong>解决方法：</strong>将常用资料（旅游用书，神秘、推理方面书籍）放在图书馆前端；开始普遍宣导计划告诉使用者新馆平面布置；将今后 6 个月买新书的资金转用于购置各处的标志及使用指南。</p></div>
  <div class="card"><div class="card-title">工作计划与关键分析</div><ul class="styled">
    <li>逻辑树末梢以问句形式结束；推论式逻辑树与以假设为主的逻辑树、问题图是三种类型（第 44 页）。</li>
    <li>「切勿低估协作与团队合作对解决问题的价值」（第 46 页）。</li>
    <li>「将你的各种分析综合起来成为精简的故事，具有极大的价值意义」（第 69 页）。</li>
  </ul></div>
 '''),
 ('qa', '❓ 重点问答', r'''
  <div class="qa-item"><div class="qa-q" onclick="toggleAns(this)">霍尔三维结构与切克兰德方法论有何异同？[[考点:checkland]]</div><div class="qa-a"><strong>相同：</strong>均为系统工程方法论，都是问题导向，具有相应的逻辑过程即注重程序及阶段。<strong>不同三点：</strong>①领域——霍尔主要以工程系统为研究对象，切克兰德更适合社会经济和经营管理等「软」系统；②核心——优化分析 vs 比较学习；③基本方法——更多关注定量分析 vs 强调定性或定性与定量的有机结合。<strong>背景：</strong>70 年代对象系统软化、因素难以量化，切克兰德方法论是对霍尔方法论的修正，核心不是最优化而是「调查、比较」或学习。</div></div>
  <div class="qa-item"><div class="qa-q" onclick="toggleAns(this)">霍尔三维结构的三维分别是什么？其小结与四个特点是什么？[[考点:hall]]</div><div class="qa-a">时间维（工作阶段，七个阶段：规划、拟定方案、系统研制、生产、安装、运行、更新）；逻辑维（思维过程，七个步骤）；知识维（专业科学知识，如管理、法律、工程技术）。小结：强调明确目标、核心最优化、认为现实问题基本可归纳为结构良好的工程系统问题，用定量分析求最优解。四个特点：研究方法上的整体性（三维）、技术应用的综合性（知识维）、组织管理上的科学性（时间维和逻辑维）、系统工程工作的问题导向性（逻辑维）。</div></div>
  <div class="qa-item"><div class="qa-q" onclick="toggleAns(this)">系统分析的六要素、五个特点与必须环节是什么？[[考点:sa-principles]]</div><div class="qa-a"><strong>六要素：</strong>问题、目的及目标、方案、模型、评价、决策者。<strong>五特点：</strong>问题导向；以整体为目标；多方案模型分析和选「优」；定量与定性相结合；多次反复进行。<strong>必须环节：</strong>认识问题、综合方案、系统评价（第 17 页）；另外环境分析贯穿 SA 全过程、十分重要且必不可少；有些过程可以跳过。</div></div>
  <div class="qa-item"><div class="qa-q" onclick="toggleAns(this)">系统分析过程中方案状态如何演化？5W1H 用在哪一段？[[考点:initial-sa]]</div><div class="qa-a">每段结束后方案变化轨迹：<strong>可行方案 → 非劣方案 → 经排序的非劣方案（选择性方案）</strong>。5W1H（What/Why/Who/Where/When/How）是做好<strong>初步 SA</strong> 的基本线索；规范分析中一般需建立结构模型、数学模型或仿真模型。</div></div>
  <div class="qa-item"><div class="qa-q" onclick="toggleAns(this)">某锻造厂案例：真正的问题是什么？最终选了哪个方案，为什么？</div><div class="qa-a">机加工（9 道工序班产 120–190 根）和热处理（6 道工序 70–90 根）能力大大超过锻造（其余工序 30–45 根），前道锻造工序成为瓶颈，故真正问题是<strong>如何提高锻造设备能力</strong>，而非笼统地「改造设备」。目标为生产能力与年产值都提高 1 倍，约束为投资不超过 20 万元等四项。第 1 方案（新装平锻机）因投资超约束淘汰；其余三项打分评比，<strong>第 4 方案（增加一台空气锤）</strong>最可行——成本低、投产周期短、耗电量低，技术虽不先进但符合小企业目前要求。</div></div>
  <div class="qa-item"><div class="qa-q" onclick="toggleAns(this)">麦肯锡「七步成诗」是哪七步？逻辑树的作用是什么？[[考点:mckinsey]]</div><div class="qa-a"><strong>七步：</strong>①陈述问题；②分解问题（问题树）；③去掉所有非关键问题（漏斗法）；④制定详细的工作计划；⑤进行关键分析；⑥综合调查结果并建构论证；⑦讲述来龙去脉。<strong>逻辑树四点作用：</strong>把工作分成智力上可解决的几个部分（可区分轻重缓急、责任分派到人）；保证问题完整解决（没有重叠没有遗漏）；使小组共同了解框架；协助重点使用组织框架及理论。</div></div>
  <div class="qa-item"><div class="qa-q" onclick="toggleAns(this)">「解决问题的高手是天生的」这一迷思如何被反驳？</div><div class="qa-a">原文「事实」：善于解决问题的能力通常是<strong>缜密而系统化思维的产物</strong>，任何一个有才之士都能获得这种能力；<strong>有序的思维工作方式并不会扼杀灵感及创造力，反而会助长灵感及创造力的产生</strong>。</div></div>
 '''),
 ('practice', '✏️ 练习题', r'''
  <div class="sec-title">一、简答与辨析</div>
  <div class="pq-item"><div class="pq-q" onclick="toggleAns(this)"><div class="pq-num">1</div><div>填空题：霍尔三维结构由 ______、______、______ 组成，由美国学者霍尔等人于 ______ 年提出。[[考点:hall]]</div></div><div class="pq-a"><span class="ans-tag">参考答案</span>时间维、逻辑维、知识维；1969。</div></div>
  <div class="pq-item"><div class="pq-q" onclick="toggleAns(this)"><div class="pq-num">2</div><div>列举霍尔时间维的七个阶段。[[考点:hall]]</div></div><div class="pq-a"><span class="ans-tag">参考答案</span>规划阶段、拟定方案、系统研制、生产阶段、安装阶段、运行阶段、更新阶段。</div></div>
  <div class="pq-item"><div class="pq-q" onclick="toggleAns(this)"><div class="pq-num">3</div><div>用表格写出霍尔与切克兰德方法论的三点不同。[[考点:checkland]]</div></div><div class="pq-a"><span class="ans-tag">参考答案</span>领域：工程系统 / 社会经济与经营管理等软系统；核心：优化分析 / 比较学习；基本方法：更多关注定量分析 / 定性或定性与定量有机结合。</div></div>
  <div class="pq-item"><div class="pq-q" onclick="toggleAns(this)"><div class="pq-num">4</div><div>写出系统分析的六项要素与五个特点。[[考点:sa-principles]]</div></div><div class="pq-a"><span class="ans-tag">参考答案</span>要素：问题、目的及目标、方案、模型、评价、决策者。特点：问题导向；以整体为目标；多方案模型分析和选「优」；定量分析与定性分析相结合；多次反复进行。</div></div>
  <div class="pq-item"><div class="pq-q" onclick="toggleAns(this)"><div class="pq-num">5</div><div>讲义第 18 页设问：「在管理应用 SA 过程中……哪些必不可少？」如何回答？[[考点:initial-sa]]</div></div><div class="pq-a"><span class="ans-tag">参考答案</span>依据第 17 页：<strong>认识问题、综合方案、系统评价是必须的环节</strong>；另据第 18 页，环境分析贯穿 SA 全过程、十分重要且必不可少，有些过程可以跳过。</div></div>
  <div class="pq-item"><div class="pq-q" onclick="toggleAns(this)"><div class="pq-num">6</div><div>火电厂环境治理四方案中，哪一个最理想？列出关键数据。</div></div><div class="pq-a"><span class="ans-tag">参考答案</span>第 ④ 方案（改用外地优质煤）。煤尘与 SO₂ 排放量估算分别为 85.53 kg/h 和 129.7 kg/h，均小于标准量；还可节约燃料费 191.7 万元/年。对照：烟尘超标 4.84 倍、SO₂ 超标 10.84 倍；① 120 m 烟囱/22 万/不可行；② 电除尘器 99%/70 万；③ 换锅炉 200 万/年损失 11.76 万元。</div></div>
  <div class="pq-item"><div class="pq-q" onclick="toggleAns(this)"><div class="pq-num">7</div><div>写出麦肯锡七步成诗的步骤名称，以及工作计划表的六列。[[考点:mckinsey]]</div></div><div class="pq-a"><span class="ans-tag">参考答案</span>七步：陈述问题、分解问题（问题树）、去掉所有非关键问题（漏斗法）、制定详细的工作计划、进行关键分析、综合调查结果并建构论证、讲述来龙去脉。六列：问题 / 假设 / 分析工作 / 来源 / 职责·时间安排 / 最终产品。</div></div>
  <div class="sec-title">二、案例讨论题</div>
  <div class="pq-item"><div class="pq-q" onclick="toggleAns(this)"><div class="pq-num">8</div><div>阿拉斯加原油运输：「如何将油田开采的原油向美国本土运输？」请列出四个方案及各自需要考虑的要素。</div></div><div class="pq-a"><span class="ans-tag">要点</span>方案 1 海路运油船运输（破冰：费用、安全）；方案 2 管道运输（起终点油库建设与十日储备、成熟管道输油技术、加热设施管理与燃料供给、原油低温流动性、地上管道建设费用）；方案 3 原油混合浓缩海水管道运输；方案 4 天然气转换为甲醇加到原油中再管道运输。</div></div>
  <div class="pq-item"><div class="pq-q" onclick="toggleAns(this)"><div class="pq-num">9</div><div>公共图书馆陈述问题实例：四个问题陈述分别应如何评价？[[考点:mckinsey]]</div></div><div class="pq-a"><span class="ans-tag">要点</span>原文四个标签为「事实的陈述 / 无可争议 / 太空泛 / 具体，可行动的」，判断依据见第 35 页「清晰陈述问题的特点」。</div></div>
 '''),
 ('keypoints', '⭐ 重难点', r'''
  <div class="sec-title">高频考点</div>
  <div class="keypoint"><div class="keypoint-num">1</div><div class="keypoint-body"><strong>两种方法论对比表</strong>[[考点:checkland]]（三点不同 + 一条共同前提）几乎必考；还要能说出「对象系统软化」这一提出背景与「对霍尔方法论的修正」这一性质。</div></div>
  <div class="keypoint"><div class="keypoint-num blue">2</div><div class="keypoint-body"><strong>系统分析</strong>[[考点:sa-diagram]]：六要素、四前提、基本过程三段、五个特点、5W1H、方案演化三状态、必须环节。</div></div>
  <div class="keypoint"><div class="keypoint-num gold">3</div><div class="keypoint-body"><strong>三个案例的数据与结论</strong>：火电厂第 ④ 方案、锻造厂第 4 方案、阿拉斯加四方案。案例题常要求「指出真正的问题」和「说明约束条件」。</div></div>
  <div class="keypoint"><div class="keypoint-num green">4</div><div class="keypoint-body"><strong>七步成诗</strong>[[考点:mckinsey]]：七步名称、逻辑树四点作用、工作计划六列、金字塔结构（情况—复杂性—解决方法）、80/20。</div></div>
  <div class="sec-title">易错点辨析</div>
  <div class="alert alert-red"><strong>易错 1：</strong>把切克兰德的核心答成「最优化」——恰恰相反，是<strong>调查、比较 / 学习</strong>。<br><strong>易错 2：</strong>把系统分析、系统评价、系统仿真归到方法论层次——原文把它们归到<strong>技术层次</strong>。<br><strong>易错 3：</strong>把锻造厂「改造设备」当真正问题——真正问题是<strong>瓶颈工序（锻造设备能力）</strong>。</div>
 '''),
 ]
},
{
 'id': 5, 'file': 'unit/5.html', 'icon': '5', 'group': '课程讲义',
 'title': '第五讲 系统结构化模型', 'tag': 'Lecture 5',
 'subtitle': '模型化基础 · 邻接/可达/缩减矩阵 · ISM 实用方法 · ISM 规范方法',
 'source': '第五讲-系统结构化模型.pdf（76 页）',
 'desc': 'ISM 完整流程：集合表达、矩阵运算、区域/级位划分、骨架矩阵与递阶图',
 'tabs': [
 ('overview', '📋 知识框架', r'''
  <div class="sec-title">本讲目录（讲义第 1 页）</div>
  <div class="flow"><span>一 模型与模型化</span><i>→</i><span>二 系统结构化模型基础</span><i>→</i><span>三 解释结构模型 ISM</span><i>→</i><span>四 ISM 实用方法</span><i>→</i><span>五 ISM 规范方法</span></div>
  <div class="sec-title">知识地图</div>
  <div class="mindmap"><div class="mindmap-center">第五讲 · 系统结构化模型</div>
    <div class="mindmap-branches">
      <div class="branch"><div class="branch-head red">模型与模型化</div><ul class="branch-body">
        <li>模型定义、三个特征、本质[[考点:model-types]]</li><li>分类：仿真 / 数学 / 结构（最常用）[[考点:common-models]]</li>
        <li>建模一般过程 8 步[[考点:modeling-process]]</li><li>结构模型＝定性表示要素及关联[[考点:structural-model]]</li>
      </ul></div>
      <div class="branch"><div class="branch-head blue">结构的三种表达</div><ul class="branch-body">
        <li>集合表达：S 与 Rb；二元关系、传递性、强连接</li>
        <li>有向连接图：回路、环、树、关联树</li>
        <li>矩阵表达：邻接矩阵 A、可达矩阵 M、缩减矩阵 M′[[考点:matrix-operations]]</li>
      </ul></div>
      <div class="branch"><div class="branch-head gold">ISM 实用方法[[考点:ism-methods]]</div><ul class="branch-body">
        <li>方格图 V / A / X 与递推关系</li><li>加入单位矩阵得可达矩阵</li>
        <li>按每行「1」个数由少到多重排</li>
        <li>分解最大单位矩阵、补回强连接要素、绘图</li>
        <li>六步小结与优缺点</li>
      </ul></div>
      <div class="branch"><div class="branch-head green">ISM 规范方法[[考点:ism-methods]]</div><ul class="branch-body">
        <li>区域划分 ∏(S) → 块对角矩阵 M(P)</li>
        <li>级位划分 ∏(P) → 区域块三角矩阵 M(L)</li>
        <li>骨架矩阵 A′ = M″(L) − I</li>
        <li>绘制多级递阶有向图 D(A′)</li>
      </ul></div>
    </div>
  </div>
  <div class="formula-box"><div class="formula-name">矩阵变换主线（第 73 页，本讲核心背诵点）[[考点:ism-workflow]]</div>
    <div class="formula-body">M → M(P) → M(L) → M′(L) → M″(L) → A′ → D(A′)</div>
    <div class="formula-note">对应操作：区域划分 → 级位划分 → 强连接要素缩减 → 剔除超级二元关系 → 去掉自身关系 → 绘图。</div>
  </div>
 '''),
 ('concepts', '📖 核心概念', r'''
  <div class="sec-title">一、模型与模型化（第 2–6 页）</div>
  <div class="concept-grid">
    <div class="concept-item"><div class="term">模型</div><div class="def">对现实系统<em>抽象表达</em>的结果；应能反映（抽象或模仿）出系统某个方面的组成部分（要素）及其相互关系。</div></div>
    <div class="concept-item"><div class="term">模型化</div><div class="def">构建系统模型的过程及方法，<em>兼顾到现（真）实性和易处理性</em>。</div></div>
    <div class="concept-item"><div class="term">模型的三个特征[[考点:model-types]]</div><div class="def">①它是现实世界部分的抽象或模仿；②由那些与分析的问题有关的因素构成；③表明有关因素间的相互关系。</div></div>
    <div class="concept-item"><div class="term">模型的本质</div><div class="def">利用模型与原型之间某方面的<em>相似关系</em>，在研究过程中用模型代替原型，通过对模型的研究得到关于原型的一些信息。</div></div>
    <div class="concept-item"><div class="term">最常用的模型分类[[考点:common-models]]</div><div class="def"><em>仿真、数学、结构</em>。第 4 页图示另含类比、形象、符号、概念、图像、物理、图示、字句、描述、思维等散落词句。</div></div>
    <div class="concept-item"><div class="term">建模一般过程（8 步）[[考点:modeling-process]]</div><div class="def">①明确建模目的和要求；②弄清系统或子系统中的主要因素及其相互关系；③选择模型方法；④确定模型结构；⑤估计模型参数；⑥模型试运行；⑦对模型进行实验研究；⑧对模型进行必要修正。</div></div>
  </div>
  <div class="sub-title">结构模型（第 7 页）[[考点:structural-model]]</div>
  <div class="alert alert-blue">结构模型是<strong>定性</strong>表示系统构成要素以及它们之间存在着的本质上相互依赖、相互制约和关联情况的模型；<strong>结构模型化</strong>即建立系统结构模型的过程。</div>
  <div class="sec-title">二、ISM 技术（第 32–33 页）</div>
  <div class="concept-grid">
    <div class="concept-item"><div class="term">来源与定义</div><div class="def">ISM（原文括注 Interactive Structure Modeling）是<em>美国华费尔特教授于 1973 年</em>作为分析复杂的社会经济系统有关问题的一种方法而开发的。特点：把复杂系统分解为若干子系统（要素），利用人们的实践经验和知识以及计算机的帮助，最终将系统构造成一个<em>多级递阶的结构模型</em>。</div></div>
    <div class="concept-item"><div class="term">作用与任务</div><div class="def">作用：主要描述系统构成元素之间的关联关系，<em>适用于一些宏观问题的定性分析</em>。任务：通过构造解析将复杂系统分解成条理分明、多级递阶的结构形式（结构图）。</div></div>
    <div class="concept-item"><div class="term">基本思想</div><div class="def">通过各种创造性技术提取问题的构成要素，利用有向图、矩阵等工具和计算机技术，对要素及其相互关系等信息进行处理，最后用文字加以解释说明，明确问题的层次和整体结构，提高对问题的认识和理解程度。</div></div>
    <div class="concept-item"><div class="term">核心</div><div class="def"><em>通过对可达矩阵的处理，建立系统问题的递阶结构模型</em>。</div></div>
  </div>
  <div class="sec-title">三、ISM 的优点与不足（第 76 页）</div>
  <div class="compare-grid">
    <div class="compare-card"><div class="compare-head g">优点</div><ul class="compare-body"><li>把模糊不清的思想、看法转化为直观的具有良好结构关系的模型</li><li>特别适用于变量众多、关系复杂而结构不明晰的系统分析</li><li>也可用于方案的排序</li></ul></div>
    <div class="compare-card"><div class="compare-head r">缺点</div><ul class="compare-body"><li>级与级间不存在反馈回路</li><li>要素间逻辑关系在一定程度上依赖人们的经验</li><li>能够胜任协调人角色的人员目前尚不多见</li></ul></div>
    <div class="compare-card"><div class="compare-head b">方法核心（第 74 页）</div><ul class="compare-body"><li>对系统要素间的关系（尤其是因果关系）进行层次化处理</li><li>最终形成具有多级递阶关系和解释功能的结构模型（图）</li></ul></div>
  </div>
 '''),
 ('matrix', '🔢 结构的表达与矩阵', r'''
  <div class="sec-title">一、集合表达（第 8–12 页）</div>
  <div class="concept-grid">
    <div class="concept-item"><div class="term">要素集合</div><div class="def">设系统由 n（<code class="inline">n≥2</code>）个要素组成，其集合为 S：<code class="inline">S = {S1, S2, …, Sn}</code>。</div></div>
    <div class="concept-item"><div class="term">二元关系 R</div><div class="def">根据系统的性质和研究目的所约定的、存在于系统中两个要素 (Si, Sj) 之间的关系 Rij（简记 R），记作 <code class="inline">Si R Sj</code>。包括影响关系、因果关系、包含关系、隶属关系及各种可比较的关系（大小、先后、轻重、优劣等）。</div></div>
    <div class="concept-item"><div class="term">★ 传递性</div><div class="def">若 <code class="inline">SiRSj、SjRSk</code>，则有 <code class="inline">SiRSk</code>。反映两个要素的<em>间接联系</em>，记作 <code class="inline">Rᵗ</code>（t 为传递次数）。</div></div>
    <div class="concept-item"><div class="term">★ 强连接关系</div><div class="def">既有 <code class="inline">SiRSj</code>，又有 <code class="inline">SjRSi</code>；<em>具有强连接关系的各要素之间存在替换性</em>。</div></div>
  </div>
  <div class="formula-box"><div class="formula-name">二元关系集合 Rb（第 11 页）</div>
    <div class="formula-body">Rb = { (Si, Sj) | Si、Sj ∈ S，SiRSj，i、j = 1,2,…,n }</div>
    <div class="formula-note">★ 用系统的构成要素集合 S 和在 S 上确定的某种二元关系集合 Rb 来共同表示系统的某种基本结构。</div>
  </div>
  <div class="sub-title">例 1（第 12 页，完整题干与答案 · 本讲统一例题）</div>
  <div class="card"><p>某系统由七个要素组成（S1…S7），其中 <strong>S2 影响 S1，S3 影响 S4，S4 影响 S5，S7 影响 S2，S4 和 S6 相互影响</strong>。请用要素集合 S 和二元关系集合 Rb 表示该系统的基本结构。</p>
    <pre class="eq">S  = { S1, S2, S3, S4, S5, S6, S7 }
Rb = { (S2,S1), (S3,S4), (S4,S5), (S7,S2), (S4,S6), (S6,S4) }</pre>
    <p style="margin-bottom:0">该例在第 35 页、第 58 页被反复用作实用方法与规范方法的统一例题。</p></div>
  <div class="sec-title">二、有向连接图法（第 17–20 页）</div>
  <div class="concept-grid">
    <div class="concept-item"><div class="term">有向连接图</div><div class="def">由节点和连接各节点的有向边组成的、用来表达系统结构的图形。</div></div>
    <div class="concept-item"><div class="term">回路</div><div class="def">从某节点出发沿有向边、通过其它某些节点<em>各一次</em>，可回到该节点时形成回路。</div></div>
    <div class="concept-item"><div class="term">环</div><div class="def">一个节点的有向边若<em>直接与该节点相连接</em>，则构成一个环。</div></div>
    <div class="concept-item"><div class="term">树</div><div class="def">图中只有<em>一个源点</em>（只有有向边输出而无输入）或<em>一个汇点</em>（只有输入而无输出），且<em>没有回路和环</em>。</div></div>
    <div class="concept-item"><div class="term">关联树</div><div class="def">节点上有<em>加权值 W</em>，边上有<em>关联值 r</em>。原文数值：W=0.3、W=0.7；r=0.4/0.6/0.5/0.5；W=0.3×0.4=0.12；W=0.3×0.6=0.18；W=0.7×0.5=0.35；W=0.7×0.5=0.35。</div></div>
    <div class="concept-item"><div class="term">绘图规则（第 20 页）</div><div class="def"><em>节点数 = 要素个数；有向边数 = 二元关系数</em>。</div></div>
  </div>
  <div class="card"><div class="card-title">例 2（第 20 页，完整题干）</div>
    <pre class="eq">S  = ( S1, S2, S3, S4, S5, S6 )
Rb = { (S2,S3), (S3,S1), (S3,S2), (S3,S4), (S4,S5), (S4,S6), (S5,S1), (S6,S1) }</pre>
    <p style="margin-bottom:0">要求：用有向连接图表达该系统结构（图形见讲义第 20 页）。</p></div>
  <div class="sec-title">三、矩阵表达（第 21–31 页）[[考点:matrix-operations]]</div>
  <table><tr><th>矩阵</th><th>含义与规则</th></tr>
    <tr><td><strong>邻接矩阵 A</strong></td><td>表示系统要素间<strong>基本二元关系或直接联系</strong>情况的方阵，描述图中各节点两两间邻接的关系。元素：aij = 1 表示 Si R Sj（有关系）；aij = 0 表示无关系。规则：①矩阵行（列）数 = 有向连接图的节点数；②<strong>行影响列</strong>；③矩阵中「1」的个数 = 有向边数。对应每节点的<strong>行</strong>中 1 的数量是<strong>离开</strong>该节点的有向边数；<strong>列</strong>中 1 的数量是<strong>进入</strong>该节点的有向边数。</td></tr>
    <tr><td><strong>可达矩阵 M</strong></td><td>表示要素之间<strong>任意次传递性二元关系</strong>，或有向图上两节点之间通过<strong>任意长路径可以到达</strong>情况的方阵。两种求法：①根据有向图直接写出；②根据邻接矩阵计算。</td></tr>
    <tr><td><strong>缩减可达矩阵 M′</strong></td><td>若可达矩阵中两个节点相应的<strong>行、列元素值分别完全相同</strong>，说明二者构成<strong>回路集</strong>，只选其中一个节点即可代表回路集中其他节点，从而简化可达矩阵，记作 M′。第 31 页示例中 M′ 的要素标号为 S1、S2、S3、S4、S5、S7（去掉了 S6）。</td></tr>
    <tr><td><strong>骨架矩阵 A′</strong></td><td>M 的<strong>最小实现矩阵</strong>，即最小实现多级递阶结构矩阵，由 M(L) 缩约得到（见「规范方法」标签）。</td></tr>
  </table>
  <div class="formula-box"><div class="formula-name">可达矩阵的求法（第 26 页）[[考点:matrix-operations]]</div>
    <div class="formula-body">M = (A + I)^r
A1 = (A + I)， A2 = (A + I)² = A1²， …， Ar−1 = (A + I)^(r−1)
若 A1 ≠ A2 ≠ … ≠ Ar−1 = Ar  (r &lt; n−1)，则 Ar−1 = M 称为可达矩阵</div>
    <div class="formula-note">布尔代数法则（第 28 页，原文完整）：1+1=1，1+0=0+1=1，1×1=1，1×0=0×1=0。第 29 页结论：M 反映元素间直接和间接关系，若 (A+I)ʳ 中某元素由 0 变为 1，表示对应节点需经 r 条路才能到达。</div>
  </div>
  <div class="card"><div class="card-title">例 4（第 24 页，完整题干）</div>
    <pre class="eq">S  = { S1, S2, S3, S4, S5, S6, S7 }
Rb = { (S2,S1), (S3,S4), (S4,S5), (S4,S6), (S6,S4), (S7,S2) }</pre>
    <p style="margin-bottom:0">要求：分别用邻接矩阵和有向连接图表达该系统结构。</p></div>
  <div class="sub-title">课堂讨论素材</div>
  <div class="card"><ul class="styled">
    <li><strong>影响人口的问题（11 个，第 13 页）：</strong>①期望寿命；②医疗保健水平；③国民生育能力；④计划生育政策；⑥食物营养；⑤国民思想风俗；⑦环境污染程度；⑧国民收入；⑨国民素质；⑩出生率；⑪死亡率。（原文 ⑥ 排在 ⑤ 之前）</li>
    <li><strong>一个孩子的学习问题（11 个，第 16 页）：</strong>1 成绩不好、2 老师常批评、3 上课不认真、4 平时作业不认真、5 学习环境差、6 太贪玩、7 父母常打牌、8 父母不管、9 朋友不好、10 给很多钱、11 缺乏自信。</li>
  </ul></div>
 '''),
 ('practical', '🛠 ISM 实用方法', r'''
  <div class="sec-title">一、判定二元关系，建立可达矩阵及缩减矩阵（第 34–36 页）[[考点:matrix-operations]]</div>
  <div class="concept-grid">
    <div class="concept-item"><div class="term">V</div><div class="def">表示<em>行要素直接影响列要素</em>。</div></div>
    <div class="concept-item"><div class="term">A</div><div class="def">表示<em>列要素直接影响行要素</em>。</div></div>
    <div class="concept-item"><div class="term">X</div><div class="def">表示<em>行列要素互相影响</em>。</div></div>
    <div class="concept-item"><div class="term">(A) / (V) / (X)</div><div class="def">加括号的标识符表示要素间的<em>递推二元关系</em>。</div></div>
  </div>
  <div class="steps">
    <div class="step">写出基本二元关系（方格图）— 统一例题 Rb = (S2,S1), (S3,S4), (S4,S5), (S7,S2), (S4,S6), (S6,S4)</div>
    <div class="step">补充递推二元关系</div>
    <div class="step">根据方格图并<strong>加入单位矩阵</strong>，得到可达矩阵 M（第 36 页，7 阶，图片）</div>
  </div>
  <div class="sec-title">二、对 M′ 进行层次化处理（第 37 页，完整规则）[[考点:levels-and-diagram]]</div>
  <div class="card"><p>去除 M 中具有强连接关系的要素 <strong>S6</strong>，得到缩减矩阵 M′；在 M′ 中<strong>按每行「1」元素的多少，由少到多的顺序</strong>排列，调整 M′ 的行和列；并在 M′ 中<strong>从左上角到右下角，依次分解最大阶数的单位矩阵，并加注方框，每个方框表示一个层次</strong>。</p>
    <p style="margin-bottom:0">原文标号：调整前 <code class="inline">1 2 3 4 5 7</code>；调整后 <code class="inline">1 5 2 4 7 3</code>。</p></div>
  <div class="sec-title">三、绘制多级递阶有向图（第 38 页）[[考点:levels-and-diagram]]</div>
  <div class="card"><p>把所有要素按已有层次排列，然后按照 M′ 中<strong>两方框交汇处的「1」元素</strong>，画出表征不同层次要素间直接联系的有向弧，并<strong>补充 S6</strong>，形成多级递阶有向图。图上层次标号：第 1 级 / 第 2 级 / 第 3 级；要素标号 1 5 2 4 7 3，另有 1 / 5 / 2 / 4 / 6 / 7 3。</p></div>
  <div class="sec-title">四、方法小结：ISM 实用化 6 步（第 74–75 页，重点背诵）[[考点:ism-methods]]</div>
  <div class="steps">
    <div class="step">找出影响系统问题的主要因素，通过<strong>方格图</strong>判断要素间的直接（相邻）影响关系。</div>
    <div class="step">考虑因果等关系的<strong>传递性</strong>，建立反映诸要素间关系的<strong>可达矩阵</strong>（该类矩阵属反映逻辑关系的<strong>布尔矩阵</strong>）。</div>
    <div class="step">考虑要素间可能存在的<strong>强连接（相互影响）</strong>关系，仅保留其中的<strong>代表要素</strong>，形成可达矩阵的<strong>缩减矩阵</strong>。</div>
    <div class="step">缩减矩阵的层次化处理：①按每行「1」的个数<strong>少与多、从前到后</strong>重排矩阵，此矩阵应为<strong>严格的下三角矩阵</strong>；②从<strong>左上到右下依次找出最大单位矩阵</strong>，逐步形成不同层次的要素集合。</div>
    <div class="step">作出多级递阶有向图：①按每个最大单位子矩阵框定的要素分层次分布；②将第 3 步被缩减掉的要素随其代表要素<strong>同级补入</strong>并标明相互作用关系；③用<strong>从下到上</strong>的有向弧显示逐级要素间关系；④<strong>补充必要的越级关系</strong>。</div>
    <div class="step">经直接转换，建立<strong>解释结构模型</strong>。</div>
  </div>
  <div class="sec-title">五、实用化方法实例 · 影响部门执行力因素分析（第 50–56 页）[[考点:ism-methods]]</div>
  <div class="card"><div class="card-title">10 个要素与方格图 V/A/X 标记（第 50 页）</div>
    </div>
  <div class="card"><div class="card-title">多级递阶有向图（第 54 页）与解释结构模型（第 55 页）</div>
    <div class="layer"><div class="layer-tag">第 1 层</div><div class="layer-body">4 工作计划 · 10 配合协调 · 8 有效控制</div></div>
    <div class="layer"><div class="layer-tag l2">第 2 层</div><div class="layer-body">3 组织文化 · 6 成员素质</div></div>
    <div class="layer"><div class="layer-tag l3">第 3 层</div><div class="layer-body">2 结构及流程 · 7 激励与约束</div></div>
    <div class="layer"><div class="layer-tag l4">第 4 层</div><div class="layer-body">1 组织定位 · 5 领导能力 · 9 制度规范</div></div>
    <p style="margin-bottom:0">原文第 54 页层级排列为 <code class="inline">4 10 8 / 3 6 / 2 7 / 1 5 9</code>。</p></div>
  <div class="alert alert-green"><strong>结论（第 56 页原文）：</strong>一个组织执行力的提高，从长期性和根本上来说，取决于<strong>战略定位（1）、制度与规范的建设能力（9）和领导者的素质、修养及能力（5）</strong>；从短期性和直接性来说，与<strong>工作计划（4）、有效控制（8）和组织成员间的相互配合与协调能力（10）</strong>等要素直接相关，而<strong>组织文化与成员素质（责任心）</strong>则直接影响以上三个要素。据此提出：根据组织战略定位，加强组织文化建设，提高组织成员素质（责任心），优化工作流程，加强工作制度建设，全面提高本部门执行力。</div>
  <div class="alert alert-gold">另一实例（第 39 页）：以「共产党员应尽的义务」为例演示建模分析过程，8 条概括标签为：讲学习、讲一流、讲奉献、讲组织、讲团结、讲原则、讲群众、讲道德。</div>
 '''),
 ('normative', '📐 ISM 规范方法', r'''
  <div class="sec-title">总纲（第 57 页）[[考点:ism-workflow]]</div>
  <div class="alert alert-blue">建立反映系统问题要素间层次关系的递阶结构模型，可在可达矩阵 M 的基础上进行，一般要经过<strong>区域划分、级位划分、骨架矩阵提取和多级递阶有向图绘制</strong>等四个阶段。</div>
  <div class="card"><div class="card-title">统一例题（第 58 页，完整题干与数据）</div>
    <p>某系统由七个要素（S1，S2，…，S7）组成。经过两两判断认为：S2 影响 S1，S3 影响 S4，S4 影响 S5，S7 影响 S2，S4 和 S6 相互影响。</p>
    <pre class="eq">S  = {S1，S2，S3，S4，S5，S6，S7}
Rb = {(S2，S1), (S3，S4), (S4，S5)，(S7，S2), (S4，S6), (S6，S4)}</pre></div>
  <div class="sec-title">（1）区域划分 ∏(S)（第 59–64 页）[[考点:matrix-operations]]</div>
  <p>定义：将系统的构成要素集合 S 分割成关于给定二元关系 R 的<strong>相互独立的区域</strong>的过程。首先以可达矩阵 M 为基础，划分与要素 Si 相关联的系统要素的类型，并找出在整个系统中有明显特征的要素。</p>
  <table><tr><th>集合</th><th>定义</th><th>定义式</th><th>看法</th></tr>
    <tr><td>可达集 R(Si)</td><td>由 Si <strong>可到达</strong>的诸要素构成的集合</td><td>R(Si) = { Sj | Sj∈S, mij = 1, j=1..n }</td><td><strong>看行</strong>，可以达到哪些点</td></tr>
    <tr><td>先行集 A(Si)</td><td><strong>可到达 Si</strong> 的诸要素构成的集合</td><td>A(Si) = { Sj | Sj∈S, mji = 1, j=1..n }</td><td><strong>看列</strong>，可以被谁到达</td></tr>
    <tr><td>共同集 C(Si)</td><td>Si 在可达集和先行集的共同部分，即交集</td><td>C(Si) = { Sj | Sj∈S, mij = 1, mji = 1 }</td><td>交集</td></tr>
    <tr><td>起始集 B(S)</td><td>只影响（到达）其他要素而不受其他要素影响的要素集合；在有向图中<strong>只有箭线流出、无箭线流入，是系统的输入要素</strong></td><td>B(S) = { Si | Si∈S, C(Si) = B(Si) }</td><td>B(S) = {S3，S7}</td></tr>
  </table>
  <div class="sub-title">判定规则（第 62 页，重点）</div>
  <div class="card"><ul class="styled">
    <li>在 B(S) 中任取两个要素 bu、bv：若 <code class="inline">R(bu) ∩ R(bv) ≠ ψ</code>（ψ 为空集），则 bu、bv 及 R(bu)、R(bv) 中的要素<strong>属同一区域</strong>；若对所有 u、v 均不为空集，则<strong>区域不可分</strong>。</li>
    <li>若 <code class="inline">R(bu) ∩ R(bv) = ψ</code>，则它们<strong>不属同一区域</strong>，系统要素集合 S <strong>至少可划分为两个相对独立的区域</strong>。</li>
    <li>用终止集 E(S) 判断时，只需判定 <code class="inline">A(eu) ∩ A(ev)</code> 是否为空集。</li>
    <li>结果记法 <code class="inline">∏(S) = P1, P2, …, Pm</code>；<strong>区域划分后的可达矩阵为块对角矩阵 M(P)</strong>。</li>
  </ul></div>
  <div class="formula-box"><div class="formula-name">原题计算结果（第 64 页，完整原文）</div>
    <div class="formula-body">B(S) = {S3，S7}
R(S3) ∩ R(S7) = {S3，S4，S5，S6} ∩ {S1，S2，S7} = ψ
∴ S3 及 S4，S5，S6，S7 与 S1，S2 分属两个相对独立的区域
∏(S) = P1，P2 = {S3，S4，S5，S6} ∩ {S1，S2，S7}</div>
    <div class="formula-note">实际含义为 P1、P2 两个区域。M(P) 标号顺序为 3 4 5 6 1 2 7（子系统 I = P1，子系统 II = P2，O 为零块）。</div>
  </div>
  <div class="sec-title">（2）级位划分 ∏(P)（第 65–68 页）[[考点:levels-and-diagram]]</div>
  <div class="card"><p><strong>定义：</strong>区域内的级位划分即确定某区域内各要素所处<strong>层次地位</strong>的过程，<strong>这是建立多级递阶结构模型的关键工作</strong>。设 P 是区域划分得到的某区域要素集合，用 L1…Ll 表示<strong>从高到低</strong>的各级要素集合，则 <code class="inline">∏(P) = L1, L2, …, Ll</code>；<strong>某系统要素集合的最高级要素即该系统的终止集要素</strong>。</p>
    <p><strong>基本做法：</strong>找出最高级要素后去掉，再求剩余要素集合（部分图）的最高级要素，依次类推，直到确定出最低一级 Ll。</p></div>
  <div class="formula-box"><div class="formula-name">级位划分公式（第 66 页）</div>
    <div class="formula-body">令 L0 = ψ（最高级要素集合为 L1，没有零级要素）
L1 = { Si | Si∈P−L0，C0(Si) = R0(Si) }
L2 = { Si | Si∈P−L0−L1，C1(Si) = R1(Si) }
Lk = { Si | Si∈P−L0−L1−…−Lk−1，Ck−1(Si) = Rk−1(Si) }   (*)</div>
    <div class="formula-note">(*) 中 Ck−1(Si)、Rk−1(Si) 由集合 P−L0−…−Lk−1 中的要素形成的<strong>子矩阵</strong>求得。判定规则：<strong>C(Si) = R(Si)</strong> 的要素即当前最高级要素。<strong>级位划分后可达矩阵变为区域块三角矩阵 M(L)</strong>。</div>
  </div>
  <div class="card"><div class="card-title">原题级位划分结果（第 67–68 页）</div>
    <p>P1 = {S3,S4,S5,S6} 三轮迭代：L1 = {S5} → L2 = {S4，S6} → L3 = {S3}。</p>
    <pre class="eq">∏(P1) = L1，L2，L3 = {S5}，{S4，S6}，{S3}
∏(P)  = L1，L2，L3 = {S1}，{S2}，{S7}     （对 P2 = {S1，S2，S7}）</pre>
    <p style="margin-bottom:0">M(L) 标号顺序：5 4 6 3 1 2 7。</p></div>
  <div class="sec-title">（3）提取骨架矩阵 A′（第 69–71 页，三步）[[考点:matrix-operations]]</div>
  <div class="steps">
    <div class="step"><strong>检查各层次中的强连接要素，建立缩减矩阵 M′(L)</strong>：对原例 M(L) 中的强连接要素集合 <strong>{S4，S6}</strong> 作缩减处理（<strong>把 S4 作为代表要素，去掉 S6</strong>），标号 5 4 3 1 2 7。</div>
    <div class="step"><strong>去掉已具有邻接二元关系的要素间的超级二元关系，得 M″(L)</strong>：原文推理——M′(L) 中已有第二级要素 (S4，S2) 到第一级要素 (S5，S1) 和第三级要素 (S3，S7) 到第二级要素的邻接二元关系，即 <strong>S4RS5、S2RS1 和 S3RS4、S7RS2</strong>，故可去掉第三级到第一级的超级二元关系 <strong>「S3R²S5」和「S7R²S1」</strong>，即将 M′(L) 中 <strong>3→5 和 7→1 的「1」改为「0」</strong>。</div>
    <div class="step"><strong>去掉自身到达的二元关系，即减去单位矩阵</strong>：将 M″(L) 主对角线上的「1」全变为「0」，得到具有最小二元关系个数的骨架矩阵 <code class="inline">A′ = M″(L) − I</code>。</div>
  </div>
  <div class="sec-title">（4）绘制多级递阶有向图 D(A′)（第 72–73 页）[[考点:levels-and-diagram]]</div>
  <div class="steps">
    <div class="step">分区域<strong>从上到下</strong>逐级排列系统构成要素。</div>
    <div class="step">同级加入被删除的与某要素（如 S4）有强连接关系的要素（如 S6），及表征它们相互关系的有向弧。</div>
    <div class="step">按 A′ 所示的邻接二元关系，用<strong>级间有向弧</strong>连接成有向图 D(A′)。</div>
  </div>
  <div class="card"><div class="card-title">递阶结构模型结果（第 73 页，完整分级）</div>
    <div class="layer"><div class="layer-tag">第 1 级</div><div class="layer-body">S1、S5</div></div>
    <div class="layer"><div class="layer-tag l2">第 2 级</div><div class="layer-body">S2、S4、S6</div></div>
    <div class="layer"><div class="layer-tag l3">第 3 级</div><div class="layer-body">S7、S3</div></div>
    <p style="margin-bottom:0"><strong>总流程：</strong><code class="inline">M → M(P) → M(L) → M′(L) → M″(L) → A′ → D(A′)</code></p></div>
 '''),
 ('qa', '❓ 重点问答', r'''
  <div class="qa-item"><div class="qa-q" onclick="toggleAns(this)">邻接矩阵、可达矩阵、缩减可达矩阵、骨架矩阵有什么区别？[[考点:matrix-operations]]</div><div class="qa-a">邻接矩阵 A：表示要素间<strong>基本二元关系或直接联系</strong>，行影响列，1 的个数等于有向边数。可达矩阵 M：表示<strong>任意次传递性二元关系</strong>（任意长路径可到达），含直接与间接关系，由 M=(A+I)ʳ 求得。缩减可达矩阵 M′：可达矩阵中行列元素值分别完全相同的两个节点构成回路集，只保留一个代表节点后得到的简化矩阵。骨架矩阵 A′：M 的<strong>最小实现多级递阶结构矩阵</strong>，由 M(L) 经强连接缩减、剔除超级二元关系、减单位矩阵三步得到。四者都是布尔矩阵。</div></div>
  <div class="qa-item"><div class="qa-q" onclick="toggleAns(this)">ISM 实用化方法的六步是什么？[[考点:ism-methods]]</div><div class="qa-a">①方格图判断直接影响关系，找出主要因素；②考虑传递性建立可达矩阵（布尔矩阵）；③考虑强连接关系，仅保留代表要素形成缩减矩阵；④层次化处理（按每行 1 的个数由少到多重排成严格下三角矩阵；从左上到右下依次找出最大单位矩阵）；⑤作多级递阶有向图（按层次分布、同级补入被缩减要素、从下到上有向弧、补充必要越级关系）；⑥经直接转换建立解释结构模型。</div></div>
  <div class="qa-item"><div class="qa-q" onclick="toggleAns(this)">ISM 规范方法的四个阶段各做什么？矩阵如何变化？[[考点:ism-workflow]]</div><div class="qa-a">①<strong>区域划分</strong>：用可达集 R(Si)（看行）、先行集 A(Si)（看列）、共同集 C(Si) 与起始集 B(S) 判断区域是否可分，得 ∏(S)，可达矩阵变为<strong>块对角矩阵 M(P)</strong>。②<strong>级位划分</strong>：反复用 C(Si)=R(Si) 找出当前最高级要素并去掉，得 ∏(P)，矩阵变为<strong>区域块三角矩阵 M(L)</strong>。③<strong>提取骨架矩阵</strong>：强连接要素缩减 → 去掉超级二元关系 → 减单位矩阵，得 A′=M″(L)−I。④<strong>绘制多级递阶有向图 D(A′)</strong>。主线：M → M(P) → M(L) → M′(L) → M″(L) → A′ → D(A′)。</div></div>
  <div class="qa-item"><div class="qa-q" onclick="toggleAns(this)">统一例题的最终分级结果是什么？区域划分结论如何得到？[[考点:levels-and-diagram]]</div><div class="qa-a">区域划分：B(S)={S3，S7}，R(S3)∩R(S7)={S3，S4，S5，S6}∩{S1，S2，S7}=ψ（空集），故分属两个相对独立区域。级位划分：∏(P1)={S5}，{S4，S6}，{S3}；∏(P)={S1}，{S2}，{S7}。最终递阶结构：<strong>第 1 级 S1、S5；第 2 级 S2、S4、S6；第 3 级 S7、S3</strong>。</div></div>
  <div class="qa-item"><div class="qa-q" onclick="toggleAns(this)">V、A、X 与加括号的 (V)(A)(X) 分别代表什么？[[考点:ism-methods]]</div><div class="qa-a">V：行要素直接影响列要素；A：列要素直接影响行要素；X：行列要素互相影响；加括号的标识符表示要素间的<strong>递推二元关系</strong>。注意此处的 A 是方格图符号，不要与邻接矩阵 A、先行集 A(Si)、骨架矩阵 A′ 混淆。</div></div>
  <div class="qa-item"><div class="qa-q" onclick="toggleAns(this)">ISM 有哪些优点和不足？</div><div class="qa-a"><strong>优点：</strong>可把模糊不清的思想、看法转化为直观的具有良好结构关系的模型；特别适用于变量众多、关系复杂而结构不明晰的系统分析；也可用于方案排序。<strong>缺点：</strong>级与级间不存在反馈回路；要素间逻辑关系在一定程度上依赖人们的经验；能够胜任协调人角色的人员目前尚不多见。</div></div>
  <div class="qa-item"><div class="qa-q" onclick="toggleAns(this)">「影响部门执行力」案例的结论是什么？</div><div class="qa-a">长期性、根本性取决于战略定位（1）、制度与规范的建设能力（9）、领导者的素质修养及能力（5）；短期性、直接性与工作计划（4）、有效控制（8）、组织成员间相互配合与协调能力（10）直接相关；组织文化与成员素质（责任心）直接影响以上三个要素。据此提出：根据组织战略定位，加强组织文化建设，提高成员素质（责任心），优化工作流程，加强工作制度建设，全面提高本部门执行力。层级排列为 4 10 8 / 3 6 / 2 7 / 1 5 9。</div></div>
 '''),
 ('practice', '✏️ 练习题', r'''
  <div class="sec-title">一、课堂例题（讲义给出完整答案）</div>
  <div class="pq-item"><div class="pq-q" onclick="toggleAns(this)"><div class="pq-num">1</div><div>【例 1】某系统由七个要素组成，S2 影响 S1，S3 影响 S4，S4 影响 S5，S7 影响 S2，S4 和 S6 相互影响。请用 S 和 Rb 表示基本结构。</div></div><div class="pq-a"><span class="ans-tag">参考答案</span>S = { S1, S2, S3, S4, S5, S6, S7 }；Rb = { (S2,S1), (S3,S4), (S4,S5), (S7,S2), (S4,S6), (S6,S4) }。（第 12 页）</div></div>
  <div class="pq-item"><div class="pq-q" onclick="toggleAns(this)"><div class="pq-num">2</div><div>【例 2】按 S = (S1…S6)、Rb = {(S2,S3),(S3,S1),(S3,S2),(S3,S4),(S4,S5),(S4,S6),(S5,S1),(S6,S1)} 画有向连接图，节点数与有向边数各为多少？</div></div><div class="pq-a"><span class="ans-tag">参考答案</span>节点数 = 要素个数 = 6；有向边数 = 二元关系数 = 8。（第 20 页；图形见原 PDF）</div></div>
  <div class="pq-item"><div class="pq-q" onclick="toggleAns(this)"><div class="pq-num">3</div><div>写出可达矩阵的求法与布尔代数法则。[[考点:matrix-operations]]</div></div><div class="pq-a"><span class="ans-tag">参考答案</span>M = (A+I)ʳ；令 A1=(A+I)，A2=(A+I)²=A1²，…；若 A1≠A2≠…≠Ar−1=Ar（r&lt;n−1），则 Ar−1=M。布尔法则：1+1=1，1+0=0+1=1，1×1=1，1×0=0×1=0。（第 26、28 页）</div></div>
  <div class="sec-title">二、简答与辨析</div>
  <div class="pq-item"><div class="pq-q" onclick="toggleAns(this)"><div class="pq-num">4</div><div>写出 R(Si)、A(Si)、C(Si) 的定义，并说明「看行」还是「看列」。[[考点:matrix-operations]]</div></div><div class="pq-a"><span class="ans-tag">参考答案</span>R(Si)={Sj|Sj∈S, mij=1}，由 Si 可到达的要素，<strong>看行</strong>；A(Si)={Sj|Sj∈S, mji=1}，可到达 Si 的要素，<strong>看列</strong>；C(Si)={Sj|mij=1 且 mji=1}，二者交集。（第 59 页）</div></div>
  <div class="pq-item"><div class="pq-q" onclick="toggleAns(this)"><div class="pq-num">5</div><div>区域划分的判定规则是什么？级位划分的判定规则是什么？[[考点:matrix-operations]]</div></div><div class="pq-a"><span class="ans-tag">参考答案</span>区域划分：在起始集 B(S) 中任取 bu、bv，R(bu)∩R(bv)≠ψ 则属同一区域；若等于 ψ 则至少可划分为两个相对独立区域（用终止集则判 A(eu)∩A(ev)）。级位划分：满足 <strong>C(Si)=R(Si)</strong> 的要素为当前最高级要素，去掉后重复直至最低一级。（第 62、65–66 页）</div></div>
  <div class="pq-item"><div class="pq-q" onclick="toggleAns(this)"><div class="pq-num">6</div><div>提取骨架矩阵的三步是什么？写出 A′ 的表达式。[[考点:matrix-operations]]</div></div><div class="pq-a"><span class="ans-tag">参考答案</span>①检查各层次强连接要素，建立缩减矩阵 M′(L)（本例去掉 S6、以 S4 为代表）；②去掉已具有邻接二元关系的要素间的超级二元关系得 M″(L)（本例把 3→5 和 7→1 的 1 改为 0）；③减去单位矩阵去掉自身到达关系，A′ = M″(L) − I。（第 69–71 页）</div></div>
  <div class="pq-item"><div class="pq-q" onclick="toggleAns(this)"><div class="pq-num">7</div><div>默写矩阵变换主线 M → … → D(A′)。[[考点:ism-workflow]]</div></div><div class="pq-a"><span class="ans-tag">参考答案</span>M → M(P) → M(L) → M′(L) → M″(L) → A′ → D(A′)；对应区域划分 → 级位划分 → 强连接要素缩减 → 剔除超级关系 → 去掉自身关系 → 绘图。（第 73 页）</div></div>
  <div class="pq-item"><div class="pq-q" onclick="toggleAns(this)"><div class="pq-num">8</div><div>填空题：回路是 ______；环是 ______；树是 ______。</div></div><div class="pq-a"><span class="ans-tag">参考答案</span>从某节点出发沿有向边通过其它某些节点各一次可回到该节点形成的闭合路径；一个节点的有向边直接与该节点相连接构成的环；图中只有一个源点或一个汇点、且没有回路和环。</div></div>
  <div class="sec-title">三、讨论/作业题</div>
  <div class="pq-item"><div class="pq-q" onclick="toggleAns(this)"><div class="pq-num">9</div><div>第 74 页：「各小组可结合自己所提出的系统分析问题，来理解和掌握 ISM 实用化方法与规范性方法的过程。」[[考点:ism-methods]]</div></div><div class="pq-a"><span class="ans-tag">要点</span>可按「第 1–6 步方法小结」完成本组的方格图、可达矩阵、缩减矩阵、层次化与递阶图；参考第 9 单元「ISM 课堂讨论」的六个分组题与建模约定。</div></div>
  <div class="pq-item"><div class="pq-q" onclick="toggleAns(this)"><div class="pq-num">10</div><div>用「影响人口的问题」11 个要素或「一个孩子的学习问题」11 个要素写出 S 与 Rb。</div></div><div class="pq-a"><span class="ans-tag">要点</span>要素清单见「结构的表达与矩阵」标签；</div></div>
 '''),
 ('keypoints', '⭐ 重难点', r'''
  <div class="sec-title">高频考点</div>
  <div class="keypoint"><div class="keypoint-num">1</div><div class="keypoint-body"><strong>四个矩阵的定义与区别</strong>[[考点:matrix-operations]]（A / M / M′ / A′）+ 布尔代数法则 + M=(A+I)ʳ 的收敛判定。这是计算题的地基。</div></div>
  <div class="keypoint"><div class="keypoint-num blue">2</div><div class="keypoint-body"><strong>规范方法四阶段</strong>[[考点:ism-workflow]]：三个集合 + 起始集/终止集、两条判定规则、级位划分公式、骨架矩阵三步、绘图三步、矩阵变换主线，必须能连贯复述。</div></div>
  <div class="keypoint"><div class="keypoint-num gold">3</div><div class="keypoint-body"><strong>统一例题</strong>[[考点:levels-and-diagram]]（七个要素）贯穿全讲：S、Rb、B(S)={S3,S7}、∏(P1)、∏(P)、最终三级分层，数字前后一致。</div></div>
  <div class="keypoint"><div class="keypoint-num green">4</div><div class="keypoint-body"><strong>实用方法六步</strong>[[考点:ism-methods]]与 V/A/X 方格图；部门执行力案例的层级与结论是典型的「给出递阶图写解释」题型。</div></div>
  <div class="sec-title">易混点辨析</div>
  <table><tr><th>易混</th><th>辨析</th></tr>
    <tr><td>传递性 vs 强连接</td><td>传递性＝间接联系（SiRSj、SjRSk ⇒ SiRSk），记 Rᵗ；强连接＝互相影响，要素之间存在<strong>替换性</strong>。</td></tr>
    <tr><td>回路 vs 环</td><td>回路经其它节点各一次回到该节点；环是有向边直接连回本节点。</td></tr>
    <tr><td>可达集 vs 先行集</td><td>可达集看<strong>行</strong>（mij=1）；先行集看<strong>列</strong>（mji=1）。</td></tr>
    <tr><td>起始集 vs 终止集</td><td>起始集只影响别人、是输入要素；终止集要素即最高级要素。</td></tr>
    <tr><td>M(P) vs M(L)</td><td>区域划分后为<strong>块对角</strong>矩阵；级位划分后为<strong>区域块三角</strong>矩阵。</td></tr>
    <tr><td>实用方法 vs 规范方法</td><td>方格图 + V/A/X + 每行 1 的个数排序 + 最大单位矩阵 vs 区域划分 → 级位划分 → 骨架矩阵 → 绘图。</td></tr>
    <tr><td>符号 A 的多义</td><td>方格图的 A（列影响行）、邻接矩阵 A、先行集 A(Si)、骨架矩阵 A′ 是四个不同概念。</td></tr>
  </table>
 '''),
 ]
},
{
 'id': 6, 'file': 'unit/6.html', 'icon': '6', 'group': '课程讲义',
 'title': '第六讲 系统动力学模型', 'tag': 'Lecture 6',
 'subtitle': '系统仿真 · SD 结构模型化原理 · 因果关系图与流图 · DYNAMO 仿真分析',
 'source': '第六讲-系统动力学模型.pdf（26 页）',
 'desc': '四个基本要素、两个基本变量、因果反馈回路、五类 DYNAMO 方程',
 'tabs': [
 ('overview', '📋 知识框架', r'''
  <div class="sec-title">本讲知识框架</div>
  <div class="mindmap"><div class="mindmap-center">第六讲 · 系统动力学模型</div>
    <div class="mindmap-branches">
      <div class="branch"><div class="branch-head red">一、系统仿真及 SD 概述</div><ul class="branch-body">
        <li>系统仿真概念与实质（三条）[[考点:simulation]]</li><li>仿真的作用（四条）[[考点:simulation]]</li>
        <li>连续系统仿真 / 离散（事件）系统仿真</li>
        <li>特殊有效方法：系统动力学、蒙特卡洛</li>
        <li>Forrester 与 SD 发展脉络、彼得·圣吉[[考点:sd-history]]</li>
      </ul></div>
      <div class="branch"><div class="branch-head blue">二、SD 结构模型化原理[[考点:sd-421]]</div><ul class="branch-body">
        <li>四个基本要素：状态、信息、决策、行动</li>
        <li>两个基本变量：L 水准变量、R 速率变量</li>
        <li>一个基本思想：反馈控制</li>
        <li>因果关系图：因果箭 → 因果链 → 因果反馈回路[[考点:feedback-diagrams]]</li>
        <li>流图七类符号与绘制程序四条原则[[考点:feedback-diagrams]]</li>
      </ul></div>
      <div class="branch"><div class="branch-head gold">三、DYNAMO 仿真分析</div><ul class="branch-body">
        <li>五类方程：L / R / A / C / N[[考点:dynamo]]</li>
        <li>一阶正反馈：简单人口问题</li>
        <li>一阶负反馈：简单库存控制[[考点:first-order-inventory]]</li>
        <li>二阶负反馈：库存系统扩展[[考点:second-order-inventory]]</li>
        <li>测试函数：Step / Ramp / Pulse / Sin / Noise 等</li>
      </ul></div>
      <div class="branch"><div class="branch-head green">与前序讲的联系</div><ul class="branch-body">
        <li>第 9 页 SD 工作程序复用系统分析程序图</li>
        <li>第 10 页回忆 ISM 实用化方法原理图</li>
        <li>社会经济系统五特点中的多重反馈、时滞在此落地</li>
      </ul></div>
    </div>
  </div>
  <div class="alert alert-blue">第 9 页 SD 工作程序：<strong>认识问题 → 界定系统 → 要素及其因果关系分析 → 建立结构模型（流图）→ 建立量化分析模型（DYNAMO 方程）→ 仿真分析 → 比较与评价 / 政策分析 → 优化或决策</strong>，仍按「初步 SA / 规范分析 / 综合分析」三段组织，带 Y/N 反馈。第 10 页并列给出「ISM 实用化方法原理图」供对照。</div>
 '''),
 ('concepts', '📖 核心概念', r'''
  <div class="sec-title">一、系统仿真（第 2–4 页）[[考点:simulation]]</div>
  <div class="concept-grid">
    <div class="concept-item"><div class="term">系统仿真（概念）[[考点:simulation]]</div><div class="def">根据系统分析的目的，在分析系统各要素性质及其相互关系的基础上，建立能描述系统结构或行为过程的、且具有一定逻辑关系或数量关系的<em>仿真模型</em>，据此进行试验或定量分析，以获得正确决策所需的各种信息。</div></div>
    <div class="concept-item"><div class="term">实质 (1)</div><div class="def">它是一种对系统问题<em>求数值解的计算技术</em>。尤其当系统无法通过建立数学模型求解时，仿真技术能有效处理。</div></div>
    <div class="concept-item"><div class="term">实质 (2)</div><div class="def">仿真是一种<em>人为的试验手段</em>。与现实系统实验的差别在于：仿真实验不依据实际环境，而是作为实际系统映像的系统模型以及相应的「人造」环境下进行。<em>这是仿真的主要功能</em>。</div></div>
    <div class="concept-item"><div class="term">实质 (3)</div><div class="def">仿真可以比较真实地描述系统的<em>运行、演变及其发展过程</em>。</div></div>
  </div>
  <div class="card"><div class="card-title">系统仿真的四条作用（第 4 页）[[考点:simulation]]</div><ol class="styled">
    <li>仿真的过程也是实验的过程，还是系统地收集和积累信息的过程；对一些复杂的随机问题，应用仿真技术常常是提供所需信息的唯一令人满意的方法。</li>
    <li>对一些难以建立物理模型和数学模型的对象系统，可通过仿真模型顺利解决预测、分析和评价等系统问题。</li>
    <li>通过系统仿真，可以把一个复杂系统分解成若干子系统以便于分析。</li>
    <li>通过系统仿真，能启发新的思想或产生新的策略，还能暴露出原系统中隐藏着的一些问题，以便及时解决。</li>
  </ol></div>
  <div class="sec-title">二、仿真方法分类（第 5–6 页）</div>
  <div class="concept-grid">
    <div class="concept-item"><div class="term">基本方法</div><div class="def">建立系统的<em>结构模型和量化分析模型</em>，并将其转换（或作为）适合在计算机上编程的<em>仿真模型</em>，然后对模型进行仿真实验。</div></div>
    <div class="concept-item"><div class="term">两大类</div><div class="def">由于<em>连续系统</em>和<em>离散（事件）系统</em>的数学模型有很大差别，系统仿真方法基本分为<strong>连续系统仿真方法</strong>与<strong>离散系统仿真方法</strong>。</div></div>
    <div class="concept-item"><div class="term">特殊而有效的方法</div><div class="def">在两类基本方法基础上，还有用于系统（特别是社会经济和管理系统）仿真的特殊有效方法，如<em>系统动力学方法、蒙特卡洛方法</em>等。</div></div>
    <div class="concept-item"><div class="term">系统动力学方法</div><div class="def">通过建立系统动力学模型（<em>流图</em>等）、利用 <em>DYNAMO 仿真语言</em>在计算机上实现对真实系统的仿真实验，从而研究系统<em>结构、功能和行为之间的动态关系</em>。</div></div>
  </div>
  <div class="sec-title">三、SD 的发展、研究对象与结构特点（第 7–8 页）</div>
  <div class="card"><div class="card-title">由来与发展（原文年表）[[考点:sd-history]]</div>
    <pre class="eq">System Dynamics, SD / J.W. Forrester (MIT)
Industrial Dynamics (ID), 1959
Principles of Systems, 1968
Urban Dynamics (UD), 1969
World Dynamics (WD), 1971
SD, 1972</pre>
    <p style="margin-bottom:0">［美］彼得·圣吉（Peter M. Senge）《第五项修炼——学习型组织的艺术与实务》，上海三联书店，1998。原文简介：1970 年从斯坦福大学获工学学士后进入 MIT 攻读管理硕士，被 Forrester 教授的 SD 整体动态搭配的管理新理念吸引；1978 年获博士学位后，一直与 MIT 工作伙伴及企业界人士一道，致力于将 SD 与组织学习、创造原理、认知科学等融合，发展出「学习型组织」这一组织蓝图。</p></div>
  <div class="concept-grid">
    <div class="concept-item"><div class="term">研究对象</div><div class="def"><em>社会系统</em>。</div></div>
    <div class="concept-item"><div class="term">① 抉择性</div><div class="def">具有<em>决策环节</em>（人、信息）。</div></div>
    <div class="concept-item"><div class="term">② 自律性</div><div class="def">具有<em>反馈环节</em>。</div></div>
    <div class="concept-item"><div class="term">③ 非线性</div><div class="def">具有<em>延迟环节</em>。</div></div>
  </div>
  <div class="alert alert-green"><strong>核心判断（第 8 页）：</strong>SD 将社会系统当作<strong>非线性（多重）信息反馈系统</strong>来研究。这与第三讲「社会经济系统具有多重反馈、反直观性、时滞效应、不适合直接试验」直接呼应。</div>
 '''),
 ('sd', '🔁 SD 结构模型化原理', r'''
  <div class="sec-title">一、基本原理（第 11 页）[[考点:sd-421]]</div>
  <div class="compare-grid">
    <div class="compare-card"><div class="compare-head b">四个基本要素</div><ul class="compare-body"><li>状态</li><li>信息</li><li>决策</li><li>行动</li></ul></div>
    <div class="compare-card"><div class="compare-head g">两个基本变量</div><ul class="compare-body"><li>水准变量 L（Level）</li><li>速率变量 R（Rate）</li></ul></div>
    <div class="compare-card"><div class="compare-head r">一个基本思想</div><ul class="compare-body"><li>反馈控制</li></ul></div>
  </div>
  <div class="alert alert-blue">原图示链路：速率变量（决策/行动，Rate）→ 流 → 水准变量（Level，系统状态）→ 信息 → 回到决策。<strong>信息是反馈的载体，决策把信息转化为行动，行动改变状态。</strong></div>
  <div class="sec-title">二、因果关系图（第 12–15 页）[[考点:feedback-diagrams]]</div>
  <div class="flow"><span>因果箭</span><i>→</i><span>因果链</span><i>→</i><span>因果（反馈）回路</span></div>
  <div class="card"><div class="card-title">原文给出的四个回路示例（图示文字）</div>
    <table><tr><th>示例</th><th>要素与符号</th></tr>
      <tr><td>银行利息（第 12 页）</td><td>银行货币、利息（元/年）、利率；标注 + 与 (+) 正反馈回路</td></tr>
      <tr><td>库存控制（第 13 页）</td><td>库存量、期望库存、库存差额、订货量；标注 + / − 与 (−) 负反馈回路</td></tr>
      <tr><td>人口（第 14 页）</td><td>人口总量、出生人口、死亡人口、（平均）出生率；含 (+) 与 (−) 回路</td></tr>
      <tr><td>组织（第 15 页）</td><td>组织绩效、组织改善、组织缺陷；标注 − / + 与 (−) 回路</td></tr>
    </table>
    </div>
  <div class="sec-title">三、流图符号（第 16–17 页，七类）[[考点:feedback-diagrams]]</div>
  <table><tr><th>序号</th><th>符号</th><th>说明</th></tr>
    <tr><td>①</td><td>流</td><td>实物流 / 信息流（R1 标注）</td></tr>
    <tr><td>②</td><td>速率变量</td><td>R1</td></tr>
    <tr><td>③</td><td>水准变量</td><td>L1</td></tr>
    <tr><td>④</td><td>辅助变量</td><td>A1（图示含 ( ) 与 。 符号）</td></tr>
    <tr><td>⑤</td><td>参数（量）</td><td>常量、初值</td></tr>
    <tr><td>⑥</td><td>源与洞</td><td>流的起点与终点</td></tr>
    <tr><td>⑦</td><td>信息的取出</td><td>L1、A1 处的小圆点标记</td></tr>
  </table>
  <div class="card"><div class="card-title">流图举例（第 18 页，原文标注）</div>
    </div>
  <div class="sec-title">四、流图绘制程序和方法（第 19 页，四条，重点）[[考点:feedback-diagrams]]</div>
  <div class="steps">
    <div class="step">明确问题及其构成要素。</div>
    <div class="step">绘制要素间相互作用关系的<strong>因果关系图</strong>。<strong>注意一定要形成回路</strong>。</div>
    <div class="step">确定变量类型（L 变量、R 变量和 A 变量）。将要素转化为变量，是<strong>建模的关键一步</strong>。具体原则：<br>a. 水准（L）变量是<strong>积累变量，可定义在任何时点</strong>；而速率（R）变量只在一个时段才有意义。<br>b. 决策者最为关注和需要输出的要素一般被处理成 <strong>L 变量</strong>。<br>c. 在反馈控制回路中，<strong>两个 L 变量或两个 R 变量不能直接相连</strong>。<br>d. 为降低系统的阶次，应<strong>尽可能减少回路中 L 变量的个数</strong>；故实际系统描述中辅助（A）变量在数量上一般较多。</div>
    <div class="step">形成子结构及流图。</div>
  </div>
 '''),
 ('dynamo', '🧮 DYNAMO 仿真分析', r'''
  <div class="sec-title">一、基本 DYNAMO 方程（第 20 页，五类）[[考点:dynamo]]</div>
  <table><tr><th>类型</th><th>代号</th><th>原式</th></tr>
    <tr><td>水准方程（L 方程）</td><td>L</td><td><code class="inline">L1·K = L1·J + DT*(RI·JK − RO·JK)</code></td></tr>
    <tr><td>速率方程（R 方程）</td><td>R</td><td><code class="inline">R1·KL = f ( L1·K, A1·K, … )</code></td></tr>
    <tr><td>辅助方程（A 方程）</td><td>A</td><td><code class="inline">A1·K = g ( L1·K, A2·K, R1·JK, … )</code></td></tr>
    <tr><td>常量方程（C 方程）</td><td>C</td><td><code class="inline">C1 = 数值</code></td></tr>
    <tr><td>赋初值方程（N 方程）</td><td>N</td><td><code class="inline">L1 = 数值</code>，或「L1 = L10，L10 = 数值」</td></tr>
  </table>
  <div class="alert alert-blue">时标说明：J 为前一时刻、K 为当前时刻、L 为下一时刻；JK 为 J→K 时段，KL 为 K→L 时段；DT 为仿真步长。</div>
  <div class="sec-title">二、一阶正反馈回路 · 简单人口问题（第 21 页）</div>
  <div class="card"><div class="card-title">原文方程组与输出数据</div>
    <pre class="eq">L   P•K = P•J + DT*PR•JK
N   P = 100
R   PR•KL = C1*P•K
C   C1 = 0.02        （人口年自然增长率 0.02）
P   PR   0   100   2    1   102   2.04   2   104.04   2.0808   ┆</pre>
    <p style="margin-bottom:0">一阶正反馈（简单人口问题）系统输出特性曲线：人口随时间呈增长（原图示）。</p></div>
  <div class="sub-title">库存控制问题完整建模[[考点:inventory-workflow]]</div>
  <div class="flow"><span>文字描述</span><i>→</i><span>因果回路图与流图</span><i>→</i><span>DYNAMO 方程</span><i>→</i><span>手工演算</span><i>→</i><span>输出特性曲线</span></div>
  <div class="sec-title">三、一级负反馈回路 · 简单库存控制（第 22 页）[[考点:first-order-inventory]]</div>
  <div class="card"><div class="card-title">原文方程组与输出数据</div>
    <pre class="eq">L   I•K = I•J + DT*R1•JK
N   I = 1000
R   R1•KL = D•K/Z
A   D•K = Y − I•K
C   Z = 5          （订货调整时间）
C   Y = 6000       （期望库存）
I    D     R1
0   1000   5000   1000
1   2000   4000   800
2   2800   3200   640
┆   ┆     ┆      ┆</pre>
    <p style="margin-bottom:0">一阶负反馈（简单库存控制）系统输出特性曲线：库存量逐步趋向期望库存 6000（原图示）。</p></div>
  <div class="sec-title">四、简单库存控制系统的扩展（第 23–24 页，二阶负反馈）[[考点:second-order-inventory]]</div>
  <div class="card"><div class="card-title">新增要素与方程组</div>
    <p>新增：途中存货量 G、入库量 R2、订货量 R1、库存差额 D、期望库存 Y(6000)、Z(5)、W(10)（交货延迟）；原文图示含两个 (−) 负反馈回路。</p>
    <pre class="eq">L   G•K = G•J + DT*(R1•KL − R2•JK)
L   I•K = I•J + DT*R2•JK
R   R1•KL = D/Z
R   R2•JK = G•K / W
A   D = Y − I•K
C   Y = 6000
C   W = 10, Z = 5
C   I = 1000
C   G = 10000</pre>
    <p style="margin-bottom:0">二阶负反馈系统输出特性曲线（第 24 页图示，标注 6000 与 1000 两条参考线）。</p></div>
  <div class="sec-title">五、测试函数与其他扩展（第 25 页）</div>
  <div class="card"><div class="card-title">原文图示出现的函数与要素</div>
    <div class="flow"><span>Step</span><span>Ramp</span><span>Pulse</span><span>Sin</span><span>Noise</span><span>DELAY</span><span>MAX</span><span>SMOOTH</span></div>
    <p>要素：正常销售（发货）率、订货率、库存量、交（到）货率、销售（发货）率、库存差额、期望库存、平均销售（发货）率；图示标注 T2、T3 等时间点。</p></div>
 '''),
 ('qa', '❓ 重点问答', r'''
  <div class="qa-item"><div class="qa-q" onclick="toggleAns(this)">系统仿真的实质与作用分别是什么？[[考点:simulation]]</div><div class="qa-a"><strong>实质三条：</strong>①对系统问题求数值解的计算技术，尤其当无法通过建立数学模型求解时能有效处理；②人为的试验手段，不依据实际环境，而在作为实际系统映像的系统模型及相应「人造」环境下进行（这是仿真的主要功能）；③可以比较真实地描述系统的运行、演变及发展过程。<strong>作用四条：</strong>仿真过程也是实验与系统收集积累信息的过程（复杂随机问题常是唯一令人满意的信息提供方法）；可对难以建立物理/数学模型的对象系统解决预测、分析、评价问题；可把复杂系统分解成若干子系统；能启发新思想或新策略、暴露隐藏问题。</div></div>
  <div class="qa-item"><div class="qa-q" onclick="toggleAns(this)">SD 结构模型化原理的「四二三一」指什么？[[考点:sd-421]]</div><div class="qa-a"><strong>四个基本要素：</strong>状态、信息、决策、行动；<strong>两个基本变量：</strong>水准变量 L（Level）、速率变量 R（Rate）；<strong>一个基本思想：</strong>反馈控制。（另：研究对象是社会系统，结构特点为抉择性—决策环节、自律性—反馈环节、非线性—延迟环节；SD 把社会系统当作非线性（多重）信息反馈系统来研究。）</div></div>
  <div class="qa-item"><div class="qa-q" onclick="toggleAns(this)">绘制流图时确定变量类型要遵守哪四条原则？[[考点:feedback-diagrams]]</div><div class="qa-a">a. 水准（L）变量是积累变量，可定义在任何时点；速率（R）变量只在一个时段才有意义。b. 决策者最为关注和需要输出的要素一般处理成 L 变量。c. 反馈控制回路中，两个 L 变量或两个 R 变量不能直接相连。d. 为降低系统阶次，应尽可能减少回路中 L 变量个数，因此辅助（A）变量在数量上一般较多。此外绘图程序要求「明确问题及构成要素 → 绘制因果关系图（<strong>一定要形成回路</strong>）→ 确定变量类型 → 形成子结构及流图」。</div></div>
  <div class="qa-item"><div class="qa-q" onclick="toggleAns(this)">写出五类基本 DYNAMO 方程及其形式。[[考点:dynamo]]</div><div class="qa-a">L 水准方程：L1·K = L1·J + DT*(RI·JK − RO·JK)；R 速率方程：R1·KL = f(L1·K, A1·K, …)；A 辅助方程：A1·K = g(L1·K, A2·K, R1·JK, …)；C 常量方程：C1 = 数值；N 赋初值方程：L1 = 数值，或「L1 = L10，L10 = 数值」。</div></div>
  <div class="qa-item"><div class="qa-q" onclick="toggleAns(this)">一阶正反馈（人口）与一阶负反馈（库存）在方程与行为上有何区别？</div><div class="qa-a"><strong>正反馈人口：</strong>N P=100、C C1=0.02、R PR·KL=C1*P·K、L P·K=P·J+DT*PR·JK；增长率与当前人口成正比，输出数据 100 → 102 → 104.04 持续增长，PR 2 → 2.04 → 2.0808。<strong>负反馈库存：</strong>N I=1000、C Y=6000、C Z=5、A D·K=Y−I·K、R R1·KL=D·K/Z、L I·K=I·J+DT*R1·JK；订货量取决于「期望库存与实际的差额」，输出 1000 → 2000 → 2800，差额 5000 → 4000 → 3200、订货 1000 → 800 → 640，逐步趋向目标。</div></div>
  <div class="qa-item"><div class="qa-q" onclick="toggleAns(this)">从一阶库存模型扩展到二阶模型，新增了哪些变量与方程？[[考点:second-order-inventory]]</div><div class="qa-a">新增途中存货量 G（水准变量）、入库量 R2（速率变量）、交货延迟参数 W=10，初值 C G=10000。方程：L G·K=G·J+DT*(R1·KL−R2·JK)；L I·K=I·J+DT*R2·JK；R R1·KL=D/Z；R R2·JK=G·K/W；A D=Y−I·K；C Y=6000；C W=10, Z=5；C I=1000；C G=10000。系统由一阶变为<strong>二阶负反馈</strong>。</div></div>
 '''),
 ('practice', '✏️ 练习题', r'''
  <div class="pq-item"><div class="pq-q" onclick="toggleAns(this)"><div class="pq-num">1</div><div>填空：SD 的四个基本要素是 ______、______、______、______；两个基本变量是 ______ 和 ______；一个基本思想是 ______。[[考点:sd-421]]</div></div><div class="pq-a"><span class="ans-tag">参考答案</span>状态、信息、决策、行动；水准变量 L（Level）、速率变量 R（Rate）；反馈控制。</div></div>
  <div class="pq-item"><div class="pq-q" onclick="toggleAns(this)"><div class="pq-num">2</div><div>列举社会系统的三个结构特点及其对应的环节。</div></div><div class="pq-a"><span class="ans-tag">参考答案</span>抉择性—具有决策环节（人、信息）；自律性—具有反馈环节；非线性—具有延迟环节。</div></div>
  <div class="pq-item"><div class="pq-q" onclick="toggleAns(this)"><div class="pq-num">3</div><div>写出五类 DYNAMO 方程的代号与一个例子。[[考点:dynamo]]</div></div><div class="pq-a"><span class="ans-tag">参考答案</span>L：L1·K=L1·J+DT*(RI·JK−RO·JK)；R：R1·KL=f(L1·K,A1·K,…)；A：A1·K=g(L1·K,A2·K,R1·JK,…)；C：C1=数值；N：L1=数值。</div></div>
  <div class="pq-item"><div class="pq-q" onclick="toggleAns(this)"><div class="pq-num">4</div><div>默写简单人口问题（一阶正反馈）的完整方程组与前几步输出数据。</div></div><div class="pq-a"><span class="ans-tag">参考答案</span>L P·K=P·J+DT*PR·JK；N P=100；R PR·KL=C1*P·K；C C1=0.02。输出：0 时刻 P=100、PR=2；1 时刻 P=102、PR=2.04；2 时刻 P=104.04、PR=2.0808。</div></div>
  <div class="pq-item"><div class="pq-q" onclick="toggleAns(this)"><div class="pq-num">5</div><div>默写简单库存控制（一阶负反馈）的完整方程组与前三步数据。[[考点:first-order-inventory]]</div></div><div class="pq-a"><span class="ans-tag">参考答案</span>L I·K=I·J+DT*R1·JK；N I=1000；R R1·KL=D·K/Z；A D·K=Y−I·K；C Z=5；C Y=6000。数据：0 时刻 I=1000、D=5000、R1=1000；1 时刻 I=2000、D=4000、R1=800；2 时刻 I=2800、D=3200、R1=640。</div></div>
  <div class="pq-item"><div class="pq-q" onclick="toggleAns(this)"><div class="pq-num">6</div><div>流图有哪七类符号？流图绘制程序分哪四步？[[考点:feedback-diagrams]]</div></div><div class="pq-a"><span class="ans-tag">参考答案</span>七类：①流（实物流/信息流）、②速率变量、③水准变量、④辅助变量、⑤参数（量）（常量/初值）、⑥源与洞、⑦信息的取出。四步：明确问题及其构成要素；绘制因果关系图（一定要形成回路）；确定变量类型（L/R/A，遵守 a–d 四原则）；形成子结构及流图。</div></div>
  <div class="pq-item"><div class="pq-q" onclick="toggleAns(this)"><div class="pq-num">7</div><div>系统仿真方法分哪两大类？社会经济/管理系统仿真还有哪些特殊有效的方法？</div></div><div class="pq-a"><span class="ans-tag">参考答案</span>连续系统仿真方法与离散（事件）系统仿真方法；特殊有效方法如系统动力学方法、蒙特卡洛方法等。</div></div>
  <div class="pq-item"><div class="pq-q" onclick="toggleAns(this)"><div class="pq-num">8</div><div>第 25 页出现了哪些测试函数？</div></div><div class="pq-a"><span class="ans-tag">参考答案</span>Step、Ramp、Pulse、Sin、Noise，以及 DELAY、MAX、SMOOTH。（原文为图示文字）</div></div>
 '''),
 ('keypoints', '⭐ 重难点', r'''
  <div class="sec-title">高频考点</div>
  <div class="keypoint"><div class="keypoint-num">1</div><div class="keypoint-body"><strong>「四二三一」</strong>[[考点:sd-421]]：四个基本要素、两个基本变量、三个结构特点、一个基本思想；再加「非线性（多重）信息反馈系统」这一核心判断。</div></div>
  <div class="keypoint"><div class="keypoint-num blue">2</div><div class="keypoint-body"><strong>流图绘制四原则 a–d</strong>[[考点:feedback-diagrams]]，尤其「两个 L 或两个 R 不能直接相连」「尽可能减少 L 变量个数」是判断题常客。</div></div>
  <div class="keypoint"><div class="keypoint-num gold">3</div><div class="keypoint-body"><strong>五类 DYNAMO 方程</strong>[[考点:dynamo]]要能默写，并能把人口、库存两个例子中的方程对号入座。</div></div>
  <div class="keypoint"><div class="keypoint-num green">4</div><div class="keypoint-body"><strong>正反馈 vs 负反馈行为差异</strong>：正反馈持续增长（人口 100→102→104.04），负反馈趋向目标（库存 1000→2000→2800，差额递减）。</div></div>
  <div class="sec-title">易混点辨析</div>
  <table><tr><th>易混</th><th>辨析</th></tr>
    <tr><td>L 变量 vs R 变量</td><td>L 是积累变量、可定义在任何时点；R 只在一个时段才有意义。决策者最关注/需输出的要素一般设为 L。</td></tr>
    <tr><td>因果关系图 vs 流图</td><td>因果图只表达因果箭/链/回路；流图要区分 L/R/A 变量、参数、源与洞、信息取出等七类符号，是可编程仿真的结构模型。</td></tr>
    <tr><td>一阶 vs 二阶负反馈</td><td>一阶只有一个水准变量 I；二阶扩展增加途中存货量 G 与入库速率 R2、延迟 W，形成两个负反馈回路。</td></tr>
    <tr><td>连续 vs 离散仿真</td><td>因两类系统数学模型差别大而划分；系统动力学属于在此基础上的特殊有效方法，不等于连续仿真本身。</td></tr>
  </table>
 '''),
 ]
},
]
