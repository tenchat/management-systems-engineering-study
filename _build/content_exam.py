# -*- coding: utf-8 -*-
"""课程考点星级与必考精讲。

rows 每行：(星级, 考点, 题型, 掌握要求, 考点标记 ID)
notes 为该单元的必考精讲 HTML 片段，由生成器注入「🎯 考点星级」标签。
"""

EXAM_DISTRIBUTION = [
    ('填空题', '10 分', '核心概念挖空；三层结构；SD 的 421 中间两部分'),
    ('判断题', '10 分', '概念常识与案例常识；鱼嘴、飞沙堰功能；描述可能颠倒'),
    ('问答题', '20 分', '第一图（SA 程序图）；今年分值占比可能提高，考法会变'),
    ('综合题', '30 分', 'ISM 与 SD 两种建模方法'),
    ('论述题', '30 分', '系统概念与系统思想、以人为本、方法论比较'),
]

EXAM_LEGEND = [
    ('★★★', '必考核心', '论述、综合、填空高频，必须能默写与运用'),
    ('★★', '重点掌握', '简答、判断，要求表述准确'),
    ('★', '了解', '常识与背景，能辨识即可'),
]

EXAM_MAP = {

1: {
 'rows': [
   ('★★★', '泡茶工程经验总结七步', '填空 / 简答', '确定问题 → 目标分析 → 需求分析 → 方案策划 → 系统分析 → 决策建议 → 方案实施，完整默写', 'tea-seven'),
   ('★★★', '系统分析五步主线', '简答 / 论述', '认识问题、综合方案、系统评价、决策这一主线与后续各讲的关系', 'sa-five'),
   ('★★', '华罗庚泡茶问题 19 分方案', '填空 / 判断', '工序列表、并行统筹与工序图法，最优总时间 19 分', 'tea-plan'),
   ('★★', '产品结构优化线性规划模型', '计算', '10x₁ + 18x₂ 目标函数与约束的建立、方案比较', 'linear-programming'),
   ('★', '工程与管理系统工程的区分', '了解', '技术型复杂系统与社会经济系统的对象差异', 'engineering-scope'),
 ],
 'notes': r'''
  <div class="sec-title">泡茶工程经验总结七步[[考点:tea-seven]]</div>
  <div class="flow"><span>确定问题</span><i>→</i><span>目标分析</span><i>→</i><span>需求分析</span><i>→</i><span>方案策划</span><i>→</i><span>系统分析</span><i>→</i><span>决策建议</span><i>→</i><span>方案实施</span></div>
  <div class="card"><p>系统原理：最优化、并行统筹、工序图法。七步以最小案例完整演示了「认识问题 → 综合方案 → 系统评价 → 决策」的系统分析主线，第四讲的 SA 程序图是这一主线的展开。</p></div>
  <div class="formula-box"><div class="formula-name">系统分析五步（方案比较）[[考点:sa-five]]</div><div class="formula-body">明确问题 → 拟定备选方案 → 统计、计算、比较 → 评价 → 决策建议</div></div>
 ''',
},

2: {
 'rows': [
   ('★★★', '系统的定义与对系统的理解', '论述 / 填空', '面对复杂事物第一反应视为系统，并说明如何理解与拆解', 'system-definition'),
   ('★★★', '系统的六大属性', '填空 / 简答', '逐条默写，能结合实例判断', 'six-properties'),
   ('★★★', '系统结构与功能的关系', '论述 / 判断', '功能对结构有极大依赖性又存在相对独立性；结构改变而要素不变', 'structure-function'),
   ('★★★', '田忌赛马与丁渭修宫', '论述 / 判断', '马阵 A 与马阵 B 的 0:3 与 2:1；一举三役济、省费以亿万计', 'historical-cases'),
   ('★★★', '系统思想演变三阶段', '简答 / 论述', '经验 → 哲学 → 科学；古代朴素唯物主义 → 形而上学 → 辩证唯物主义；思辨 → 定性 → 定量', 'thought-stages'),
   ('★★', '系统分类', '填空 / 判断', '按规模分小型、中型、大型、巨型；简单系统与复杂系统、简单巨系统、复杂巨系统', 'system-types'),
   ('★★', '系统思维与传统思维五点区别', '简答', '从总体到局部、先见森林再见树木等对照', 'thinking-comparison'),
   ('★', '人与自然关系的演变、支点与杠杆', '了解', '技术改造自然并反向作用于人类', 'nature'),
 ],
 'notes': r'''
  <div class="sec-title">系统的结构与功能[[考点:structure-function]]</div>
  <div class="concept-grid">
    <div class="concept-item"><div class="term">系统的结构</div><div class="def">系统诸要素相互联系与作用的内在组织方式，或称<em>内部的秩序</em>。</div></div>
    <div class="concept-item"><div class="term">系统的功能</div><div class="def">系统同环境相互联系与作用的外在活动形式，或称<em>外部的秩序</em>。</div></div>
  </div>
  <div class="alert alert-red"><strong>核心结论：</strong>系统的功能对其结构有着极大依赖性，同时又存在相对独立性。田忌与齐王赛马中，马的数量和质量都没改变，只改变出场顺序，结果由 0:3 变为 2:1——启示是要不断变阵、改变结构。</div>
  <div class="sec-title">田忌赛马的两种马阵[[考点:historical-cases]]</div>
  <table><tr><th>马阵</th><th>齐王出场</th><th>田忌出场</th><th>结果</th></tr>
    <tr><td>A</td><td>上马 1、中马 1、下马 1</td><td>上马 2、中马 2、下马 2</td><td>0 : 3</td></tr>
    <tr><td>B</td><td>上马 1、中马 1、下马 1</td><td>下马 2、上马 2、中马 2</td><td>2 : 1</td></tr>
  </table>
  <div class="sec-title">丁渭修宫：三个难题一个方案[[考点:historical-cases]]</div>
  <div class="card"><p>北宋真宗时期皇宫失火，丁渭主持修复，面临三大难题：如何就近取土烧砖、如何运输建筑材料、如何清理废墟。</p>
    <ol class="styled"><li>挖路取土就近烧砖，引河水形成水路。</li><li>利用水路运输大型建筑材料。</li><li>填沟复路处理废墟。</li></ol>
    <p>三个环节环环紧扣、巧妙结合，可谓<strong>一举三役济</strong>、<strong>省费以亿万计</strong>。分别解决三个难题，成本与工期都会大幅增加。</p></div>
  <div class="sec-title">系统思想的三条演化线[[考点:thought-stages]]</div>
  <div class="flow"><span>经验</span><i>→</i><span>哲学</span><i>→</i><span>科学</span></div>
  <div class="flow"><span>古代朴素唯物主义</span><i>→</i><span>形而上学</span><i>→</i><span>辩证唯物主义</span></div>
  <div class="flow"><span>思辨</span><i>→</i><span>定性</span><i>→</i><span>定量</span></div>
  <div class="card"><p>系统思想是进行分析与综合的辩证思维工具：在辩证唯物主义那里取得了哲学的表达形式，在运筹学等科学那里取得了定量表述形式，在系统工程那里获得了丰富的实践内容。电子计算机为定量化系统思想的实际应用提供了计算工具。</p></div>
 ''',
},

3: {
 'rows': [
   ('★★★', '系统工程的定义', '填空 / 简答 / 论述', '必考，需准确掌握综合定义与四家定义', 'engineering-definition'),
   ('★★★', '老三论与人物对应', '填空 / 判断', '维纳—控制论、香农—信息论、贝塔朗菲—系统论，均为 1948 年', 'three-theories'),
   ('★★★', '以人为中心', '论述', '系统中的人是最重要的要素；AI 时代使用者不同导致结果不同', 'human-centered'),
   ('★★★', '三个典型案例的观点', '判断', '贝尔实验室、曼哈顿计划、阿波罗登月计划', 'three-cases'),
   ('★★', '社会经济系统的规律和特点', '简答 / 填空', '遵循因果规律、多重反馈、反直观性、时滞效应、不适合直接试验', 'social-systems'),
   ('★★', '系统工程的学科性质与基本观点', '简答', '研究内容特点、整体性与综合性观点', 'discipline'),
   ('★', '产生与发展三阶段、NASA 分级综合计划管理', '了解', '背景性常识', 'development'),
 ],
 'notes': r'''
  <div class="sec-title">1948 年三论与人物对应[[考点:three-theories]]</div>
  <table><tr><th>人物</th><th>理论</th><th>核心内容</th></tr>
    <tr><td>维纳</td><td>控制论 Cybernetics</td><td>《控制论——或关于在动物和机器中控制和通信的科学》，指出信息（通信）和反馈（控制）的普遍性，以及在生命、机器和社会现象中的普遍存在</td></tr>
    <tr><td>香农</td><td>信息论 Information theory</td><td>《通信的数学理论》，提出信源编码定理等三个定律，奠定了狭义信息论</td></tr>
    <tr><td>贝塔朗菲</td><td>系统论 Systems theory</td><td>讲授 General system theory，提出系统的整体观念，包括开放性、自组织性、复杂性、整体性关联性</td></tr>
  </table>
  <div class="alert alert-blue">三者均为 1948 年。系统理论在管理科学和工程实践中的进一步应用，推动了系统工程学的创立和发展。</div>
  <div class="sec-title">以人为中心[[考点:human-centered]]</div>
  <div class="card"><p>大规模复杂系统以工程能力为对象，<strong>系统中的人是最重要的要素，强调以人为中心</strong>。社会经济系统是现实世界中最复杂的系统之一，人是该类系统中的主体要素。</p>
    <p>即使在 AI 高度发达的今天，人依然是最为重要的要素：同一个任务由不同使用者操作，给出的要求不同，AI 辅助得到的结果也不同，体现人类中心的重要性。</p></div>
  <div class="sec-title">社会经济系统的规律与特点[[考点:social-systems]]</div>
  <div class="card"><ul class="styled">
    <li>遵循因果规律</li><li>具有多重反馈</li><li>存在反直观性</li><li>存在时滞（延迟）效应</li><li>不适合做直接试验</li>
  </ul></div>
  <div class="sec-title">三个典型案例的判断点[[考点:three-cases]]</div>
  <table><tr><th>案例</th><th>系统工程含义</th></tr>
    <tr><td>贝尔电话实验室</td><td>基础研究与工程组织结合，工业实验室的创新机制</td></tr>
    <tr><td>曼哈顿计划</td><td>大规模复杂工程的组织、协同与系统管理</td></tr>
    <tr><td>阿波罗登月计划</td><td>巨型系统的分级综合计划管理与整体协调</td></tr>
  </table>
 ''',
},

4: {
 'rows': [
   ('★★★', '霍尔三维结构：逻辑维与时间维', '填空 / 简答 / 论述', '最核心的两个维度，能默画；七步骤与阶段对应', 'hall'),
   ('★★★', '切克兰德方法论与霍尔的相同点、不同点', '简答 / 论述', '流程图要素与运行逻辑；对比记忆', 'checkland'),
   ('★★★', 'SA 程序图（第一图）', '简答', '认识问题 → 探寻目标 → 综合方案 → 模型化 → 仿真分析 → 系统评价 → 优化或决策，含 Y/N 反馈；今年分值可能提高', 'sa-diagram'),
   ('★★★', 'SA 的概念、要素、特点与原则', '简答 / 论述', 'SA 是 SE 的核心内容；五条特点原则', 'sa-principles'),
   ('★★', '笛卡儿方法论四步骤', '判断 / 了解', '怀疑一切、分解、由简到繁、综合检验；不考问答题但观点要清楚', 'descartes'),
   ('★★★', '系统评价的概念与 5W1H 框架', '填空 / 简答', '对系统方案满足系统目标程度的综合分析及判定；评价对象、主体、目的、时期、地点、方法', 'evaluation-framework'),
   ('★★★', '系统评价的四条原则', '简答 / 判断', '客观性、方案可比性、指标成系统、符合国家及行业政策', 'evaluation-principles'),
   ('★★', '初步 SA 的 5W1H 与三个必须环节', '简答', '认识问题、综合方案、系统评价必须；环境分析贯穿全过程', 'initial-sa'),
   ('★', '麦肯锡七步成诗与案例', '了解', '应用背景', 'mckinsey'),
 ],
 'notes': r'''
  <div class="sec-title">SA 程序图（第一图）[[考点:sa-diagram]]</div>
  <div class="flow"><span>认识问题</span><i>→</i><span>探寻目标</span><i>→</i><span>综合方案</span><i>→</i><span>模型化</span><i>→</i><span>仿真分析</span><i>→</i><span>系统评价</span><i>→</i><span>优化或决策</span></div>
  <div class="card"><p>决策点带 <strong>Y / N</strong> 反馈回路；全程分<strong>初步 SA → 规范分析 → 综合分析</strong>三段。有些过程可以跳过，但<strong>认识问题、综合方案、系统评价是必须的环节</strong>。该图为全课程提供基本的逻辑框架。</p></div>
  <div class="sec-title">SA 程序图的理解要点[[考点:initial-sa]]</div>
  <div class="steps">
    <div class="step">重视做好初步 SA，<strong>5W1H</strong>（What / Why / Who / Where / When / How）是做好这段工作的基本线索。</div>
    <div class="step">规范分析中一般需建立<strong>结构模型、数学模型或仿真模型</strong>。</div>
    <div class="step">方案变化轨迹：<strong>可行方案 → 非劣方案 → 经排序的非劣方案</strong>（选择性方案）。</div>
    <div class="step"><strong>环境分析贯穿 SA 全过程</strong>，十分重要且必不可少。</div>
    <div class="step">管理应用中并不一定要遍历每个具体过程，须判断哪些环节必不可少。</div>
  </div>
  <div class="sec-title">SA 的定义、要素与特点原则[[考点:sa-principles]]</div>
  <div class="card"><p><strong>SA 的定义：</strong>在对系统问题现状及目标充分挖掘的基础上，运用建模及预测、优化、仿真、评价等方法，对系统的有关方面进行定性与定量相结合的分析，为决策者选择满意的系统方案提供决策依据的分析研究过程。SA 是 SE 的核心内容、分析过程和基本方法。</p>
    <p><strong>SA 六要素：</strong>问题（对象系统、现实与目标之间的差距）、目的及目标（目的唯一、目标可多个）、方案、模型（结构、数学、仿真）、评价（费用和效益、评价标准）、决策者（受益者和拥有者）。</p></div>
  <table><tr><th>序号</th><th>系统分析的特点及原则</th></tr>
    <tr><td>1</td><td>问题导向</td></tr>
    <tr><td>2</td><td>以整体为目标（全面、重点）</td></tr>
    <tr><td>3</td><td>多方案模型分析和选「优」</td></tr>
    <tr><td>4</td><td>定量分析与定性分析相结合</td></tr>
    <tr><td>5</td><td>多次反复进行（多次反馈）</td></tr>
  </table>
  <div class="sec-title">霍尔三维结构：逻辑维与时间维[[考点:hall]]</div>
  <div class="alert alert-red">逻辑维与<strong>时间维</strong>是霍尔三维结构中最核心的两个维度，考试高频，要求能清晰识别其结构特征。</div>
  <div class="concept-grid">
    <div class="concept-item"><div class="term">时间维</div><div class="def">从规划到更新的阶段序列：规划阶段、方案阶段、研制阶段、生产阶段、运行阶段、更新阶段。</div></div>
    <div class="concept-item"><div class="term">逻辑维</div><div class="def">每个阶段内的工作步骤：明确问题、确定目标、系统综合、系统分析、方案优化、决策、实施计划。</div></div>
  </div>
  <div class="sec-title">霍尔三维结构与切克兰德方法论的异同[[考点:checkland]]</div>
  <div class="card"><p>两者均为系统工程方法论，都是<strong>问题导向</strong>，具有相应的逻辑过程即注重程序及阶段。</p></div>
  <table><tr><th>不同点</th><th>霍尔三维结构</th><th>切克兰德方法论</th></tr>
    <tr><td>（1）领域 · 研究对象</td><td>主要以工程系统为研究对象</td><td>更适合对社会经济和经营管理等「软」系统问题的研究</td></tr>
    <tr><td>（2）核心 · 核心内容</td><td>优化分析</td><td>比较学习</td></tr>
    <tr><td>（3）基本方法</td><td>更多关注定量分析方法</td><td>比较强调定性或定性与定量的有机结合</td></tr>
  </table>
  <div class="alert alert-red">切克兰德方法论的核心不是最优化，而是<strong>调查、比较 / 学习</strong>。</div>
  <div class="sec-title">笛卡儿方法论四步骤[[考点:descartes]]</div>
  <div class="steps">
    <div class="step">永远不接受任何自己不清楚的真理，尽量避免鲁莽和偏见；只要没有经过自己切身体会，不管有什么权威结论，都可以怀疑——「怀疑一切」。</div>
    <div class="step">将要研究的复杂问题尽量分解为多个比较简单的小问题，一个一个分开解决。</div>
    <div class="step">将这些小问题从简单到复杂排列，先从容易解决的问题着手。</div>
    <div class="step">所有问题解决后再综合起来检验，看是否完全、是否将问题彻底解决。</div>
  </div>
  <div class="sec-title">系统评价（评价 → 价值）[[考点:evaluation-framework]]</div>
  <div class="card"><p>系统评价是对<strong>系统方案满足系统目标程度</strong>的综合分析及判定，处于 SA 程序图的综合分析部分。</p></div>
  <div class="sec-title">系统评价的 5W1H[[考点:evaluation-framework]]</div>
  <table><tr><th>要素</th><th>内容</th></tr>
    <tr><td>评价对象（What）</td><td>接受评价的事物、行为或对象系统</td></tr>
    <tr><td>评价主体（Who）</td><td>评定对象系统价值大小的个人或集体；评价主体受个人性格特点、当时环境、评价对象性质以及对未来的展望等因素影响</td></tr>
    <tr><td>评价目的（Why）</td><td>系统评价所要解决的问题和所能发挥的作用；是方案期望达到的指标，包括政策指标、技术指标、经济指标、社会指标、进度指标等</td></tr>
    <tr><td>评价时期（When）</td><td>系统评价在系统开发全过程中所处的阶段；企业开发新产品（项目）分为期初评价、期中评价、期末评价、跟踪评价</td></tr>
    <tr><td>评价地点（Where）</td><td>评价对象和评价主体所处的环境条件，主要指评价主体的立场（角度和高度）</td></tr>
    <tr><td>评价方法（How）</td><td>关联矩阵法（原理性方法）、层次分析法（评价要素多层次分布）、模糊综合评判法（多评价主体）</td></tr>
  </table>
  <div class="sec-title">效用与效用曲线</div>
  <div class="card"><p><strong>效用</strong>：某主体对某种利益和损失所独有的感觉及反应。效用值与损益值（货币单位）间的对应关系可用<strong>效用曲线</strong>来描述，图中标出 Ⅰ、Ⅱ、Ⅲ 三类曲线与 M 点。</p></div>
  <div class="sec-title">系统评价的原则[[考点:evaluation-principles]]</div>
  <table><tr><th>序号</th><th>原则</th></tr>
    <tr><td>1</td><td>保证评价的客观性</td></tr>
    <tr><td>2</td><td>保证方案的可比性</td></tr>
    <tr><td>3</td><td>评价指标要成系统</td></tr>
    <tr><td>4</td><td>评价指标符合国家及行业政策</td></tr>
  </table>
 ''',
},

5: {
 'rows': [
   ('★★★', 'ISM 完整流程与矩阵运算', '综合 30 分', '邻接矩阵 → 可达矩阵 → 区域划分 → 级位划分 → 骨架矩阵 → 多级递阶有向图', 'ism-workflow'),
   ('★★★', '常用模型三类：结构模型、数学模型、仿真模型', '填空', '必须能准确填出，是最易失分的填空题', 'common-models'),
   ('★★★', '建立模型的一般过程八条', '简答', '答出五条且逻辑自洽即可，不要求死记全部条目', 'modeling-process'),
   ('★★★', '结构模型化中的矩阵运算', '综合 / 填空', '布尔运算、推移律、可达矩阵 M=(A+I)ᵏ、区域与级位划分规则', 'matrix-operations'),
   ('★★', '结构模型的定义与模型化', '简答', '定性表示要素间本质上的相互依赖、相互制约和关联', 'structural-model'),
   ('★★', '级位划分与递阶结构图绘制', '综合', '第 1 级 / 第 2 级 / 第 3 级，能按矩阵画有向弧', 'levels-and-diagram'),
   ('★★', 'ISM 实用方法与规范方法', '综合', '实物化方法与回路法两种解题路径任选其一', 'ism-methods'),
   ('★', '模型的分类与特征', '了解', '类比、仿真、形象、符号、概念', 'model-types'),
 ],
 'notes': r'''
  <div class="sec-title">三类最常用模型[[考点:common-models]]</div>
  <div class="concept-grid">
    <div class="concept-item"><div class="term">结构模型</div><div class="def">定性表示系统构成要素以及它们之间存在的本质上相互依赖、相互制约和关联情况的模型。</div></div>
    <div class="concept-item"><div class="term">数学模型</div><div class="def">用数量关系与方程描述系统要素及行为过程的模型。</div></div>
    <div class="concept-item"><div class="term">仿真模型</div><div class="def">能描述系统结构或行为过程、具有一定逻辑关系或数量关系，可在计算机上试验的模型。</div></div>
  </div>
  <div class="card"><p>模型是对现实系统抽象表达的结果，应能反映出系统某个方面的组成部分（要素）及其相互关系；模型化即构建系统模型的过程及方法，兼顾真实性（现实性）和易处理性。</p></div>
  <div class="sec-title">建立模型的一般过程（八条）[[考点:modeling-process]]</div>
  <div class="steps">
    <div class="step">明确建模目的和要求。</div>
    <div class="step">弄清系统或子系统中的主要因素及其相互关系。</div>
    <div class="step">选择模型方法。</div>
    <div class="step">确定模型结构。</div>
    <div class="step">估计模型参数。</div>
    <div class="step">模型试运行。</div>
    <div class="step">对模型进行实验研究。</div>
    <div class="step">对模型进行必要修正。</div>
  </div>
  <div class="alert alert-gold">评分要求：<strong>逻辑自洽地答出五条</strong>即可，不要求死记全部条目。</div>
  <div class="sec-title">ISM 主线与矩阵运算[[考点:ism-workflow]]</div>
  <div class="flow"><span>邻接矩阵 A</span><i>→</i><span>可达矩阵 M = (A+I)ᵏ</span><i>→</i><span>区域划分</span><i>→</i><span>级位划分</span><i>→</i><span>骨架矩阵</span><i>→</i><span>多级递阶有向图</span></div>
  <div class="formula-box"><div class="formula-name">布尔运算规则与推移律[[考点:matrix-operations]]</div><div class="formula-body">0 + 0 = 0，0 + 1 = 1，1 + 1 = 1；0 × 0 = 0，0 × 1 = 0，1 × 1 = 1
(A + I) ≠ (A + I)² ≠ … ≠ (A + I)ᵏ = (A + I)ᵏ⁺¹ = M</div><div class="formula-note">I 为单位矩阵，k 由推移律确定；M 即可达矩阵。</div></div>
  <div class="card"><p>级位划分是建立多级递阶结构模型的关键工作：确定某区域内各要素所处层次地位。绘制多级递阶有向图时，把所有要素按已有层次排列，再按骨架矩阵中两方框交汇处的「1」画出不同层次要素间直接联系的有向弧。</p></div>
 ''',
},

6: {
 'rows': [
   ('★★★', 'SD 的 421 结构', '填空 10 分', '四个基本要素、两个基本变量、一个基本思想；中间两部分是挖空重点', 'sd-421'),
   ('★★★', '库存控制问题完整建模', '综合 30 分', '文字描述 → 因果回路图 / 流图 → DYNAMO 方程 → 手工演算 → 输出特性曲线', 'inventory-workflow'),
   ('★★★', '系统仿真的基本概念与作用', '概念题 / 判断', '根据系统分析目的建立仿真模型并试验或定量分析', 'simulation'),
   ('★★★', 'DYNAMO 五类方程', '填空 / 综合', 'L、R、A、C、N 方程与 J / K / JK / KL 时标', 'dynamo'),
   ('★★', '一阶负反馈库存方程组与数值演算', '综合', 'Y=6000、Z=5、I=1000 的递推', 'first-order-inventory'),
   ('★★', '二阶负反馈扩展方程组', '综合', '途中存货量 G、入库量 R2、W=10、G=10000', 'second-order-inventory'),
   ('★★', '因果关系图、流图符号与正负反馈', '简答', '因果箭 → 因果链 → 因果（反馈）回路', 'feedback-diagrams'),
   ('★', 'SD 的由来与发展', '了解', 'Forrester 与 ID / UD / WD 系列', 'sd-history'),
 ],
 'notes': r'''
  <div class="sec-title">SD 结构模型化原理：421[[考点:sd-421]]</div>
  <div class="alert alert-red"><strong>填空题挖空重点。</strong>四个基本要素、两个基本变量、一个基本思想，中间的层次最容易被挖去。</div>
  <table><tr><th>层次</th><th>内容</th></tr>
    <tr><td><span class="star s3">4</span> 四个基本要素</td><td>状态、信息、决策、行动</td></tr>
    <tr><td><span class="star s3">2</span> 两个基本变量</td><td>水准变量（L）、速率变量（R）</td></tr>
    <tr><td><span class="star s3">1</span> 一个基本思想</td><td>反馈控制</td></tr>
  </table>
  <div class="card"><p>速率变量联结决策与行动，水准变量反映系统状态，信息把状态带回决策环节，四者构成反馈回路。SD 把社会系统当作非线性（多重）信息反馈系统来研究；其结构特点为<strong>抉择性</strong>（具有决策环节）、<strong>自律性</strong>（具有反馈环节）、<strong>非线性</strong>（具有延迟环节）。</p></div>
  <div class="sec-title">系统仿真的基本概念[[考点:simulation]]</div>
  <div class="card"><p>所谓系统仿真，就是根据系统分析的目的，在分析系统各要素性质及其相互关系的基础上，建立能描述系统结构或行为过程的、且具有一定逻辑关系或数量关系的仿真模型，据此进行试验或定量分析，以获得正确决策所需的各种信息。</p>
    <p>系统仿真的基本方法是建立系统的结构模型和量化分析模型，并将其转换为适合在计算机上编程的仿真模型，然后对模型进行仿真实验。连续系统仿真方法与离散（事件）系统仿真方法是两大基本类别。</p></div>
  <div class="sec-title">库存控制问题：从描述到曲线[[考点:inventory-workflow]]</div>
  <div class="steps">
    <div class="step">从文字描述提取要素：库存量 I、期望库存 Y、库存差额 D、订货量 R1、订货调整时间 Z。</div>
    <div class="step">画出因果回路图与流图：库存量 ↑ → 库存差额 ↓ → 订货量 ↓ → 库存量 ↑，构成负反馈回路。</div>
    <div class="step">按流图写出 DYNAMO 方程。</div>
    <div class="step">代入初值与常量逐步手工演算，列出时刻、库存量、差额、订货量的递推表。</div>
    <div class="step">按演算结果绘制一阶负反馈系统输出特性曲线（趋近期望库存 Y）。</div>
  </div>
  <div class="formula-box"><div class="formula-name">一阶负反馈（简单库存控制）DYNAMO 方程[[考点:first-order-inventory]]</div><div class="formula-body">L  I·K = I·J + DT * R1·JK
R  R1·KL = D·K / Z
A  D·K = Y − I·K
C  Z = 5
C  Y = 6000
N  I = 1000</div><div class="formula-note">I 库存量，D 库存差额，R1 订货量，Y 期望库存，Z 订货调整时间。</div></div>
  <table><tr><th>时刻</th><th>库存量 I</th><th>库存差额 D</th><th>订货量 R1</th></tr>
    <tr><td>0</td><td>1000</td><td>5000</td><td>1000</td></tr>
    <tr><td>1</td><td>2000</td><td>4000</td><td>800</td></tr>
    <tr><td>2</td><td>2800</td><td>3200</td><td>640</td></tr>
  </table>
  <div class="sec-title">二阶负反馈扩展（途中存货量）[[考点:second-order-inventory]]</div>
  <div class="formula-box"><div class="formula-name">扩展后的完整方程组</div><div class="formula-body">L  G·K = G·J + DT * (R1·KL − R2·JK)
L  I·K = I·J + DT * R2·JK
R  R1·KL = D / Z
R  R2·JK = G·K / W
A  D = Y − I·K
C  Y = 6000
C  W = 10 , Z = 5
C  I = 1000
C  G = 10000</div><div class="formula-note">新增水准量 G（途中存货量）与速率量 R2（入库量），输出特性曲线变为二阶负反馈系统输出特性曲线。</div></div>
  <div class="sec-title">DYNAMO 五类方程与时标[[考点:dynamo]]</div>
  <table><tr><th>类别</th><th>方程形式</th><th>含义</th></tr>
    <tr><td>L 水准方程</td><td>L1·K = L1·J + DT * (RI·JK − RO·JK)</td><td>由前一时刻状态累加流入流出</td></tr>
    <tr><td>R 速率方程</td><td>R1·KL = f(L1·K, A1·K, …)</td><td>决定下一区间的流率</td></tr>
    <tr><td>A 辅助方程</td><td>A1·K = g(L1·K, A2·K, R1·JK, …)</td><td>中间变量</td></tr>
    <tr><td>C 常量方程</td><td>C1 = 数值</td><td>参数</td></tr>
    <tr><td>N 赋初值方程</td><td>L1 = 数值</td><td>水准变量初值</td></tr>
  </table>
  <div class="card"><p>J 为前一时刻、K 为当前时刻、JK 为上一区间、KL 为下一区间、DT 为计算间隔。考试要求能由文字描述现场列方程并作基本演算。</p></div>
 ''',
},

7: {
 'rows': [
   ('★★', '曼哈顿计划中的系统工程观点', '判断', '案例常识，描述可能被颠倒', 'manhattan-view'),
   ('★★', '大规模复杂工程的组织与协调', '简答', '系统整体性、并行与集成', 'coordination'),
   ('★', '时间线、人物与关键数字', '了解', '背景性常识', 'manhattan-facts'),
 ],
 'notes': r'''
  <div class="card"><p>判断题多来自课程案例中的常识内容，不会刻意出偏题，但可能存在描述颠倒的情况；案例中「谁、做了什么、体现哪条系统思想」是判断点。</p></div>
 ''',
},

8: {
 'rows': [
   ('★★', '贝尔实验室与香农信息论', '判断 / 简答', '工业实验室的创新机制与信息论的诞生', 'bell-information'),
   ('★★', '案例中的系统工程观点', '判断', '案例常识，描述可能颠倒', 'bell-view'),
   ('★', '成果年表与关键数字', '了解', '背景性常识', 'bell-facts'),
 ],
 'notes': r'''
  <div class="card"><p>1948 年香农在贝尔实验室完成《通信的数学理论》，正式开创信息论这一研究领域：用数学语言完成信息的概念定义，明确噪声信道下的信息传输机制，推动信息论发展为独立的通信学科，从粗糙的定性研究迈入精准的定量分析阶段。</p></div>
 ''',
},

9: {
 'rows': [
   ('★★★', '都江堰鱼嘴、飞沙堰、宝瓶口的功能', '判断 10 分', '水利工程常识，注意功能描述被颠倒', 'waterworks'),
   ('★★', '无坝引水、自动调控与 Trade-off', '简答', '结构与功能关系的典型案例', 'design-tradeoff'),
   ('★★', '港珠澳大桥讨论题与 ISM 分组建模', '作业 / 了解', '分组讨论与建模练习', 'group-modeling'),
   ('★', '讨论题要点', '了解', '小组研讨素材', 'discussion'),
 ],
 'notes': r'''
  <div class="sec-title">都江堰三大工程的功能[[考点:waterworks]]</div>
  <table><tr><th>部件</th><th>功能</th></tr>
    <tr><td>鱼嘴</td><td>分水堤，把岷江水分成内江与外江，汛期内江进水量受限</td></tr>
    <tr><td>飞沙堰</td><td>泄洪排沙，把内江多余的洪水和泥沙排入外江</td></tr>
    <tr><td>宝瓶口</td><td>控制进入成都平原的水量，起节制闸作用</td></tr>
  </table>
  <div class="alert alert-gold">判断题常把三者功能对调或颠倒描述；鱼嘴分水、飞沙堰泄洪排沙、宝瓶口控水，三者功能不可互换。</div>
  <div class="card"><p>都江堰以无坝引水实现自动分水、自动排沙、自动调水，体现结构与功能关系、系统整体性与 Trade-off 思想。</p></div>
 ''',
},

10: {
 'rows': [
   ('★★', '翻转课堂汇报范例的要素表与四层分解', '作业参考', '表 4 与分级结果的完整汇报结构', 'flipped-classroom'),
   ('★★', '五篇应用文献的要素清单与层级划分', '了解', '各文研究对象与分级结果', 'paper-models'),
   ('★', '各文共用的 ISM 方法要点', '了解', '作业与课程论文的参照', 'common-methods'),
 ],
 'notes': r'''
  <div class="card"><p>ISM 应用文献的通用主线：确定要素 → 建立邻接矩阵 → 求可达矩阵 → 区域与级位划分 → 绘制递阶结构图 → 解释表层、中层与深层原因并提出对策。综合题要求能独立完成这条主线。</p></div>
 ''',
},

11: {
 'rows': [
   ('★★★', '全站必考核心汇总', '论述 / 综合 / 填空', '系统概念、老三论、霍尔与切克兰德、SA 程序图、系统评价 5W1H、ISM、421、库存控制', 'core-topics'),
   ('★★★', '考试题型与分值分布', '全局', '论述 30 + 综合 30 + 问答 20 + 填空 10 + 判断 10 = 100 分', 'exam-format'),
   ('★★', '名词、公式、模型步骤、年份人物、关键数字', '填空 / 简答', '速查表逐项默写', 'quick-reference'),
   ('★', '综合自测题', '自测', '考前复盘', 'self-test'),
 ],
 'notes': r'''
  <div class="sec-title">得分关键[[考点:exam-format]]</div>
  <div class="alert alert-red"><strong>论述题与综合题合计 60 分</strong>，是得分的关键板块；填空题的 421 与判断题的水利工程常识是容易失分的概念细节。</div>
  <div class="sec-title">全站必考核心清单[[考点:core-topics]]</div>
  <div class="card"><ol class="styled">
    <li>系统的定义、六大属性、结构与功能（田忌赛马、丁渭修宫）、系统思想三阶段。</li>
    <li>系统工程定义；维纳—控制论、香农—信息论、贝塔朗菲—系统论；以人为中心；三个典型案例。</li>
    <li>霍尔三维结构的逻辑维与时间维；切克兰德方法论流程图及两者异同；笛卡儿四步骤。</li>
    <li>SA 程序图（第一图）与 SA 的概念、要素、特点原则；系统评价的 5W1H 框架与四条原则。</li>
    <li>结构模型、数学模型、仿真模型；建模一般过程八条；ISM 完整流程与矩阵运算。</li>
    <li>SD 的 421；系统仿真概念与作用；DYNAMO 五类方程；库存控制问题的绘图、列方程与曲线演算。</li>
  </ol></div>
 ''',
},

}
