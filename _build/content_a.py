# -*- coding: utf-8 -*-
"""第一讲 ~ 第三讲"""
UNITS = [
{
 'id': 1, 'file': 'unit/1.html', 'icon': '1', 'group': '课程讲义',
 'title': '第一讲 绪论', 'tag': 'Lecture 1',
 'subtitle': '课程定位 · 泡茶问题 · 产品结构优化 · 系统工程的引题',
 'source': '第一讲-绪论.pdf（26 页）',
 'desc': '课程定位与两个引题：华罗庚泡茶、产品结构优化线性规划',
 'tabs': [
 ('overview', '📋 知识框架', r'''
  <div class="sec-title">本讲知识框架</div>
  <div class="mindmap">
    <div class="mindmap-center">第一讲 · 绪论</div>
    <div class="mindmap-branches">
      <div class="branch"><div class="branch-head red">一、课程定位</div><ul class="branch-body">
        <li>工程（军工、航天、大型工程）与管理系统工程的分工[[考点:engineering-scope]]</li>
        <li>研究对象：社会、组织、经济、决策类复杂系统</li>
        <li>核心不是造硬件，而是分析管理复杂问题、做决策优化评价</li>
        <li>培养「既见树木、又见森林」的系统思维</li>
      </ul></div>
      <div class="branch"><div class="branch-head blue">二、课程组织</div><ul class="branch-body">
        <li>32 学时 / 2 学分；理论讲授 + 视频案例 + 案例讨论 + 课程论文</li>
        <li>全班分 6 组，讨论式学习</li>
        <li>闭卷考试；成绩＝出勤 + 课题讨论 + 课程论文 + 考试成绩</li>
        <li>教学方法：系统思考 / 问题导向 / 系统化方法 / AI 工具与思维</li>
      </ul></div>
      <div class="branch"><div class="branch-head gold">三、引题 1：泡茶问题</div><ul class="branch-body">
        <li>问题描述 → 问题分析 → 任务界定</li>
        <li>甲乙丙三个备选方案与工序图[[考点:tea-plan]]</li>
        <li>系统分析：工序、时间、连接关系、总时间、比较结论[[考点:sa-five]]</li>
        <li>泡茶工程经验总结七步[[考点:tea-seven]]</li>
        <li>最优化、并行统筹、工序图法</li>
      </ul></div>
      <div class="branch"><div class="branch-head green">四、引题 2：产品结构优化[[考点:linear-programming]]</div><ul class="branch-body">
        <li>3 种原料、2 种产品、单位利润</li>
        <li>确定问题 → 问题分析 → 建立约束</li>
        <li>归结为典型的线性规划问题</li>
        <li>案例思考与应用举例</li>
      </ul></div>
    </div>
  </div>
  <div class="sec-title">学习抓手</div>
  <div class="card"><div class="card-title">本讲要回答的三个问题</div>
    <div class="keypoint"><div class="keypoint-num">1</div><div class="keypoint-body">管理系统工程与一般（技术型）系统工程的区别是什么？<strong>对象不同、目标不同</strong>。</div></div>
    <div class="keypoint"><div class="keypoint-num blue">2</div><div class="keypoint-body">一个看似琐碎的生活问题，怎样被转化为<strong>可计算、可比较</strong>的系统工程问题？（泡茶）</div></div>
    <div class="keypoint"><div class="keypoint-num gold">3</div><div class="keypoint-body">一个管理决策问题，怎样被转化为<strong>数学模型</strong>？（产品结构优化）</div></div>
  </div>
  <div class="sec-title">教学参考书</div>
  <div class="card"><ul class="styled">
    <li>汪应洛 主编，《系统工程》，机械工业出版社</li>
    <li>［美］丹尼斯·舍伍德，《系统思考》，机械工业出版社</li>
    <li>张晓东 主编，《管理系统工程》，清华大学出版社</li>
    <li>孙东川 主编，《系统工程引论》，清华大学出版社</li>
    <li>卢子芳 主编，《系统工程：原理与实务》，人民邮电出版社</li>
  </ul></div>
  <div class="alert alert-blue">学习方法：注重系统思考；坚持问题导向；采用系统化方法；AI 工具与思维——从「人做决策」到「人机协同决策」，从「经验驱动」到「数据驱动」，从「静态优化」到「动态自适应」。</div>
 '''),
 ('concepts', '📖 核心概念', r'''
  <div class="sec-title">工程 vs 管理系统工程[[考点:engineering-scope]]</div>
  <div class="concept-grid">
    <div class="concept-item"><div class="term">（技术型）系统工程</div><div class="def">起源于军工、航天、大型工程，面向复杂技术工程项目。研究怎么把<em>硬件、软件、设备、人员</em>整合，完成实体复杂系统（火箭、高铁、大型装备、信息系统）的全生命周期：需求分析 → 方案设计 → 综合集成 → 仿真验证 → 项目实施 → 运维。核心是<em>构建技术型复杂系统</em>，技术实现 + 工程组织。</div></div>
    <div class="concept-item"><div class="term">管理系统工程</div><div class="def">系统工程思想在管理领域的分支。对象不是硬件设备，而是<em>社会、组织、经济、决策类复杂系统</em>：企业经营、供应链、区域规划、项目决策、风险评估、资源分配。核心是<em>不造硬件系统</em>，而是分析管理复杂问题，做决策、优化、评价。</div></div>
    <div class="concept-item"><div class="term">课程要求掌握的内容</div><div class="def">管理系统工程的基础理论和方法论，系统结构化模型、分析模型、系统仿真、系统评价、系统决策等。</div></div>
    <div class="concept-item"><div class="term">系统思维能力</div><div class="def">用「系统的眼光」看世界、看管理；培养「<em>既见树木、又见森林</em>」的思维。</div></div>
  </div>
  <div class="sec-title">泡茶问题中的核心术语</div>
  <div class="concept-grid">
    <div class="concept-item"><div class="term">目标与条件</div><div class="def">目标：喝到一碗清新的热茶。条件：已有茶壶、一包好茶叶、一个燃着的火炉和可用的凉水水源。其他要求：<em>以最节约资源的方式</em>实现目标。</div></div>
    <div class="concept-item"><div class="term">系统工程研究任务</div><div class="def">为解决喝茶问题设计一个<em>行动计划系统</em>；进一步界定为：合理安排各道工序，最大限度节约时间。</div></div>
    <div class="concept-item"><div class="term">资源分析结论</div><div class="def">凉水、茶壶、茶叶、茶碗、火炉均已齐备，除人外没有限制；茶壶大小、炉火发热量及热效率、茶叶用量均确定，故<em>唯一涉及的节约问题是时间</em>——一种「既无限又有限」的资源。</div></div>
    <div class="concept-item"><div class="term">系统原理[[考点:tea-plan]]</div><div class="def">最优化、<em>并行统筹</em>、工序图法。</div></div>
  </div>
  <div class="sec-title">产品结构优化中的核心术语[[考点:linear-programming]]</div>
  <div class="concept-grid">
    <div class="concept-item"><div class="term">确定问题</div><div class="def">实际是公司<em>产品结构的优化</em>问题：如何安排产品结构，使工厂利润最大化。</div></div>
    <div class="concept-item"><div class="term">决策变量</div><div class="def">设 A1、A2 产品的产量分别为 x₁ 千克和 x₂ 千克，总利润为（10x₁ + 18x₂）元。</div></div>
    <div class="concept-item"><div class="term">约束来源</div><div class="def">产量越大利润越高，但受原料储量限制；且 x₁、x₂ 为实际产量，不能为负。</div></div>
    <div class="concept-item"><div class="term">模型归属</div><div class="def">最终归结为一个典型的<em>线性规划</em>问题。</div></div>
  </div>
  <div class="alert alert-gold">易混点：泡茶问题的「节约」不是节约物质资源（都已确定），而是节约<strong>时间</strong>；产品结构优化的「优化」不是优化工序，而是优化<strong>产量组合</strong>。两者分别对应工序统筹与数学规划两类系统分析思路。</div>
 '''),
 ('cases', '🔍 引题精解', r'''
  <div class="sec-title">引题 1 · 华罗庚泡茶问题[[考点:tea-plan]]</div>
  <p class="lead">「想泡壶茶喝。当时的情况是：开水没有，开水壶要洗，茶壶茶杯要洗，火已升了，茶叶也有了，怎么办？」——华罗庚先生泡茶（讲义第 8 页，工序图见原 PDF）</p>
  <div class="sub-title">一、工序列表（讲义第 15 页）</div>
  <table><tr><th>序号</th><th>名称</th><th>紧前工序</th><th>工序时间（分）</th></tr>
    <tr><td>1</td><td>洗壶</td><td>无</td><td>1</td></tr>
    <tr><td>2</td><td>灌水</td><td>1</td><td>0.5</td></tr>
    <tr><td>3</td><td>放壶</td><td>2</td><td>0.3</td></tr>
    <tr><td>4</td><td>等水开</td><td>3</td><td>15</td></tr>
    <tr><td>5</td><td>洗杯</td><td>无</td><td>1</td></tr>
    <tr><td>6</td><td>找茶叶</td><td>无</td><td>1</td></tr>
    <tr><td>7</td><td>泡茶</td><td>3，5，6</td><td>2.2</td></tr>
    <tr><td>8</td><td>喝茶</td><td>7</td><td>—</td></tr>
  </table>
  <div class="sub-title">二、三个备选方案（讲义第 13 页）</div>
  <div class="card"><div class="card-title">甲 <span class="badge badge-grey">串行等水开后再准备</span></div>
    <p>⑴洗净水壶；⑵灌上凉水；⑶壶放在火上；⑷等水开；⑸水开后，以最快的速度洗茶杯、找茶叶；⑹泡茶，待茶泡好；⑺喝茶。</p></div>
  <div class="card"><div class="card-title">乙 <span class="badge badge-grey">先备齐再烧水</span></div>
    <p>⑴洗净水壶；⑵洗茶杯；⑶找好茶叶；⑷灌凉水；⑸壶放火上；⑹等水开；⑺水开后，用准备好的茶杯、茶叶泡茶；⑻等待茶泡好；⑼喝茶。</p></div>
  <div class="card"><div class="card-title">丙 <span class="badge badge-green">并行统筹 · 最优</span></div>
    <p>⑴洗净水壶；⑵灌凉水；⑶壶放火上；⑷洗茶杯；⑸拿茶叶；⑹水开之前，可干一些其他事；⑺水开，泡茶；⑻喝茶。</p></div>
  <div class="sub-title">三、方案分析与比较（系统分析五步，第 14 页）[[考点:sa-five]]</div>
  <div class="steps">
    <div class="step">列出泡茶所需的全部工序</div>
    <div class="step">确定每道工序所需的时间</div>
    <div class="step">确定各道工序之间的时间连接关系</div>
    <div class="step">分析计算每种方案所需的总时间</div>
    <div class="step">做出比较结论</div>
  </div>
  <div class="formula-box"><div class="formula-name">总时间计算（讲义第 17 页）[[考点:tea-plan]]</div>
    <div class="formula-body">甲方案总时间 = 1 + 0.5 + 0.3 + 15 + 2 + 2.2 = 21
乙方案总时间 = 1 + 1 + 1 + 0.5 + 0.3 + 15 + 2.2 = 21
丙方案总时间 = 1 + 0.5 + (0.3 + 15) + 2.2 = 19</div>
    <div class="formula-note">分析结果：丙方案最节约时间；方案建议：丙。关键差别在于把「洗杯、拿茶叶」与「等水开」并行处理。</div>
  </div>
  <div class="sub-title">四、泡茶工程经验总结（第 18 页）[[考点:tea-seven]]</div>
  <div class="flow"><span>确定问题</span><i>→</i><span>目标分析</span><i>→</i><span>需求分析</span><i>→</i><span>方案策划</span><i>→</i><span>系统分析</span><i>→</i><span>决策建议</span><i>→</i><span>方案实施</span></div>
  <div class="alert alert-green">系统分析 = 统计、计算、比较；系统原理 = 最优化、并行统筹、工序图法。这七步是后续霍尔逻辑维、系统分析程序的「雏形」。</div>
  <div class="sec-title">引题 2 · 产品结构优化[[考点:linear-programming]]</div>
  <p class="lead">某工厂有 3 种原料 B1、B2、B3，储量分别为 170 kg、100 kg、150 kg。用此 3 种原料生产 A1、A2 两种产品。每生产 1 kg A1 需 5 kg B1、2 kg B2、1 kg B3；每生产 1 kg A2 需 2 kg B1、3 kg B2、5 kg B3。每千克 A1 利润 10 元，A2 利润 18 元。问：如何安排生产可使利润最大？</p>
  <div class="sub-title">建模推导（第 21–22 页）</div>
  <ul class="styled">
    <li>设 A1、A2 产量分别为 x₁、x₂ 千克，总利润为 (10x₁ + 18x₂) 元。</li>
    <li>B1：生产 x₁ kg A1 消耗 5x₁，生产 x₂ kg A2 消耗 2x₂，共 (5x₁ + 2x₂) ≤ 170。</li>
    <li>同理按 B2、B3 储量限制：2x₁ + 3x₂ ≤ 100；x₁ + 5x₂ ≤ 150。</li>
    <li>x₁、x₂ 为实际产量，不能为负：x₁ ≥ 0，x₂ ≥ 0。</li>
  </ul>
  <div class="formula-box"><div class="formula-name">数学模型（线性规划）[[考点:linear-programming]]</div>
    <div class="formula-body">目标        max  10x₁ + 18x₂
约束条件    5x₁ + 2x₂ ≤ 170
            2x₁ + 3x₂ ≤ 100
            x₁  + 5x₂ ≤ 150
            x₁ ≥ 0，x₂ ≥ 0</div>
  </div>
  <div class="sub-title">案例思考与应用举例（第 23–26 页）</div>
  <div class="card"><div class="card-title">课堂列举的类似问题</div><p>中小学教育问题、老百姓就医难问题、城市交通拥堵问题、城市停车难问题、大学生就业难问题……讲义提问：「生活中还有哪些是类似的问题？」</p></div>
  <div class="card"><div class="card-title">应用举例</div><ul class="styled">
    <li>我国新中国成立以来最大的工程项目：论证、组织、实施与管理是庞大的系统工程问题，涉及水利、电力、能源、文物、生态、移民等众多部门，几个省的上百个县市，时间横跨将近 20 年。</li>
    <li>社会经济问题的系统论证：粮食价格的调整、燃料能源价格、银行利率、外汇牌价。</li>
    <li>实际工作中的系统工程问题：企业的长远规划、新产品开发、区域规划、大项目管理。</li>
  </ul></div>
 '''),
 ('qa', '❓ 重点问答', r'''
  <div class="qa-item"><div class="qa-q" onclick="toggleAns(this)">管理系统工程与（技术型）系统工程有什么不同？[[考点:engineering-scope]]</div><div class="qa-a"><strong>是什么：</strong>技术型系统工程面向复杂技术工程项目，把硬件、软件、设备、人员整合为实体复杂系统，覆盖全生命周期；管理系统工程是系统工程思想在管理领域的分支。<br><strong>对象：</strong>前者是火箭、高铁、大型装备、信息系统；后者是社会、组织、经济、决策类复杂系统（企业经营、供应链、区域规划、项目决策、风险评估、资源分配）。<br><strong>核心：</strong>前者构建技术型复杂系统，技术实现 + 工程组织；后者不造硬件系统，而是分析管理复杂问题，做决策、优化、评价。</div></div>
  <div class="qa-item"><div class="qa-q" onclick="toggleAns(this)">为什么泡茶问题中「唯一涉及的节约问题是时间」？</div><div class="qa-a">资源需求为凉水、茶壶、茶叶、茶碗、火炉，均已齐备且除人外没有限制。茶壶大小确定 → 用水量确定；炉火发热量及热效率确定 → 装满水的茶壶消耗的能源确定；茶叶使用量有定额。因此除随机干扰外，各项物质资源不存在节约问题，只剩时间——一种「既无限又有限」的资源需要节约。系统工程任务由此被界定为「合理安排各道工序，最大限度节约时间」。</div></div>
  <div class="qa-item"><div class="qa-q" onclick="toggleAns(this)">三个泡茶方案为什么丙最优？体现了什么系统原理？[[考点:tea-plan]]</div><div class="qa-a"><strong>计算：</strong>甲 21 分、乙 21 分、丙 19 分（见「引题精解」）。<strong>原因：</strong>丙把「洗杯、拿茶叶」安排在「等水开」的 15 分钟等待期内并行完成，消除了串行等待的浪费；甲在等水开后才准备茶具，乙把准备工作全部前移到烧水之前，两者都把 2 分钟准备时间计入了关键路径。<strong>原理：</strong>最优化、并行统筹、工序图法。</div></div>
  <div class="qa-item"><div class="qa-q" onclick="toggleAns(this)">「泡茶工程经验总结」的七步与本课程方法论有什么关系？[[考点:tea-seven]]</div><div class="qa-a">七步为：确定问题 → 目标分析 → 需求分析 → 方案策划 → 系统分析（统计、计算、比较）→ 决策建议 → 方案实施。它以最小案例完整演示了「认识问题、综合方案、系统评价、决策」的系统分析主线，后续第三讲的系统工程定义、第四讲的霍尔逻辑维与系统分析程序（认识问题 → 探寻目标 → 综合方案 → 模型化 → 仿真分析 → 系统评价 → 优化或决策）都是这一主线的展开。</div></div>
  <div class="qa-item"><div class="qa-q" onclick="toggleAns(this)">产品结构优化问题是如何一步步化为线性规划的？[[考点:linear-programming]]</div><div class="qa-a"><strong>确定问题：</strong>公司产品结构优化，即如何安排产品结构使利润最大。<strong>设变量：</strong>x₁、x₂ 为 A1、A2 产量，利润 10x₁ + 18x₂。<strong>找约束：</strong>产量越大利润越高，但受 B1/B2/B3 储量 170/100/150 kg 限制，逐条写出 5x₁+2x₂≤170、2x₁+3x₂≤100、x₁+5x₂≤150；再加非负约束 x₁≥0、x₂≥0。<strong>成模型：</strong>目标函数取 max，即典型线性规划问题。</div></div>
  <div class="qa-item"><div class="qa-q" onclick="toggleAns(this)">本课程的考核与课堂组织方式是怎样的？</div><div class="qa-a">学时学分：32 学时、2 学分。教学方法：理论讲授 + 视频案例 + 案例讨论 + 课程论文。课堂组织：全班分成 6 个组，以小组为单位讨论式学习，提升互相配合与小组协作能力。考试方式：闭卷考试。成绩评定：出勤情况、课题讨论、课程论文、考试成绩。</div></div>
 '''),
 ('practice', '✏️ 练习题', r'''
  <div class="sec-title">一、计算与建模题</div>
  <div class="pq-item"><div class="pq-q" onclick="toggleAns(this)"><div class="pq-num">1</div><div>根据讲义工序表，分别计算甲、乙、丙三个泡茶方案的总时间，并给出方案建议。[[考点:tea-plan]]</div></div><div class="pq-a"><span class="ans-tag">参考答案</span>甲 = 1+0.5+0.3+15+2+2.2 = 21 分；乙 = 1+1+1+0.5+0.3+15+2.2 = 21 分；丙 = 1+0.5+(0.3+15)+2.2 = 19 分。丙最节约时间，建议采用丙。（讲义第 17 页）</div></div>
  <div class="pq-item"><div class="pq-q" onclick="toggleAns(this)"><div class="pq-num">2</div><div>写出产品结构优化问题的完整数学模型（目标函数与全部约束）。[[考点:linear-programming]]</div></div><div class="pq-a"><span class="ans-tag">参考答案</span>max 10x₁ + 18x₂；s.t. 5x₁+2x₂≤170，2x₁+3x₂≤100，x₁+5x₂≤150，x₁≥0，x₂≥0。（第 22 页）</div></div>
  <div class="pq-item"><div class="pq-q" onclick="toggleAns(this)"><div class="pq-num">3</div><div>简述「系统分析（统计、计算、比较）」在泡茶问题中包含哪五项具体工作。[[考点:sa-five]]</div></div><div class="pq-a"><span class="ans-tag">参考答案</span>①列出全部工序；②确定每道工序所需时间；③确定各工序之间的时间连接关系；④分析计算每种方案所需总时间；⑤做出比较结论。（讲义第 14 页）</div></div>
  <div class="pq-item"><div class="pq-q" onclick="toggleAns(this)"><div class="pq-num">4</div><div>填空题：泡茶问题最后归结的系统原理是 ______、______、______。[[考点:tea-plan]]</div></div><div class="pq-a"><span class="ans-tag">参考答案</span>最优化、并行统筹、工序图法。（讲义第 18 页）</div></div>
  <div class="sec-title">二、讨论题</div>
  <div class="pq-item"><div class="pq-q" onclick="toggleAns(this)"><div class="pq-num">5</div><div>讲义第 23 页：「中小学教育问题、老百姓就医难问题、城市交通拥堵问题、城市停车难问题、大学生就业难问题……生活中还有哪些是类似的问题？」</div></div><div class="pq-a"><span class="ans-tag">要点</span>可按「目标—资源约束—多方案—可比较的评价指标」四要素，仿照两个引题说明所选问题为何是系统工程问题。</div></div>
  <div class="pq-item"><div class="pq-q" onclick="toggleAns(this)"><div class="pq-num">6</div><div>讲义第 18 页「试想」之外的延伸：如果把丙方案中的「洗杯、拿茶叶」也放在等水开之后，总时间会变成多少？[[考点:tea-plan]]</div></div><div class="pq-a"><span class="ans-tag">要点</span>可按甲方案的时间构成 21 分对照理解并行统筹的价值。</div></div>
 '''),
 ('keypoints', '⭐ 重难点', r'''
  <div class="sec-title">高频考点</div>
  <div class="keypoint"><div class="keypoint-num">1</div><div class="keypoint-body"><strong>课程定位辨析</strong>[[考点:engineering-scope]]：管理系统工程的对象是社会经济与决策类复杂系统，不造硬件；这是全课程的起点，也是与第三讲「系统工程定义」的衔接点。</div></div>
  <div class="keypoint"><div class="keypoint-num blue">2</div><div class="keypoint-body"><strong>泡茶问题的完整链条</strong>[[考点:tea-plan]]：目标 → 资源 → 任务界定 → 三方案 → 工序表 → 总时间比较 → 结论。工序时间、紧前关系、三种算法都要能复述。</div></div>
  <div class="keypoint"><div class="keypoint-num gold">3</div><div class="keypoint-body"><strong>线性规划建模</strong>[[考点:linear-programming]]：能由文字题独立写出目标函数与 5 个约束，说清每个系数来自哪一条原料限制。</div></div>
  <div class="keypoint"><div class="keypoint-num green">4</div><div class="keypoint-body"><strong>课程信息</strong>：32 学时 / 2 学分、6 组讨论、闭卷、四项成绩构成、五本参考书、四条学习方法。</div></div>
  <div class="sec-title">易错点辨析</div>
  <div class="alert alert-red"><strong>易错 1：</strong>把「节约资源」理解成节约水、茶叶或能源。原文明确这些都已确定，唯一可节约的是<strong>时间</strong>。<br><strong>易错 2：</strong>把丙方案的总时间算成 21 分。丙的 2.2 分「泡茶」之外，洗杯、拿茶叶被 15 分钟等待期吸收，因此是 19 分。<br><strong>易错 3：</strong>把产品结构优化说成「工序优化」或「统筹问题」，它其实是<strong>资源约束下的线性规划</strong>。</div>
  <div class="sec-title">考前复盘清单</div>
  <div class="card"><ul class="styled">
    <li>能默写「泡茶工程经验总结」七步与系统分析五步。[[考点:tea-seven]]</li>
    <li>能说明「并行统筹」为什么能缩短总时间，并举出关键路径上的工序。[[考点:tea-plan]]</li>
    <li>能由资源储量表反推线性规划的每一个不等式。[[考点:linear-programming]]</li>
    <li>能列举 5 个以上管理系统工程的典型应用对象。</li>
  </ul></div>
 '''),
 ]
},
{
 'id': 2, 'file': 'unit/2.html', 'icon': '2', 'group': '课程讲义',
 'title': '第二讲 系统与系统思想', 'tag': 'Lecture 2',
 'subtitle': '系统定义与属性 · 系统分类 · 结构与功能 · 系统思想的演变',
 'source': '第二讲-系统与系统思想.pdf（27 页）',
 'desc': '系统六大属性、七种分类、田忌赛马与丁渭修宫、系统思维五点区别',
 'tabs': [
 ('overview', '📋 知识框架', r'''
  <div class="sec-title">本讲知识框架</div>
  <div class="mindmap"><div class="mindmap-center">第二讲 · 系统与系统思想</div>
    <div class="mindmap-branches">
      <div class="branch"><div class="branch-head red">1. 系统的概念和属性</div><ul class="branch-body">
        <li>贝塔朗菲、钱学森的定义[[考点:system-definition]]</li><li>六大属性：集合、目的、相关、整体、层次、环境适应[[考点:six-properties]]</li>
        <li>形式化描述 S = &lt;A, R&gt;</li><li>系统科学的基本命题：世界皆系统</li>
      </ul></div>
      <div class="branch"><div class="branch-head blue">2. 系统分类[[考点:system-types]]</div><ul class="branch-body">
        <li>按自然属性 / 与环境关系 / 所处状态 / 形态</li>
        <li>按自然发展层次 / 规模 / 结构简单与否</li>
        <li>简单系统 → 简单巨系统 → 复杂巨系统</li>
      </ul></div>
      <div class="branch"><div class="branch-head gold">3. 系统的结构和功能[[考点:structure-function]]</div><ul class="branch-body">
        <li>结构＝内在组织方式（内部秩序）</li><li>功能＝外在活动形式（外部秩序）</li>
        <li>功能对结构有极大依赖性，又有相对独立性</li><li>田忌赛马：结构改变、结果改变[[考点:historical-cases]]</li>
      </ul></div>
      <div class="branch"><div class="branch-head green">4. 系统思想</div><ul class="branch-body">
        <li>古代朴素唯物主义 → 形而上学 → 辩证唯物主义[[考点:thought-stages]]</li>
        <li>丁渭修宫：一举三役济[[考点:historical-cases]]</li><li>系统思维 vs 传统思维五点区别[[考点:thinking-comparison]]</li>
        <li>20 世纪中期：定量化 + 电子计算机</li>
      </ul></div>
    </div>
  </div>
  <div class="sec-title">复习抓手</div>
  <div class="card"><ul class="styled">
    <li>两条定义要能对照复述，尤其是钱学森定义中「又是它所从属的更大系统的组成部分」这一<strong>层次性</strong>含义。</li>
    <li>六大属性要与田忌赛马、丁渭修宫两个案例对应起来，不要只背名词。</li>
    <li>系统思想演化的三阶段与「先见森林再见树木 → 只见树木不见森林 → 只见森林不见树木」的图示（第 25 页）是高频简答点。</li>
  </ul></div>
 '''),
 ('concepts', '📖 核心概念', r'''
  <div class="sec-title">一、系统的定义[[考点:system-definition]]</div>
  <div class="concept-grid">
    <div class="concept-item"><div class="term">贝塔朗菲</div><div class="def">系统是「<em>相互作用的多元素的复合体</em>」。</div></div>
    <div class="concept-item"><div class="term">钱学森 / 系统概念（讲义采用）</div><div class="def">系统是由若干<em>相互联系与作用</em>的组成部分所组成的，具有一定<em>结构和功能</em>的有机整体。这个整体本身又是它所从属的<em>更大系统的组成部分</em>。</div></div>
    <div class="concept-item"><div class="term">系统科学的基本命题</div><div class="def">系统是一切事物存在的方式之一（<em>世界皆系统</em>），都可用系统观点来考察，用系统方法来描述。洞察世界的方式从「以实物为中心」转变为「以系统为中心」。</div></div>
    <div class="concept-item"><div class="term">形式化描述</div><div class="def">令 A 记系统 S 中全部元素构成的集合，以 r 记元素之间的关系，R 是所有关系的集合，A 中不存在相对于 R 的孤立的元，则有 <code class="inline">S = &lt;A, R&gt;</code>。</div></div>
  </div>
  <div class="sec-title">二、系统的六大属性（第 6 页）[[考点:six-properties]]</div>
  <div class="concept-grid">
    <div class="concept-item"><div class="term">集合性</div><div class="def">系统是有<em>两个以上可区别</em>的要素构成的。</div></div>
    <div class="concept-item"><div class="term">目的性</div><div class="def">针对<em>人造系统</em>而言，都有其目的性。</div></div>
    <div class="concept-item"><div class="term">相关性</div><div class="def">组成部分之间特有的<em>相互依赖与作用</em>的关系。</div></div>
    <div class="concept-item"><div class="term">整体性</div><div class="def">是系统所有组分构成的<em>统一整体</em>。</div></div>
    <div class="concept-item"><div class="term">层次性</div><div class="def">是系统所有元素整合为整体过程中的<em>涌现等级</em>。</div></div>
    <div class="concept-item"><div class="term">环境适应性</div><div class="def">环境对系统的作用和影响还没有使系统发生<em>质的改变</em>时，系统相对稳定，处于对环境的适应状态。</div></div>
  </div>
  <div class="sec-title">三、结构与功能（第 11 页）[[考点:structure-function]]</div>
  <div class="concept-grid">
    <div class="concept-item"><div class="term">系统的结构</div><div class="def">系统诸要素相互联系与作用的<em>内在组织方式</em>，或称<em>内部的秩序</em>。</div></div>
    <div class="concept-item"><div class="term">系统的功能</div><div class="def">系统同环境相互联系与作用的<em>外在活动形式</em>，或称<em>外部的秩序</em>。</div></div>
    <div class="concept-item"><div class="term">二者关系</div><div class="def">系统的功能对其结构有着<em>极大依赖性</em>，同时又存在<em>相对独立性</em>。</div></div>
    <div class="concept-item"><div class="term">掌握关系的意义</div><div class="def">要素不变，仅改变结构即可改变系统功能与结果（田忌赛马：0:3 → 2:1）。</div></div>
  </div>
  <div class="alert alert-blue">易混点：<strong>结构看内部、功能看外部</strong>；「依赖性」说明结构决定功能，「相对独立性」说明同构可异功、异构可同功。田忌赛马只改变出场顺序（结构），马的数量和质量都没改变，却取得了负与胜的质变，启示「要不断变阵—改变结构」。</div>
 '''),
 ('topics', '🧭 专题内容', r'''
  <div class="sec-title">专题一 · 系统分类（第 8–10 页）[[考点:system-types]]</div>
  <table><tr><th>划分依据</th><th>类别</th></tr>
    <tr><td>按系统组成要素的自然属性</td><td>自然系统 / 人工系统 / 复合系统</td></tr>
    <tr><td>按系统与环境的关系</td><td>开放系统 / 封闭系统（图示含输入、处理、输出与物质、能量、信息、反馈，称「完善的系统模式」）</td></tr>
    <tr><td>按系统所处的状态</td><td>静态系统 / 动态系统</td></tr>
    <tr><td>按系统形态</td><td>实体系统 / 概念（抽象）系统</td></tr>
    <tr><td>按系统的自然发展层次</td><td>无机系统 / 生物系统 / 社会系统</td></tr>
    <tr><td>按系统的规模</td><td>小型 / 中型 / 大型 / 巨型系统</td></tr>
    <tr><td>按结构简单与否</td><td>简单系统 / 复杂系统</td></tr>
  </table>
  <div class="sub-title">按复杂性递进的分类图示（第 10 页）</div>
  <div class="flow"><span>小系统</span><i>→</i><span>大系统</span><i>→</i><span>简单巨系统</span><i>→</i><span>一般复杂巨系统</span><i>→</i><span>特殊复杂巨系统</span></div>
  <table><tr><th>类型</th><th>原文特征</th></tr>
    <tr><td>简单系统（小 / 大系统）</td><td>仅一个层次；牛顿力学描述；满足叠加原理；得到确定性结果。</td></tr>
    <tr><td>简单巨系统</td><td>子系统数目较多；作用关系不复杂；不适合叠加原理；状态用熵来描述。</td></tr>
    <tr><td>复杂巨系统</td><td>有物质、能量和信息的交换，是开放的；子系统很多，成万上亿，是巨系统；子系统种类繁多，成百上千种，是复杂的。</td></tr>
  </table>
  <div class="alert alert-gold">讲义结论：「<strong>复杂巨系统的最大特点是复杂性，仍然是当前研究的重中之重</strong>。」</div>
  <div class="sec-title">专题二 · 系统思想的演变（第 15–26 页）[[考点:thought-stages]]</div>
  <div class="timeline">
    <div class="tl-item"><div class="tl-date">古代朴素唯物主义 · 系统思想的萌芽</div><div class="tl-body">把自然界当作统一的整体；古中国、古希腊、古罗马哲学著作中随处可见。古代农事、工程、医药、天文知识与成就，都不同程度反映了朴素系统概念的自发应用。局限：虽强调整体性、统一性，但缺少理论和工具，缺乏对局部、细节、侧面的认识能力，认识不完全、不深刻。</div></div>
    <div class="tl-item"><div class="tl-date">十五世纪下半叶起 · 形而上学 · 系统思想的贡献</div><div class="tl-body">生产发展提供望远镜、显微镜、气压计、温度计等物资条件，力学、天文学、物理学、化学、生物学从混为一体的哲学中分离出来形成自然科学；实验、解剖、观察的分析方法把细节从总的自然联系中抽出来分门别类研究，移植到哲学中形成形而上学思维方式。评价：在细节考察方面比古代哲学是进步，300 多年间对科技文化发展起了不可磨灭的作用；但「只见树而不见林」。</div></div>
    <div class="tl-item"><div class="tl-date">十九世纪下半叶以后 · 辩证唯物主义 · 系统思想的精髓</div><div class="tl-body">自然科学三大发现（能量转换、细胞学说、进化论）揭示客观世界的普遍联系；马、恩创立辩证唯物主义。认为世界是由无数相互关联、相互依赖、相互制约和相互作用的过程所形成的统一整体；这种普遍联系和整体性的思想就是科学系统思想的实质。按系统思想处理问题，总是把对象当作由若干部分组成的整体，并从整体与部分、部分与部分、整体与环境的相互联系与作用中探索对象整体的本质特征和运动规律。</div></div>
    <div class="tl-item"><div class="tl-date">20 世纪中期 · 演化为专门的科学</div><div class="tl-body">系统思想的定量化：成为一套具有数学理论、能够定量处理系统各组成部分相互关系的科学方法；电子计算机为定量化系统思想的实际应用提供了强有力的计算工具。概括：系统思想是进行分析与综合的辩证思维工具，在辩证唯物主义那里取得哲学表达形式，在运筹学等科学那里取得定量表述形式，在系统工程那里获得丰富的实践内容。</div></div>
  </div>
  <div class="formula-box"><div class="formula-name">演化路径（第 26 页）</div><div class="formula-body">朴素唯物主义自然观 → 形而上学自然观 → 辩证唯物主义自然观 → 定量表达与计算工具
（系统思想从经验到哲学到科学，从思辨到定性到定量）</div></div>
  <div class="alert alert-blue">第 25 页图示口诀：<strong>先见森林，再见树木 → 只见树木，不见森林 → 只见森林，不见树木</strong>。注意最后一阶段并非退回古代，而是在细节研究基础上重建整体与部分之间的桥梁，形成科学的系统观。</div>
  <div class="sub-title">人与自然关系的演变、支点与杠杆[[考点:nature]]</div>
  <p>技术改造自然并反向作用于人类。</p>
  <div class="sec-title">专题三 · 系统思维 vs 传统思维（第 24 页，五点区别）[[考点:thinking-comparison]]</div>
  <table><tr><th>对比项</th><th>系统思维方法</th><th>传统思维方法</th></tr>
    <tr><td>(1) 出发点</td><td>以整体为出发点</td><td>以部分为出发点</td></tr>
    <tr><td>(2) 研究基点</td><td>以各组成部分的关系为基点</td><td>以部分为基点</td></tr>
    <tr><td>(3) 研究顺序</td><td>从整体到局部分解，再由局部向整体综合</td><td>从部分到整体</td></tr>
    <tr><td>(4) 局部与整体目标</td><td>局部目标必须服从整体目标；整体目标是局部目标的综合</td><td>以局部利益为基础形成局部目标，然后叠加形成整体目标</td></tr>
    <tr><td>(5) 系统状态</td><td>动态地研究事物全过程</td><td>静态地研究事物的单一过程</td></tr>
  </table>
 '''),
 ('cases', '🏛 经典案例', r'''
  <div class="sec-title">案例一 · 田忌与齐王赛马（第 12–14 页）[[考点:historical-cases]]</div>
  <div class="card"><div class="card-title">马阵 A <span class="badge badge-red">比赛结果 0 : 3</span></div>
    <p>齐王：上马₁、中马₁、下马₁；田忌：上马₂、中马₂、下马₂；按同等级对位出场。</p></div>
  <div class="card"><div class="card-title">马阵 B <span class="badge badge-green">比赛结果 2 : 1</span></div>
    <p>齐王：上马₁、中马₁、下马₁；田忌：上马₂、中马₂、下马₂；改变出场顺序（变阵）。</p></div>
  <div class="alert alert-green"><strong>原文结论：</strong>马的数量和质量都没改变，却取得了负与胜质的变化。启示：<strong>要不断变阵—改变结构</strong>。这正是「系统的功能对其结构有极大依赖性」的直观例证。</div>
  <div class="sec-title">案例二 · 丁渭修宫（第 17–20 页）[[考点:historical-cases]]</div>
  <p class="lead">《梦溪笔谈》记载，北宋真宗时期皇宫失火、宫殿焚毁，皇帝派大臣丁渭主持修复。当时面临三大难题：①如何就近取土烧砖？②如何运输建筑材料？③如何清理废墟？</p>
  <div class="steps">
    <div class="step">挖路取土就近烧砖，引河水形成水路</div>
    <div class="step">利用水路运输大型建筑材料</div>
    <div class="step">填沟复路处理废墟</div>
  </div>
  <div class="formula-box"><div class="formula-name">皇宫修复工程的系统分析（第 19 页）</div><div class="formula-body">修复皇宫 → 取土 / 运输 / 置废 → 挖沟 / 水沟 / 填沟</div>
    <div class="formula-note">丁渭的方案三个环节环环紧扣、巧妙结合，可谓「一举三役济」「省费以亿万计」。讲义设问：「试想：三个难题分别做会怎么样？」</div></div>
  <div class="alert alert-blue">该实例既反映古代劳动人民的智慧，也反映系统思想的自发应用与由来已久。它体现的是：<strong>把多个子目标放到同一个结构里一次性解决</strong>，而非分别优化。</div>
  <div class="sec-title">课堂讨论 · 三个石匠（第 27 页）</div>
  <div class="card"><div class="card-title">原文情境</div>
    <p>有三个石匠在打石头。路人问他们在做什么。第一个说：「我在打石头，养家糊口。」第二个说：「我在做全国最好的石匠活。」第三个抬起头，眼里闪烁着光芒，说：「我在建造一座大教堂。」</p>
    <p><strong>提问：</strong>假设你是这三个石匠的领导，他们是你手下的三个员工。请问，哪一个石匠最让你放心？哪一个石匠最让你担心？【请每个小组 2 个人，扮演石匠和领导】</p>
  </div>
 '''),
 ('qa', '❓ 重点问答', r'''
  <div class="qa-item"><div class="qa-q" onclick="toggleAns(this)">简述系统的定义，并说明钱学森定义中包含哪些系统属性。[[考点:system-definition]]</div><div class="qa-a">贝塔朗菲：系统是「相互作用的多元素的复合体」。钱学森：系统是由若干相互联系与作用的组成部分所组成的，具有一定结构和功能的有机整体，这个整体本身又是它所从属的更大系统的组成部分。其中「若干相互联系与作用」对应<strong>集合性、相关性</strong>，「具有一定结构和功能」对应<strong>整体性、结构性</strong>，「又是更大系统的组成部分」对应<strong>层次性、环境适应性</strong>；「有机整体」隐含<strong>目的性</strong>（对人造系统而言）。</div></div>
  <div class="qa-item"><div class="qa-q" onclick="toggleAns(this)">系统的结构与功能是什么关系？用田忌赛马说明。[[考点:structure-function]]</div><div class="qa-a"><strong>是什么：</strong>结构是系统诸要素相互联系与作用的内在组织方式（内部秩序）；功能是系统同环境相互联系与作用的外在活动形式（外部秩序）。<strong>关系：</strong>功能对结构有极大依赖性，同时存在相对独立性。<strong>案例：</strong>马阵 A 同等级对位出场，0:3 负；马阵 B 改变出场顺序，2:1 胜。马的数量和质量都没改变，仅结构变化就产生了质变，启示「要不断变阵—改变结构」。</div></div>
  <div class="qa-item"><div class="qa-q" onclick="toggleAns(this)">系统思想经历了哪三个阶段？各自的贡献与局限是什么？[[考点:thought-stages]]</div><div class="qa-a">①<strong>古代朴素唯物主义</strong>：把自然界当作统一整体，是系统思想的萌芽，古代农事、工程、医药、天文中有自发应用；局限是缺少理论和工具，对整体性、统一性的认识不完全、不深刻。②<strong>形而上学</strong>：近代自然科学用实验、解剖、观察把细节从总的自然联系中抽出分门别类研究，在深入细节方面是进步，300 多年间对科技文化贡献不可磨灭；局限是「只见树而不见林」。③<strong>辩证唯物主义</strong>：三大发现揭示客观世界的普遍联系，马恩创立辩证唯物主义，认为世界是无数相互关联、依赖、制约、作用的过程形成的统一整体，普遍联系和整体性的思想就是科学系统思想的实质。20 世纪中期进一步定量化并借助电子计算机，使系统思想演化为专门科学。</div></div>
  <div class="qa-item"><div class="qa-q" onclick="toggleAns(this)">系统思维方法与传统思维方法有哪五点区别？[[考点:thinking-comparison]]</div><div class="qa-a">①出发点：整体 vs 部分；②研究基点：各组成部分的关系 vs 部分；③研究顺序：整体→局部→整体综合 vs 部分→整体；④局部与整体目标：局部服从整体、整体是局部的综合 vs 由局部利益叠加成整体目标；⑤系统状态：动态研究全过程 vs 静态研究单一过程。</div></div>
  <div class="qa-item"><div class="qa-q" onclick="toggleAns(this)">丁渭修宫体现了怎样的系统思想？[[考点:historical-cases]]</div><div class="qa-a"><strong>是什么：</strong>三个难题（取土烧砖、运输材料、清理废墟）在一个方案里环环紧扣解决。<strong>怎么用：</strong>挖路取土就近烧砖并引河水形成水路 → 借水路运输大型建材 → 填沟复路处理废墟，即「一举三役济」「省费以亿万计」。<strong>注意：</strong>它属于古代朴素系统思想的<em>自发应用</em>，尚缺理论与工具，不同于现代定量化系统方法。</div></div>
  <div class="qa-item"><div class="qa-q" onclick="toggleAns(this)">什么是复杂巨系统？为什么它是研究重点？[[考点:system-types]]</div><div class="qa-a">原文特征：有物质、能量和信息的交换，是开放的；子系统很多，成万上亿，是巨系统；子系统种类繁多，成百上千种，是复杂的。讲义明确指出「复杂巨系统的最大特点是复杂性，仍然是当前研究的重中之重」。相较之下，简单系统仅一个层次、可用牛顿力学描述、满足叠加原理、得到确定性结果；简单巨系统子系统数目较多但作用关系不复杂，不适合叠加原理，状态用熵描述。</div></div>
 '''),
 ('practice', '✏️ 练习题', r'''
  <div class="sec-title">一、简答与辨析</div>
  <div class="pq-item"><div class="pq-q" onclick="toggleAns(this)"><div class="pq-num">1</div><div>列举系统的六大属性，并各用一句话解释。[[考点:six-properties]]</div></div><div class="pq-a"><span class="ans-tag">参考答案</span>集合性（两个以上可区别要素构成）；目的性（人造系统都有目的）；相关性（组成部分间相互依赖与作用）；整体性（所有组分构成统一整体）；层次性（元素整合为整体过程中的涌现等级）；环境适应性（环境作用未使系统发生质变时系统相对稳定的状态）。</div></div>
  <div class="pq-item"><div class="pq-q" onclick="toggleAns(this)"><div class="pq-num">2</div><div>写出系统的形式化描述，并说明符号含义。[[考点:system-definition]]</div></div><div class="pq-a"><span class="ans-tag">参考答案</span>S = &lt;A, R&gt;。A 为系统 S 中全部元素构成的集合，r 记元素之间的关系，R 是所有关系的集合；A 中不存在相对于 R 的孤立的元。</div></div>
  <div class="pq-item"><div class="pq-q" onclick="toggleAns(this)"><div class="pq-num">3</div><div>系统分类共有哪七种划分依据？分别分成哪些类别？[[考点:system-types]]</div></div><div class="pq-a"><span class="ans-tag">参考答案</span>①自然属性：自然 / 人工 / 复合；②与环境关系：开放 / 封闭；③所处状态：静态 / 动态；④形态：实体 / 概念（抽象）；⑤自然发展层次：无机 / 生物 / 社会；⑥规模：小型 / 中型 / 大型 / 巨型；⑦结构简单与否：简单 / 复杂系统。</div></div>
  <div class="pq-item"><div class="pq-q" onclick="toggleAns(this)"><div class="pq-num">4</div><div>填空：系统的结构是 ______ 组织方式，或称 ______ 秩序；系统的功能是 ______ 活动形式，或称 ______ 秩序。[[考点:structure-function]]</div></div><div class="pq-a"><span class="ans-tag">参考答案</span>内在；内部；外在；外部。</div></div>
  <div class="pq-item"><div class="pq-q" onclick="toggleAns(this)"><div class="pq-num">5</div><div>简述丁渭修复皇宫的三个环节与评价。[[考点:historical-cases]]</div></div><div class="pq-a"><span class="ans-tag">参考答案</span>①挖路取土就近烧砖，引河水形成水路；②利用水路运输大型建筑材料；③填沟复路处理废墟。三个环节环环紧扣、巧妙结合，「一举三役济」「省费以亿万计」。</div></div>
  <div class="sec-title">二、讨论题</div>
  <div class="pq-item"><div class="pq-q" onclick="toggleAns(this)"><div class="pq-num">6</div><div>第 18 页：「试想：三个难题分别做会怎么样？」[[考点:historical-cases]]</div></div><div class="pq-a"><span class="ans-tag">要点</span>可从「分别做需要三套资源、三条流程，而丁渭用一条流程同时满足三个子目标」角度对比；</div></div>
  <div class="pq-item"><div class="pq-q" onclick="toggleAns(this)"><div class="pq-num">7</div><div>第 27 页：三个石匠，哪一个最让你放心？哪一个最让你担心？</div></div><div class="pq-a"><span class="ans-tag">要点</span>要求每小组 2 人扮演石匠和领导。可结合「局部目标必须服从整体目标」「系统思维以整体为出发点」组织观点；</div></div>
 '''),
 ('keypoints', '⭐ 重难点', r'''
  <div class="sec-title">高频考点</div>
  <div class="keypoint"><div class="keypoint-num">1</div><div class="keypoint-body"><strong>六大属性 + 两条定义</strong>[[考点:six-properties]]：常以简答或填空出现，注意「目的性仅针对人造系统」「层次性是涌现等级」「环境适应性以未发生质的改变为界」。</div></div>
  <div class="keypoint"><div class="keypoint-num blue">2</div><div class="keypoint-body"><strong>结构与功能</strong>[[考点:structure-function]]：内/外秩序的对应关系，以及田忌赛马 0:3 → 2:1 所证明的「功能对结构的极大依赖性」。</div></div>
  <div class="keypoint"><div class="keypoint-num gold">3</div><div class="keypoint-body"><strong>系统思想三阶段</strong>[[考点:thought-stages]]：要能写出每阶段的时间、特征、贡献与局限，并复述演化路径「从经验到哲学到科学，从思辨到定性到定量」。</div></div>
  <div class="keypoint"><div class="keypoint-num green">4</div><div class="keypoint-body"><strong>五点区别</strong>[[考点:thinking-comparison]]：系统思维与传统思维，尤其第 (3)(4) 条常被用来解释案例。</div></div>
  <div class="sec-title">易混点辨析</div>
  <table><tr><th>易混</th><th>辨析</th></tr>
    <tr><td>结构 vs 功能[[考点:structure-function]]</td><td>内在组织方式（内部秩序） vs 同环境联系的外在活动形式（外部秩序）。</td></tr>
    <tr><td>简单巨系统 vs 复杂巨系统[[考点:system-types]]</td><td>前者子系统多但作用关系不复杂、状态用熵描述；后者开放、子系统成万上亿且种类繁多。</td></tr>
    <tr><td>古代朴素整体观 vs 现代系统观</td><td>前者缺少理论与工具、认识不深刻（只见森林不见树木）；后者在细节研究基础上建立整体与部分之间的桥梁。</td></tr>
    <tr><td>形而上学 vs 辩证唯物主义</td><td>分门别类孤立研究（只见树木不见森林） vs 普遍联系与整体性。</td></tr>
  </table>
 '''),
 ]
},
{
 'id': 3, 'file': 'unit/3.html', 'icon': '3', 'group': '课程讲义',
 'title': '第三讲 系统工程概述', 'tag': 'Lecture 3',
 'subtitle': '产生与发展 · 定义与学科性质 · 基本观点 · 研究对象与应用领域',
 'source': '第三讲-系统工程概述.pdf（19 页）',
 'desc': '三论与三个发展阶段、四家定义、六大基本观点、阿波罗计划数据',
 'tabs': [
 ('overview', '📋 知识框架', r'''
  <div class="sec-title">本讲知识框架</div>
  <div class="mindmap"><div class="mindmap-center">第三讲 · 系统工程概述</div>
    <div class="mindmap-branches">
      <div class="branch"><div class="branch-head red">1. 系统工程的产生及定义</div><ul class="branch-body">
        <li>1948 三论：控制论 / 信息论 / 系统论[[考点:three-theories]]</li><li>萌芽 / 发展 / 成熟并继续发展三阶段[[考点:development]]</li>
        <li>阿波罗登月计划典型事例[[考点:three-cases]]</li><li>钱学森、切斯纳、JIS、中国大百科全书四家定义[[考点:engineering-definition]]</li>
        <li>从不同侧面理解、学科性质、研究内容特点[[考点:discipline]]</li>
      </ul></div>
      <div class="branch"><div class="branch-head blue">2. 系统工程的基本观点[[考点:discipline]]</div><ul class="branch-body">
        <li>系统（整体性）观点、整体最优化观点</li><li>「满意性」观点的提出</li>
        <li>综合运用技术、定性与定量相结合、实践性</li>
      </ul></div>
      <div class="branch"><div class="branch-head gold">3. 重点研究对象：社会经济系统</div><ul class="branch-body">
        <li>人是该类系统中的主体要素[[考点:human-centered]]</li><li>遵循因果规律 / 多重反馈 / 反直观性 / 时滞 / 不适合直接试验[[考点:social-systems]]</li>
      </ul></div>
      <div class="branch"><div class="branch-head green">4. 应用领域</div><ul class="branch-body">
        <li>社会、经济、区域规划、环境生态、能源、水资源</li>
        <li>交通运输、农业、企业、工程项目管理、科技管理</li>
        <li>教育、人口、军事、信息、物流系统工程</li>
      </ul></div>
    </div>
  </div>
  <div class="card"><div class="card-title">记忆抓手</div><p>一条时间线（1940 → 1980）、四家定义、六个基本观点、五个社会经济系统特征、十六个应用领域、一组阿波罗计划数字。</p></div>
 '''),
 ('concepts', '📖 核心概念', r'''
  <div class="sec-title">一、系统工程的四家定义（第 9 页）[[考点:engineering-definition]]</div>
  <div class="concept-grid">
    <div class="concept-item"><div class="term">钱学森（中国科学家）</div><div class="def">「系统工程是<em>组织管理系统</em>的规划、研究、设计、制造、试验和使用的科学方法」，「系统工程是一门<em>组织管理的技术</em>」。</div></div>
    <div class="concept-item"><div class="term">切斯纳（美国学者）</div><div class="def">每个系统都由许多不同的特殊功能部分组成且相互关联，但每一个系统都是完整的整体，都要求有一个或若干个目标。系统工程则是<em>按照各个目标进行权衡，全面求得最优解（或满意解）</em>的方法，并使各组成部分能够最大限度地互相适应。</div></div>
    <div class="concept-item"><div class="term">日本工业标准 JIS</div><div class="def">「系统工程是为了更好地达到系统目标，而对系统的<em>构成要素、组织结构、信息流动和控制机构</em>等进行分析与设计的技术」。</div></div>
    <div class="concept-item"><div class="term">《中国大百科全书·自动控制与系统工程卷》</div><div class="def">「系统工程是从整体出发，合理开发、设计、实施和运用系统的工程技术。它是<em>系统科学直接改造世界的工程技术</em>」。</div></div>
  </div>
  <div class="sub-title">综合定义（第 10 页）[[考点:engineering-definition]]</div>
  <div class="concept-grid">
    <div class="concept-item"><div class="term">定义 1</div><div class="def">系统工程<em>以系统为研究对象</em>，通过对系统各要素进行组织和协调，从而更好地实现系统的整体目标。</div></div>
    <div class="concept-item"><div class="term">定义 2</div><div class="def">系统工程是用来<em>开发、运行、革新一个大规模复杂系统</em>所需思想、程序、方法的总和（或总称）。</div></div>
    <div class="concept-item"><div class="term">四个要点</div><div class="def">①把对象（社会、经济、管理等领域中的综合性问题）作为系统（实物为中心 → 系统为中心）；②是工程技术—应用学科，直接改造客观世界；③组织管理系统的全部活动；④具有普遍的适用性和科学性。</div></div>
    <div class="concept-item"><div class="term">系统 / 系统工程（第四讲补充口径）</div><div class="def">系统：由两个以上相互联系的要素所构成，且具有特定功能、结构、环境的整体。SE：开发、运行、革新一个大规模复杂系统所需思想、程序、方法的总和。</div></div>
  </div>
  <div class="sec-title">二、从不同侧面理解（第 11 页）[[考点:engineering-definition]]</div>
  <table><tr><th>侧面</th><th>内容</th></tr>
    <tr><td>字义</td><td>一是<strong>从系统看工程</strong>：用系统的观点和方法解决工程问题；二是<strong>从工程看系统</strong>：用工程的方法去建造系统。</td></tr>
    <tr><td>与一般工程的区别</td><td>研究对象的综合性；应用知识综合性；考核效益综合性。</td></tr>
    <tr><td>系统工程学的组成</td><td>系统思想或系统观点；程序体系；最优化方法。</td></tr>
    <tr><td>组织管理</td><td>在已有科学技术基础上，将各种管理技术融合起来，形成一门新的学科体系。</td></tr>
  </table>
  <div class="sec-title">三、学科性质与研究内容特点（第 12–13 页）[[考点:discipline]]</div>
  <div class="concept-grid">
    <div class="concept-item"><div class="term">基本原则</div><div class="def">无论用哪一种系统工程方法，基本原则都是把研究对象作为一个系统，从<em>整体性角度</em>去分析、组织和管理它。</div></div>
    <div class="concept-item"><div class="term">研究对象</div><div class="def">可以是具有普遍意义的系统，尤其是<em>大规模复杂系统</em>；复杂系统的研究更能体现系统工程的优势。</div></div>
    <div class="concept-item"><div class="term">研究内容特点[[考点:discipline]]</div><div class="def">概念、原则、方法是主要的和本质的；具体的数学方法和计算技术是<em>工具和手段</em>；系统中的人是最重要的要素，强调<em>以人为中心</em>[[考点:human-centered]]。</div></div>
  </div>
  <div class="alert alert-blue">第 12–13 页其余要点：解决问题的手段<strong>以软为主、软硬结合</strong>；目的为使系统达到「最优的开发、最优的设计、最优的管理和最优的运行」（总体最优或平衡协调观点）；研究内容「硬、软」兼施、涉及各种学科与领域，<strong>概念、原则、方法是主要的和本质的</strong>，具体数学方法和计算技术是工具和手段；<strong>系统中的人是最重要的要素，强调以人为中心</strong>。</div>
 '''),
 ('topics', '🧭 专题内容', r'''
  <div class="sec-title">专题一 · 1948 年「三论」（第 2–3 页）[[考点:three-theories]]</div>
  <table><tr><th>学者 / 理论</th><th>1948 年标志性成果与核心思想</th></tr>
    <tr><td>维纳 · 控制论 (Cybernetics)</td><td>发表《控制论——或关于在动物和机器中控制和通信的科学》，指出<strong>信息（通信）和反馈（控制）的普遍性</strong>，以及在生命、机器和社会现象中的普遍存在。</td></tr>
    <tr><td>香农 · 信息论 (Information theory)</td><td>发表「A Mathematical Theory of Communication」，提出<strong>信源编码定理等三个定律</strong>，被视为奠定（狭义）信息论。</td></tr>
    <tr><td>贝塔朗菲 · 系统论 (Systems theory)</td><td>开始在美国讲授「General System Theory」，核心思想是提出系统的<strong>整体观念</strong>，包括开放性、自组织性、复杂性、整体关联性等。</td></tr>
  </table>
  <div class="alert alert-blue">系统论思想经历了从经验到哲学又到科学、从思辨到定性又到定量的发展过程；最早可追溯到古代——<strong>李冰父子组织建造的都江堰水利工程以及田忌赛马</strong>等。系统理论在管理科学和工程实践中的进一步应用，推动了系统工程学的创立和发展。</div>
  <div class="sec-title">专题二 · 产生与发展的三个阶段（第 4–6 页）[[考点:development]]</div>
  <div class="timeline">
    <div class="tl-item"><div class="tl-date">萌芽阶段 · 特点：应用于个别重大项目研究</div><div class="tl-body">1940 年美国贝尔电话实验室首次提出「系统工程」名称；二战期间产生运筹学，被简单地认为就是系统工程；1940–1945 年美国提出「曼哈顿」计划；1945 年美国兰德公司发明系统分析方法；1950 年麻省理工学院开设系统工程——运用数学方法研究管理问题。</div></div>
    <div class="tl-item"><div class="tl-date">发展阶段 · 特点：自觉地应用理论和方法得到发展</div><div class="tl-body">1957 年美国密执安大学哥德和麦克霍尔合著出版《系统工程》；1958 年北极星导弹研制——「PERT」计划评审技术；1962 年美国国防部提出「PPBS」系统（规划、计划、预算系统），大力推行系统工程，节约资金数百亿美元；1963 年美国大学相继设立系统工程系或专业，成立系统工程学科委员会，1964 年起举行系统工程年会。</div></div>
    <div class="tl-item"><div class="tl-date">成熟并继续发展阶段 · 特点：应用范围不断扩大</div><div class="tl-body">1965 年《系统工程手册》出版，为成熟标志；1969 年「阿波罗登月计划」成功，实施多项系统工程技术，使系统工程大放异彩；20 世纪 70 年代以来应用远超传统工程概念，进入社会—技术系统乃至社会—经济系统的最优规划、最优控制和最优管理；1972 年美、苏、日等 17 个国家在维也纳成立「国际应用系统分析研究所」，研究人口、资源、能源、粮食、环保及国土开发；1978 年钱学森发表《一门组织管理的技术——系统工程》，1980 年成立中国系统工程学会。</div></div>
  </div>
  <div class="alert alert-gold">总述：系统工程<strong>20 世纪 40 年代产生于美国，70 年代末期基本形成体系</strong>。注意「1940 贝尔提出名称」与「1945 兰德发明系统分析」不要混淆。</div>
  <div class="sec-title">专题三 · 典型事例：阿波罗登月计划（第 7–8 页）[[考点:three-cases]]</div>
  <div class="card"><div class="card-title">关键数字 <span class="badge badge-blue">高频填空</span></div>
    <table><tr><th>项目</th><th>数据</th></tr>
      <tr><td>时间与成果</td><td>20 世纪 60 年代初提出，经 8 年艰苦努力、连续发射 10 艘阿波罗飞船后，1969 年 7 月 16 日发射成功载人登月的阿波罗 11 号；先后达 11 年</td></tr>
      <tr><td>投资</td><td>255 亿美元</td></tr>
      <tr><td>参与规模</td><td>200 多所大学、机构 80 多个、承包企业 2 万多家、超过 30 万人</td></tr>
      <tr><td>技术规模</td><td>研制零部件 1000 多万件，涉及上万种科学技术</td></tr>
      <tr><td>管理方式[[考点:development]]</td><td>美国宇航局（NASA）采用<strong>分级综合计划管理</strong>运作</td></tr>
    </table>
  </div>
  <div class="sec-title">专题四 · 系统工程的基本观点（第 14–17 页）[[考点:discipline]]</div>
  <div class="concept-grid">
    <div class="concept-item"><div class="term">① 系统观点（整体性观点）</div><div class="def">强调把对象作为系统；以系统思想为指导；避免简单分解简单相加，彻底摆脱传统方法的束缚。</div></div>
    <div class="concept-item"><div class="term">② 整（总）体最优化观点</div><div class="def">从整体最优化出发考察和解决问题，<em>并不完全追求局部最优</em>，总是把整体最优化作为要达到的目标。</div></div>
    <div class="concept-item"><div class="term">③ 满意性观点</div><div class="def">复杂系统目标多个甚至互相矛盾（如「物美价廉」），最优化并非易事，故不一定追求真正的「最优」，<em>只要大家认为都满意就可以</em>（如领导班子的组建）。</div></div>
    <div class="concept-item"><div class="term">④ 综合运用技术的观点</div><div class="def">研究对象复杂、涉及方方面面因素，因此要<em>多学科综合运用</em>与<em>多方面专家协调配合</em>。</div></div>
    <div class="concept-item"><div class="term">⑤ 定性与定量相结合</div><div class="def">系统工程是关于「关系」的学问。定性分析把握本质，定量分析更深刻、准确、更具说服力。马克思：一门科学，只有当他成功地应用了数学的时候，才真正达到了完善的地步。</div></div>
    <div class="concept-item"><div class="term">⑥ 实践性观点</div><div class="def">要勇于实践、勇于探索，在实践中丰富、完善和发展系统工程。</div></div>
  </div>
  <div class="alert alert-red"><strong>眼前与长远的反面案例（第 15 页）：</strong>前苏联农业生产系统 1954–1960 年大规模开荒，谷物产量倍增，但以后旱、涝灾害四起，直到 70 年代末也未能完全消除；我国林业系统为满足国民经济建设需要过量采伐，80 年代出现生态平衡严重破坏，被迫实施天保工程。二者说明整体最优化必须处理眼前与长远的关系。</div>
  <div class="sec-title">专题五 · 研究对象与应用领域（第 18–19 页）</div>
  <p class="lead">系统工程重点研究对象：<strong>社会经济系统</strong>。泛指与人民生活、生产密切相关的系统，如社会系统、经济系统、生态环境系统等组成的系统（人是该类系统中的主体要素），是现实世界中最复杂的系统之一。</p>
  <div class="card"><div class="card-title">社会经济系统的五条规律与特点[[考点:social-systems]]</div><ul class="styled">
    <li>遵循因果规律</li><li>具有多重反馈</li><li>存在反直观性</li><li>存在时滞（延迟）效应</li><li>不适合做直接试验</li>
  </ul></div>
  <div class="card"><div class="card-title">16 个应用领域</div><p>社会系统工程、经济系统工程、区域规划系统工程、环境生态系统工程、能源系统工程、水资源系统工程、交通运输系统工程、农业系统工程、企业系统工程、工程项目管理系统工程、科技管理系统工程、教育系统工程、人口系统工程、军事系统工程、信息系统工程、物流系统工程。</p></div>
 '''),
 ('qa', '❓ 重点问答', r'''
  <div class="qa-item"><div class="qa-q" onclick="toggleAns(this)">系统工程产生于何时何地？经历了哪三个阶段？各阶段的标志事件有哪些？[[考点:development]]</div><div class="qa-a">20 世纪 40 年代产生于美国，70 年代末期基本形成体系。①<strong>萌芽阶段</strong>（应用于个别重大项目研究）：1940 贝尔电话实验室首次提出系统工程名称；二战产生运筹学；1940–1945 曼哈顿计划；1945 兰德公司发明系统分析方法；1950 MIT 开设系统工程。②<strong>发展阶段</strong>（自觉应用理论和方法）：1957 哥德与麦克霍尔《系统工程》；1958 北极星导弹 PERT；1962 国防部 PPBS；1963 设立系/专业与学科委员会，1964 起年会。③<strong>成熟并继续发展</strong>（应用范围扩大）：1965《系统工程手册》（成熟标志）；1969 阿波罗登月；70 年代进入社会—技术 / 社会—经济系统；1972 国际应用系统分析研究所（17 国，维也纳）；1978 钱学森发文、1980 中国系统工程学会成立。</div></div>
  <div class="qa-item"><div class="qa-q" onclick="toggleAns(this)">为什么在「最优化观点」之下还要提出「满意性观点」？[[考点:discipline]]</div><div class="qa-a"><strong>为什么：</strong>对复杂系统的最优化并非易事，因为系统的目标是多个、甚至互相矛盾（如「物美价廉」），且要处理眼前与长远关系。<strong>是什么：</strong>不一定追求真正的「最优」，只要这个系统大家认为都满意就可以（如领导班子的组建）。<strong>注意：</strong>满意性并不否定整体最优化的目标导向，而是在多目标冲突下的现实取舍。</div></div>
  <div class="qa-item"><div class="qa-q" onclick="toggleAns(this)">社会经济系统有哪些特点？为什么它不适合做直接试验？[[考点:social-systems]]</div><div class="qa-a">五条：遵循因果规律；具有多重反馈；存在反直观性；存在时滞（延迟）效应；不适合做直接试验。讲义只列出特点，<strong>未展开解释原因</strong>；可结合「人是该类系统中的主体要素」「现实世界中最复杂的系统之一」理解，也可联系第六讲系统仿真——对难以建立物理模型和数学模型的对象系统，可通过仿真模型解决预测、分析和评价问题。</div></div>
  <div class="qa-item"><div class="qa-q" onclick="toggleAns(this)">系统工程的学科性质与研究内容特点是什么？[[考点:discipline]]</div><div class="qa-a">基本原则：把研究对象作为一个系统，从整体性角度分析、组织和管理。研究对象：具有普遍意义的系统，尤其大规模复杂系统。手段：以软为主、软硬结合。目的：使系统达到「最优的开发、最优的设计、最优的管理和最优的运行」。研究内容：「硬、软」兼施；涉及各种学科、各种领域；概念、原则、方法是主要的和本质的，数学方法与计算技术是工具与手段；系统中的人是最重要的要素，强调以人为中心。</div></div>
  <div class="qa-item"><div class="qa-q" onclick="toggleAns(this)">比较四家系统工程定义的侧重点。[[考点:engineering-definition]]</div><div class="qa-a">钱学森侧重<strong>组织管理的技术与科学方法</strong>（规划、研究、设计、制造、试验、使用）；切斯纳侧重<strong>按目标权衡求最优解/满意解</strong>并使组成部分互相适应；日本 JIS 侧重对<strong>构成要素、组织结构、信息流动、控制机构</strong>的分析与设计；《中国大百科全书》强调<strong>从整体出发</strong>、是系统科学直接改造世界的工程技术。综合定义：以系统为研究对象、组织协调各要素实现整体目标；是开发运行革新大规模复杂系统所需思想、程序、方法的总和。</div></div>
  <div class="qa-item"><div class="qa-q" onclick="toggleAns(this)">阿波罗计划为什么被作为系统工程的典型事例？[[考点:three-cases]]</div><div class="qa-a">规模与复杂度：11 年、255 亿美元、200 多所大学、80 多个机构、2 万多家承包企业、超过 30 万人、1000 多万件零部件、上万种科学技术。NASA 采用<strong>分级综合计划管理</strong>运作，实施了多项系统工程技术，1969 年成功使系统工程「大放异彩，引起世界关注」。</div></div>
 '''),
 ('practice', '✏️ 练习题', r'''
  <div class="sec-title">一、填空与简答</div>
  <div class="pq-item"><div class="pq-q" onclick="toggleAns(this)"><div class="pq-num">1</div><div>填空：系统工程于 20 世纪 ______ 年代产生于 ______，______ 年代末期基本形成体系；______ 年《系统工程手册》出版是成熟标志。[[考点:development]]</div></div><div class="pq-a"><span class="ans-tag">参考答案</span>40；美国；70；1965。</div></div>
  <div class="pq-item"><div class="pq-q" onclick="toggleAns(this)"><div class="pq-num">2</div><div>写出 1948 年「三论」的代表人物、著作/成果与核心思想。[[考点:three-theories]]</div></div><div class="pq-a"><span class="ans-tag">参考答案</span>维纳—《控制论》，信息与反馈的普遍性；香农—「A Mathematical Theory of Communication」，信源编码定理等三个定律；贝塔朗菲—讲授 General System Theory，系统的整体观念（开放性、自组织性、复杂性、整体关联性）。</div></div>
  <div class="pq-item"><div class="pq-q" onclick="toggleAns(this)"><div class="pq-num">3</div><div>列举系统工程的六个基本观点。[[考点:discipline]]</div></div><div class="pq-a"><span class="ans-tag">参考答案</span>系统（整体性）观点、整体最优化观点、满意性观点、综合运用技术的观点、定性与定量相结合的观点、实践性观点。</div></div>
  <div class="pq-item"><div class="pq-q" onclick="toggleAns(this)"><div class="pq-num">4</div><div>列举社会经济系统的五条规律与特点。[[考点:social-systems]]</div></div><div class="pq-a"><span class="ans-tag">参考答案</span>遵循因果规律；具有多重反馈；存在反直观性；存在时滞（延迟）效应；不适合做直接试验。</div></div>
  <div class="pq-item"><div class="pq-q" onclick="toggleAns(this)"><div class="pq-num">5</div><div>写出阿波罗登月计划的规模数据。</div></div><div class="pq-a"><span class="ans-tag">参考答案</span>先后 11 年、投资 255 亿美元、200 多所大学、机构 80 多个、承包企业 2 万多家、超过 30 万人、零部件 1000 多万件、上万种科学技术；NASA 采用分级综合计划管理。</div></div>
  <div class="pq-item"><div class="pq-q" onclick="toggleAns(this)"><div class="pq-num">6</div><div>简答：从哪四个侧面可以理解系统工程？[[考点:engineering-definition]]</div></div><div class="pq-a"><span class="ans-tag">参考答案</span>字义（从系统看工程 / 从工程看系统）；与一般工程的区别（研究对象、应用知识、考核效益三方面综合性）；系统工程学的组成（系统思想、程序体系、最优化方法）；组织管理侧面（融合各种管理技术形成新学科体系）。</div></div>
  <div class="sec-title">二、辨析题</div>
  <div class="pq-item"><div class="pq-q" onclick="toggleAns(this)"><div class="pq-num">7</div><div>「系统工程就是求最优解」这一说法是否准确？[[考点:discipline]]</div></div><div class="pq-a"><span class="ans-tag">参考答案</span>不准确。讲义先提出整体最优化观点，随后指出复杂系统目标多个甚至互相矛盾、最优化并非易事，因此在最优性观点之下提出「满意性」观点——不一定追求真正的「最优」，只要大家认为都满意即可。切斯纳定义中亦写「最优解（或满意解）」。</div></div>
 '''),
 ('keypoints', '⭐ 重难点', r'''
  <div class="sec-title">高频考点</div>
  <div class="keypoint"><div class="keypoint-num">1</div><div class="keypoint-body"><strong>时间线</strong>[[考点:development]]：1940 贝尔 / 1945 兰德 / 1957《系统工程》/ 1958 PERT / 1962 PPBS / 1965 手册 / 1969 阿波罗 / 1972 IIASA / 1978 钱学森 / 1980 学会。年份与事件一一对应最易失分。</div></div>
  <div class="keypoint"><div class="keypoint-num blue">2</div><div class="keypoint-body"><strong>四家定义 + 综合定义</strong>[[考点:engineering-definition]]：注意 JIS 强调「信息流动和控制机构」，大百科强调「系统科学直接改造世界的工程技术」。</div></div>
  <div class="keypoint"><div class="keypoint-num gold">3</div><div class="keypoint-body"><strong>六个基本观点</strong>[[考点:discipline]]，尤其是「并不完全追求局部最优」与「满意性观点」的因果关系，以及两个反面案例（前苏联开荒、我国过量采伐）。</div></div>
  <div class="keypoint"><div class="keypoint-num green">4</div><div class="keypoint-body"><strong>社会经济系统五特点</strong>[[考点:social-systems]]与第六讲系统动力学（多重反馈、时滞、反直观性）直接呼应，是跨讲综合题的高频结合点。</div></div>
  <div class="sec-title">易混点辨析</div>
  <table><tr><th>易混</th><th>辨析</th></tr>
    <tr><td>运筹学 vs 系统工程</td><td>二战期间产生运筹学，「被简单地认为就是系统工程」——这是萌芽阶段的早期认识，不等于两者等同。</td></tr>
    <tr><td>系统论 vs 系统思想 vs 系统工程</td><td>贝塔朗菲系统论提出整体观念；系统思想是辩证思维工具（哲学表达 / 定量表述）；系统工程是组织管理系统的技术、直接改造世界的工程技术。</td></tr>
    <tr><td>最优 vs 满意</td><td>整体最优化是目标导向；满意性是多目标冲突下的现实取舍。</td></tr>
    <tr><td>1940 vs 1945</td><td>1940 贝尔首次提出「系统工程」名称；1945 兰德公司发明「系统分析方法」。</td></tr>
  </table>
 '''),
 ]
},
]
