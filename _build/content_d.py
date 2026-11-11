# -*- coding: utf-8 -*-
"""ISM 应用文献、课程论文与全书速查页"""
UNITS = [
{
 'id': 10, 'file': 'unit/10.html', 'icon': '文', 'group': '课堂讨论',
 'title': 'ISM 应用案例与课程论文', 'tag': 'Papers',
 'subtitle': '翻转课堂汇报范例 · 五篇应用文献 · 建模流程与层级结果对照',
 'source': 'ISM/ 目录下 7 份 Markdown（PPT 汇报与提交论文 2 份、应用论文 5 份）',
 'desc': '课堂汇报范例 + 医院/城轨/煤矿/电商等 ISM 应用的分级结果',
 'tabs': [
 ('overview', '📋 文献总览', r'''
  
  <div class="sec-title">ISM 方法要点[[考点:common-methods]]</div>
  <div class="concept-grid">
    <div class="concept-item"><div class="term">① 作业范例[[考点:flipped-classroom]]</div><div class="def">翻转课堂论文 + PPT 演示了「选题 → 要素体系表 → 邻接矩阵 → 可达矩阵 → 级间分解 → 递阶图 → 分析 → 结论与建议」的<em>完整课程论文结构</em>，可直接对照第 9 单元 ISM 分组作业。</div></div>
    <div class="concept-item"><div class="term">② 方法变体[[考点:common-methods]]</div><div class="def">各文求可达矩阵的幂次不同：<code class="inline">(A+I)ʳ=(A+I)ʳ⁻¹</code>、<code class="inline">A+I≠(A+I)²=(A+I)³</code>、<code class="inline">M=(R+I)⁷</code>、<code class="inline">(A+I)²≠(A+I)³=(A+I)⁴</code>，可用来检验对布尔运算的理解。</div></div>
    <div class="concept-item"><div class="term">③ 结论写法[[考点:common-methods]]</div><div class="def">「表层 / 中层 / 深层因素」的表述方式，以及由递阶结构反推<em>管理对策</em>的论证链条。</div></div>
    <div class="concept-item"><div class="term">④ 方法局限[[考点:common-methods]]</div><div class="def">城轨论文指出 ISM「<em>最大的问题是推移律的假定</em>」，关系松紧由专家小组主观讨论确定，有时会造成客观结果很大偏差。</div></div>
  </div>
 '''),
 ('flipped', '⭐ 翻转课堂汇报范例', r'''
  <div class="sec-title">课题与问题</div>
  <p class="lead">课题名称：「基于 ISM 模型的翻转课堂教学效果影响因素分析」。翻转课堂通过信息化技术与学习理论、教学实践深度融合，将传统课堂和网络教学有机结合，实现「先学后教」；实践中存在课堂活跃度差、知识技能提升不明显、流于形式等问题。小组「选取了最主要的 <strong>9 个因素</strong>」，运用 ISM「建立了系统问题的<strong>四层递阶结构</strong>，得出影响翻转课堂教学效果的表层、中层及深层影响因素」。</p>
  <div class="card"><div class="card-title">PPT 第 3–4 页：定义与存在的问题</div>
    <p><strong>定义：</strong>学生首先在课外接触课程即将学习的新材料（通常是阅读文献和观看视频讲座），然后在课堂时间通过问题解决、讨论或辩论等方式完成知识的内化……把被动接受式学习和主动建构式学习的优点有机结合，做到输入输出双高效，在班级管理背景下实现个性化学习。</p>
    <p style="margin-bottom:0"><strong>存在的问题（教学效果不佳）：</strong>①课堂活跃度差——「有调查显示<strong>仅有 28.6% 的学生认为翻转课堂上气氛活跃</strong>」；②知识、技能提升不明显——通过考试分数、作品等考评结果与传统课堂学生对比没有明显提升；③流于形式——「形似」而非「神似」。原文说明一般影响因素从<strong>环境、教学策略、教师、学生自身、学习资源、教学评价</strong>六个维度分析。</p></div>
  <div class="sec-title">要素表 A · 论文表 1「影响翻转课堂教学效果的因素体系表」[[考点:flipped-classroom]]</div>
  <table><tr><th>代号</th><th>影响因素</th><th>涵义（原文摘要）</th></tr>
    <tr><td>S1</td><td>学习能力</td><td>树立正确的学习观，具有实践管理能力、自主学习能力、自我监督管理能力、协作学习能力、知识迁移能力、成果展示能力等</td></tr>
    <tr><td>S2</td><td>学习态度</td><td>学生主动学习并在学习过程中投入积极情感，产生强烈内在动力获得积极情感体验</td></tr>
    <tr><td>S3</td><td>翻转课堂教学能力</td><td>教师从传统课堂的讲授者变成翻转课堂的促进者和设计者</td></tr>
    <tr><td>S4</td><td>师生关系</td><td>师生在课内、课外互动中形成良好关系，会影响学生的学习成绩</td></tr>
    <tr><td>S5</td><td>信息技术</td><td>实现翻转课堂的信息化物质环境总和，包括硬件（网络、多媒体、教具）、软件（学科软件、微课录播软件）与网络学习平台</td></tr>
    <tr><td>S6</td><td>政策制度</td><td>学校管理者树立翻转课堂理念、成为引领者，鼓励教师信息素养培训，组织参与各类信息教育化会议</td></tr>
    <tr><td>S7</td><td>教学视频</td><td>适合翻转课堂使用、能高效完成知识传授的视频</td></tr>
    <tr><td>S8</td><td>学习任务</td><td>教师根据学生学习情况，对课堂活动进行科学设计和管理</td></tr>
    <tr><td>S9</td><td>评价与反馈</td><td>由多个评价主体从多个维度对学生的多元智能进行立体化评价；教师据反馈信息调整教学方案，有针对性地实现个性化教学</td></tr>
  </table>
  <div class="sec-title">要素表 B · PPT 第 5 页与论文第 8 页结论所用编号[[考点:flipped-classroom]]</div>
  <table><tr><th>代号</th><th>S1</th><th>S2</th><th>S3</th><th>S4</th><th>S5</th><th>S6</th><th>S7</th><th>S8</th><th>S9</th></tr>
    <tr><td><strong>因素</strong></td><td>信息技术</td><td>政策制度</td><td>师生关系</td><td>教学能力</td><td>学习态度</td><td>学习能力</td><td>教学视频</td><td>学习任务</td><td>评价与反馈</td></tr>
    <tr><td><strong>维度</strong></td><td>环境</td><td>环境</td><td>教学策略</td><td>教师</td><td>学生</td><td>学生</td><td>学习资源</td><td>学习资源</td><td>教学评价</td></tr>
  </table>
  <div class="alert alert-red"><strong>两套编号说明：</strong>论文表 1（S1=学习能力……S6=政策制度）与 PPT 第 5 页 / 论文第 8 页结论（S1=信息技术、S2=政策制度、S3=师生关系、S4=教学能力、S5=学习态度、S6=学习能力）是<strong>两套不同编号</strong>；两套 S7/S8/S9 恰好一致。论文第 8 页结论用的是<strong>表 B 编号</strong>，而表 4 分级用的是<strong>表 A 或另一套编号</strong>，两者不可混用。</div>
  <div class="sec-title">规范方法 5 步（论文第 3–5 页）</div>
  <div class="steps">
    <div class="step">确定系统要素：通过查阅文献、征询专家意见，确定 9 个主要因素，要素集 {Sᵢ | i=1,2,3,…,9}。</div>
    <div class="step">确定各相关因素关联性，构建 9 阶邻接矩阵 A（aᵢⱼ=1 表示 Sᵢ 直接影响 Sⱼ，否则为 0）。</div>
    <div class="step">求可达矩阵 M：构造 9 阶单位矩阵 I，不断计算 (A+I) 的幂，当 <code class="inline">(A+I)ʳ = (A+I)ʳ⁻¹</code> 时 <code class="inline">(A+I)ʳ⁻¹</code> 即 M；利用 MATLAB 编程计算（程序见论文第 10 页、PPT 第 8 页附录）。</div>
    <div class="step">求可达集、先行集和共同集，划分要素层次级别（表 2 定义式、表 3 与表 4）。区域判定：因 B(S)={S1,S4,S6} 且 R(S1)∩R(S4)∩R(S6)≠∅，「因此 9 个元素属于同一个区域」。</div>
    <div class="step">绘制翻转课堂教学效果多级递阶有向图（图 1）。</div>
  </div>
  <div class="sec-title">表 3 · 可行集 / 先行集 / 共同集（第 5 页）</div>
  <table><tr><th>Sᵢ</th><th>R(Sᵢ)</th><th>A(Sᵢ)</th><th>C(Sᵢ)</th><th>B(S)</th></tr>
    <tr><td>1</td><td>1,2,7,8</td><td>1</td><td>1</td><td>1</td></tr>
    <tr><td>2</td><td>2,7,8</td><td>1,2</td><td>2</td><td></td></tr>
    <tr><td>3</td><td>3,5,7,8,9</td><td>3,9</td><td>3,9</td><td></td></tr>
    <tr><td>4</td><td>4,7,8</td><td>4</td><td>4</td><td>4</td></tr>
    <tr><td>5</td><td>5,7,8</td><td>3,5,9</td><td>5</td><td></td></tr>
    <tr><td>6</td><td>6,7,8</td><td>6</td><td>6</td><td>6</td></tr>
    <tr><td>7</td><td>7,8</td><td>1,3,4,5,6,7,8,9</td><td>7,8</td><td></td></tr>
    <tr><td>8</td><td>7,8</td><td>1,3,4,5,6,7,8,9</td><td>7,8</td><td></td></tr>
    <tr><td>9</td><td>3,5,7,8,9</td><td>3,9</td><td>3,9</td><td></td></tr>
  </table>
  <div class="sec-title">表 4 · 级间分解结果（四层）与实用方法对照[[考点:flipped-classroom]]</div>
  <div class="layer"><div class="layer-tag">第 1 层</div><div class="layer-body">7, 8</div></div>
  <div class="layer"><div class="layer-tag l2">第 2 层</div><div class="layer-body">2, 4, 5, 6</div></div>
  <div class="layer"><div class="layer-tag l3">第 3 层</div><div class="layer-body">3, 9</div></div>
  <div class="layer"><div class="layer-tag l4">第 4 层</div><div class="layer-body">1</div></div>
  <div class="card"><p>PPT 第 10 页多级递阶有向图文字（自上而下）：<code class="inline">8 7 / 6 5 4 2 / 3 9 / 1</code>，与表 4 数字一致（顺序不同）。</p>
    <p style="margin-bottom:0">论文第 7 页实用方法层次化原文：「该系统中的要素可以分为<strong>三个层次</strong>：S7,S8 为第一层次，S2,S4,S5,S6,S9 属于第二层次，S3 属于第三层次，S1 为第四层次。与前面使用规范方法得到的多级低阶有向图对比，发现结果一致。」</p></div>
  <div class="sec-title">实用方法 3 步（论文第 6–8 页）</div>
  <ol class="styled">
    <li>判定二元关系，建立可达矩阵及其缩减矩阵：方格图用 V / A / X 标识（V 行要素直接影响列要素，A 列要素对行要素有直接影响，X 行列互相影响），加单位矩阵得可达矩阵。</li>
    <li>对缩减矩阵层次化处理：「在具有强连接关系的要素（S7 与 S8，S5 与 S9）中去除 S8 和 S9，得到缩减可达矩阵 M′」；再按每行「1」的多少由少到多排列，从左上到右下依次分解最大单位矩阵，得 M″。</li>
    <li>建立解释结构模型（图 3）。</li>
  </ol>
  <div class="sec-title">分析结论（论文第 8 页，5 点，采用 PPT 编号体系）</div>
  <div class="card"><ol class="styled">
    <li>表层影响因素是教学视频 (S7) 和学习任务 (S8)。中层是信息技术 (S1)、教学能力 (S4)、学习态度 (S5) 和自主学习能力 (S6)。深层又分两个层次三个因素：评价与反馈 (S9)、师生关系 (S3) 和政策制度 (S2)。</li>
    <li>直接因素是教学视频 (S7) 和学习任务 (S8)，是翻转课堂课程体系的两大重要组成部分；另有信息技术 (S1) 也会对教学效果产生直接影响。</li>
    <li>老师的教学能力 (S4) 决定教学视频 (S7) 和学习任务 (S8) 的质量；老师应根据学生的学习态度 (S5) 和自主学习能力 (S6) 及时调整二者。</li>
    <li>融洽的师生关系 (S3) 与学习态度 (S5) 紧密相关；老师最终确定的评价考核 (S9) 形式与指标（考试难度、作品完成周期）会一定程度上影响学习态度 (S5) 和师生关系 (S3)。</li>
    <li>最底层（深层）的影响因素是政策制度 (S2)，指学校树立翻转课堂的规范标准和国家的推动性政策（影响信息技术 S1 的发展）；评价与反馈 (S9) 用于考察是否达成了政策制度的标准。</li>
  </ol>
    </div>
  <div class="sec-title">结论与建议（论文第 9 页 / PPT 第 12 页，4 条）</div>
  <div class="steps">
    <div class="step"><strong>重新构建教师角色</strong>：教师 + 视频研发者 + 沙龙/实践引导者 + 辅导者，对教学能力、时间精力要求更高。</div>
    <div class="step"><strong>重视视频和学习任务的设计</strong>：视频要结构合理、条理清晰、声画清晰、互动性强、有吸引力、能引导思考（巧用停顿）；提供引导性强、结构清晰的视频副本；学习任务要尊重学生个性、认知及情感需求，创造性设计探究活动和交流活动；教师要成为课堂中的组织者、参与者和对话者。</div>
    <div class="step"><strong>改变（重视）师生关系</strong>：从传统的「控制」「对立」走向「交往」「对话」。</div>
    <div class="step"><strong>政策制度的持续支持</strong>：主流教室设计不适合交流沟通（讲台立于教室前方且高于学生座位、学生座位不可移动等是待改善的硬件阻力）；国内高校普遍重科研轻教学，可考虑推广名师视频、标化设计流程实现课程可复制性，甚至将翻转课堂教学效果纳入考核、评优体系。</div>
  </div>
 '''),
 ('papers', '📚 五篇应用文献', r'''
  <div class="sec-title">① 医院经营效益的解释结构模型（2 页）[[考点:paper-models]]</div>
  <div class="card"><div class="card-title">研究对象与要素</div><p>期刊栏目「经济论丛」，作者◆李红（保定市第三医院）。关键问题：<strong>医院经营效益欠佳 S0</strong>。表 1「主要导致因素」：1 总体服务质量不佳、患者数量少 S1；2 高精尖的医疗技术和医疗设备缺乏 S2；3 服务态度等医疗服务软件有待提高 S3；4 关键人才缺乏 S4；5 薪酬激励等管理制度体系欠缺 S5；6 医疗服务监督不力 S6；7 医院信息化水平不足 S7；8 医院各科室间协调配合不力 S8；9 医院资源配置不当 S9；10 医院发展规划不明确 S10；11 医院组织结构及职能划分混乱 S11。</p>
    <p style="margin-bottom:0"> 原文称「影响医院经营效益的主要导致要素有 10 个」，但表内列出 S0 及 1–11 共 11 个因素；表 2 说明写「i，j = 0，1，2，……7」与 12×12 矩阵不符。</p></div>
  <div class="card"><div class="card-title">方法特点与分级结果</div>
    <p>「由于医院经营效益的各个影响因素间存在关系的复杂性和非直接性，要直接得出系统各因素的邻接矩阵比较困难……可以根据可达矩阵系统因素的关联情况，<strong>直接由系统因素的关系得出可达矩阵</strong>，这在面向社会经济系统的因素关系分析中更为可行」；填影响关系表（Si 对 Sj 有影响填 1，无影响填 0；对有相互影响的因素取影响大的一方），计算 R(Sᵢ)、A(Sᵢ)、R∩A，再做区域划分、级间划分和强连通块划分。</p>
    <div class="layer"><div class="layer-tag">L1</div><div class="layer-body">{S0}</div></div>
    <div class="layer"><div class="layer-tag l2">L2</div><div class="layer-body">{S1}</div></div>
    <div class="layer"><div class="layer-tag l2">L3</div><div class="layer-body">{S2，S3，S4}</div></div>
    <div class="layer"><div class="layer-tag l3">L4</div><div class="layer-body">{S7，S8}</div></div>
    <div class="layer"><div class="layer-tag l3">L5</div><div class="layer-body">{S6，S9，S10}</div></div>
    <div class="layer"><div class="layer-tag l4">L6</div><div class="layer-body">{S5，S11}</div></div>
    <p style="margin-bottom:0"><strong>四个最低一级导致因素与对策：</strong>①医院发展规划不合理（人才规划、信息化规划、高精尖技术设备规划缺失）；②薪酬激励等制度不健全；③资源配置不当；④组织结构和职能配置混乱。原文对策：「关键是要做好科学合理的中远期发展规划，加强薪酬激励等制度体系建设。厘清组织结构和职能配置，优化配置医院各种资源……必须从以上的几个方面同时着手。」</p></div>
  <div class="sec-title">② 基于解释结构模型的城市轨道交通系统优化（7 页）[[考点:paper-models]]</div>
  <div class="card"><p>《北京交通大学学报》第 35 卷第 5 期，2011 年 10 月，作者李春。目标：用 ISM 对城市轨道交通系统体系结构框架进行优化分析，搭建基本顶层框架模型。引言数据：「据国家统计局最近数据, 我国目前设市的城市达 650 余个, 其中百万人口以上的特大城市 120 多个」。表 1 给出 <strong>15 个功能要素 S1–S15</strong>：S1 列车运行安全防护系统(ATP)、S2 列车定位与自动跟踪系统、S3 列车操纵与速度控制系统(ATO)、S4 紧急事故处置及救援系统、S5 突发公共事件应急处置系统、S6 突发灾害应急处置系统、S7 旅客乘车服务系统、S8 运营设备与设施综合监控系统(ISCS)、S9 自动售检票系统、S10 客流信息实时预报与分流提示系统、S11 列车运行调度系统、S12 营运管理信息系统、S13 运营企业资源管理信息系统、S14 业务办公自动化系统、S15 运营经济成本核算系统。服务目标为「安全、优质、高效、经济」。</p></div>
  <div class="card"><div class="card-title">建模与分级结果</div>
    <p>结构建模：专家分析法构建邻接矩阵 A → 按布尔算法由 <code class="inline">A+I ≠ (A+I)² = (A+I)³</code> 求可达矩阵 → 计算 R、A → 区域划分 → 级间划分（依据 <code class="inline">R(nᵢ)=R(nᵢ)∩A(nᵢ)</code>）→ 强连通块划分。共同集 <code class="inline">T = {2, 6, 9, 12, 13}</code>，「整个城市轨道交通系统可划分为 5 个连通域」：{1,2,3,4,5,7,11}、{1,3,4,5,6,7,8,10,11}、{12,14}、{7,8,9,10,15}、{13,14,15}。</p>
    <div class="layer"><div class="layer-tag">最上级 L1</div><div class="layer-body">{1, 7, 8, 14}</div></div>
    <div class="layer"><div class="layer-tag l2">L2</div><div class="layer-body">{5, 10, 12, 15}</div></div>
    <div class="layer"><div class="layer-tag l3">L3</div><div class="layer-body">{3, 4, 9, 13}</div></div>
    <div class="layer"><div class="layer-tag l4">L4</div><div class="layer-body">{11}</div></div>
    <div class="layer"><div class="layer-tag l4">L5</div><div class="layer-body">{2, 6}</div></div>
    <p style="margin-bottom:0">「以上要素 3 和 4 的行和列完全相同，是强连通块，取一个代表即可。」表 3 把 15 个子系统归为 4 大类：行车安全保障系统、旅客服务保障系统、公共安全保障系统、运营资源保障及管理信息系统。</p></div>
  <div class="alert alert-blue"><strong>方法批评（第 6–7 页）：</strong>采用 ISM「最大的问题是<strong>推移律的假定</strong>」，实际要素间有时有反馈关系、有时仅是信号关联，「关系」的松紧耦合由专家小组主观讨论确定，有时会造成客观结果很大偏差；可用「模糊偏好」「模糊聚类」优化，但会增加客观上的复杂性。数学计算得出的结构模型仅提供参考，须「再次回到专家系统，进行实际环境的模拟和优化」。</div>
  <div class="sec-title">③ 基于解释结构模型的煤矿安全主要影响因素分析（3 页）[[考点:paper-models]]</div>
  <div class="card"><p>《统计与决策》2010 年第 19 期（总第 319 期）178–180 页，作者关维娟、何刚、陈清华、唐明云（安徽理工大学）。摘要：「筛选并确定了煤矿安全的 <strong>48 个主要影响因素</strong>……<strong>员工自主管理、安全素质等 26 个因素</strong>对煤矿安全产生直接影响，是表层直接影响因素；<strong>从业年限、人力资源管理等 18 个因素</strong>为中间层间接影响因素；<strong>安全文化、国家行业法律法规等 4 个因素</strong>为深层根本影响因素。」正文「本文建立了解释结构模型的 <strong>49 个要素</strong>」，S49 为「煤矿安全水平」，影响因素为 S1–S48。</p>
    <p>要素按人的层面、自然条件层面、安全管理层面、装备水平层面、法制监管层面、经济利益层面、安全科技层面分类；举例：S1 安全素质、S3 自主管理、S17 安全文化、S18 瓦斯及煤尘、S27 通风系统、S38 国家法律法规、S44 国家宏观调控、S47 超产、S48 开采设计、S49 煤矿安全水平。</p></div>
  <div class="card"><div class="card-title">建模与结论</div>
    <p>建立 49 阶关联矩阵 R（「1」有直接影响，「0」无直接影响），<code class="inline">M=(R+I)⁽ⁿ⁺¹⁾=(R+I)ⁿ</code>，通过 Matlab 得 <code class="inline">M=(R+I)⁷</code>；用 <code class="inline">R(Sᵢ)∩A(Sᵢ)=R(Sᵢ)</code> 判高层级。结果：「煤矿安全系统是一个具有 <strong>10 级的多层级递阶结构</strong>」——第二级因素为表层直接影响因素；第三至七级为中层间接影响因素；第八至十级（国家行业法律法规、政府安全监察体系、煤矿自身安全监管体系、安全文化等）为深层根本因素。</p>
    <p style="margin-bottom:0"><strong>对策：</strong>「要根本性提高煤矿安全水平，需要从制定完善的国家法律法规、规范政府监察体系、提高煤矿自身监管水平和加强煤矿企业安全文化建设入手」。</p></div>
  <div class="sec-title">④ 基于解释结构模型的电子商务项目风险分析（3 页）[[考点:paper-models]]</div>
  <div class="card"><p>《中国管理信息化》2010 年 12 月第 13 卷第 24 期，69–71 页，作者费小燕（佛山职业技术学院）。「将影响电子商务项目成功的风险分成 <strong>12 种</strong>」：S1 项目团队、S2 物理风险、S3 信息传达风险、S4 技术风险、S5 项目规模风险、S6 商业风险、S7 客户相关风险、S8 管理风险、S9 人员风险、S10 安全与信誉风险、S11 市场环境、S12 需求不明确。</p></div>
  <div class="card"><div class="card-title">建模与三层结果</div>
    <p>二元关系图符号：∨ 上位因素影响下位因素，∧ 下位因素影响上位因素，× 相互影响，O 无关系。关联矩阵 A 取值原则 4 条。布尔运算得 <code class="inline">(A+I)² ≠ (A+I)³ = (A+I)⁴</code>，故 <code class="inline">M = (A+I)³</code>。划去行列完全相同的 S1、S3、S4、S5、S8、S9、S10 得缩减矩阵 M′；M\* 行列顺序为 S2、S6、S12、S7、S11。</p>
    <div class="layer"><div class="layer-tag">第一层</div><div class="layer-body">S2 物理风险、S6 商业风险（表层 / 直接风险，可控性最强）</div></div>
    <div class="layer"><div class="layer-tag l2">第二层</div><div class="layer-body">S1、S3、S4、S5、S8、S9、S10、S12（中层，可控性较强，应着重分析和控制）</div></div>
    <div class="layer"><div class="layer-tag l3">第三层</div><div class="layer-body">S7 客户相关风险、S11 市场环境风险（深层，决定项目能否成功实施；对实施者不可控，须全过程密切关注并适应）</div></div>
    <p style="margin-bottom:0"><strong>4 结论：</strong>ISM 是结构模型化技术的一种，以定性分析为主、属于概念模型，可把模糊不清的思想看法转化为直观的具有良好结构关系的模型；运用 ISM 找出递阶层次关系，使管理者在不能全面兼顾时抓住主要矛盾和根本矛盾，寻找合理措施，提高管理效率。</p></div>
  
 '''),
 ('method', '🧭 各文共用的 ISM 方法要点', r'''
  <div class="sec-title">定义与起源[[考点:common-methods]]</div>
  <div class="card"><p>解释结构模型法 Interpretative Structural Modeling（ISM）是<strong>结构模型化技术的一种</strong>，<strong>1973 年由美国 J·华费尔教授</strong>（城轨作「J. 华费尔特教授」，电商作「Warfield 教授」）为分析复杂的社会经济系统有关问题而开发；特点是将复杂系统分解为若干系统要素，利用实践经验、知识及计算机帮助，最终构成一个<strong>多级递阶的结构模型</strong>；属于<strong>概念模型</strong>，以定性分析为主，可把模糊不清的思想、看法转化为直观的具有良好结构关系的模型。</p></div>
  <div class="sec-title">两套工作程序表述[[考点:common-methods]]</div>
  <div class="compare-grid">
    <div class="compare-card"><div class="compare-head b">医院论文 · 6 步</div><ul class="compare-body"><li>1 组织实施 ISM 小组（成员一般 <strong>10 人左右</strong>为宜）</li><li>2 设定关键问题（须以文字形式作出规定）</li><li>3 选择构成系统的要素（制定要素明细表备用）</li><li>4 例举各导致因素的相关性，建立可达矩阵</li><li>5 对可达矩阵分解后建立结构模型</li><li>6 根据结构模型建立解释结构模型，并对层次陈列结果进行相关分析</li></ul></div>
    <div class="compare-card"><div class="compare-head g">城轨论文 · 6 步</div><ul class="compare-body"><li>¹ 实施 ISM 小组（<strong>技术专家、协调人、参与者</strong>三方面人员）</li><li>º 设定关键问题，选择导致因素，建立系统要素关系表</li><li>» 列举各导致因素的相关性</li><li>¼ 按关联强度建立<strong>邻接矩阵</strong></li><li>½ 通过矩阵运算求出<strong>可达矩阵</strong></li><li>¾ 对可达矩阵分解后建立结构模型</li></ul></div>
    <div class="compare-card"><div class="compare-head r">集合与判定</div><ul class="compare-body"><li>可达集 R(Sᵢ)：由 Sᵢ 到达的诸要素</li><li>先行集/前因集 A(Sᵢ)：可到达 Sᵢ 的诸要素</li><li>共同集 C 或 T = R∩A</li><li>满足 <strong>R(Sᵢ)∩A(Sᵢ)=R(Sᵢ)</strong> 者为最高级/高层级要素</li><li>去掉最高级要素后重复，即可分层</li></ul></div>
  </div>
  <div class="sec-title">各文求可达矩阵的幂次对照[[考点:common-methods]]</div>
  <table><tr><th>文献</th><th>布尔运算式</th><th>可达矩阵</th></tr>
    <tr><td>翻转课堂论文</td><td>(A+I)ʳ = (A+I)ʳ⁻¹ 时收敛（MATLAB 编程，附录给出程序）</td><td>M = (A+I)ʳ⁻¹</td></tr>
    <tr><td>医院论文</td><td>不由邻接矩阵推算，「直接由系统因素的关系得出可达矩阵」</td><td>影响关系表（取影响大的一方）</td></tr>
    <tr><td>城轨论文</td><td>A+I ≠ (A+I)² = (A+I)³</td><td>M = (A+I)²（原文称按布尔算法计算）</td></tr>
    <tr><td>煤矿论文</td><td>M=(R+I)⁽ⁿ⁺¹⁾=(R+I)ⁿ ≠ … ≠ (R+I)</td><td>M = (R+I)⁷</td></tr>
    <tr><td>电商论文</td><td>(A+I)² ≠ (A+I)³ = (A+I)⁴</td><td>M = (A+I)³</td></tr>
  </table>
  <div class="alert alert-blue"><strong>共同后续步骤：</strong>区域划分 → 级间划分 → 强连通块划分；缩减矩阵 M′ 与层次化处理矩阵 M\*（按每行「1」的个数由少到多排列，从左上到右下分解最大单位矩阵）；最后绘制递阶有向图并写成解释结构模型与对策。</div>
  <div class="sec-title">与讲义口径的对照[[考点:common-methods]]</div>
  <table><tr><th>项目</th><th>第五讲讲义</th><th>应用文献</th></tr>
    <tr><td>提出者与年份</td><td>美国华费尔特教授，1973</td><td>J·华费尔 / J. 华费尔特 / Warfield，1973</td></tr>
    <tr><td>可达矩阵</td><td>M=(A+I)ʳ，Ar−1=Ar 时 Ar−1=M</td><td>各文收敛幂次不同，均按布尔代数</td></tr>
    <tr><td>分层依据</td><td>规范方法 C(Si)=R(Si)；实用方法按每行 1 的个数重排并分解最大单位矩阵</td><td>R(Sᵢ)∩A(Sᵢ)=R(Sᵢ)；M\* 分解最大单位矩阵</td></tr>
    <tr><td>缩减</td><td>强连接要素只保留代表要素</td><td>划去行列完全相同的节点（电商划去 7 个）</td></tr>
    <tr><td>局限</td><td>级与级间不存在反馈回路；逻辑关系依赖经验</td><td>城轨：最大的问题是「推移律的假定」</td></tr>
  </table>
 '''),
 ('qa', '❓ 重点问答', r'''
  <div class="qa-item"><div class="qa-q" onclick="toggleAns(this)">翻转课堂汇报范例的完整结构是什么？为什么它适合作为课程论文模板？[[考点:flipped-classroom]]</div><div class="qa-a">结构：选题与问题（翻转课堂定义、3 个问题、28.6% 数据）→ 要素体系表（9 个因素、6 个维度）→ 邻接矩阵 A → 可达矩阵 M（MATLAB）→ 可达集/先行集/共同集与区域判定 → 表 4 级间分解（4 层）→ 多级递阶有向图 → 基于模型的 5 点分析 → 4 条结论与建议 → 附录程序。它同时演示了规范方法与实用方法，并给出「表层/中层/深层」的结论写法与由结构反推对策的论证链条，正好覆盖第 9 单元 ISM 分组作业的全部要求。</div></div>
  <div class="qa-item"><div class="qa-q" onclick="toggleAns(this)">翻转课堂案例的表 4 四级分解结果是什么？[[考点:flipped-classroom]]</div><div class="qa-a">第 1 层：7, 8；第 2 层：2, 4, 5, 6；第 3 层：3, 9；第 4 层：1。PPT 第 10 页递阶图文字自上而下为 8 7 / 6 5 4 2 / 3 9 / 1，与表 4 数字一致。</div></div>
  <div class="qa-item"><div class="qa-q" onclick="toggleAns(this)">电子商务项目风险的三层结果与管理对策是什么？[[考点:paper-models]]</div><div class="qa-a">第一层 S2 物理风险、S6 商业风险——最直接、最易发生作用但可控性最强，细致分析严格控制即可把不确定性降到最低；第二层 S1、S3、S4、S5、S8、S9、S10、S12——受第三层影响又直接作用于第一层，可控性较强，管理者应着重分析和控制；第三层 S7 客户相关风险、S11 市场环境风险——最深层、决定项目能否成功实施，对实施者不可控，但可全过程密切关注并努力适应其变化。</div></div>
  <div class="qa-item"><div class="qa-q" onclick="toggleAns(this)">城市轨道交通文献如何批评 ISM 方法？[[考点:common-methods]]</div><div class="qa-a">「采用 ISM 最大的问题是<strong>推移律的假定</strong>」：实际要素间有时有反馈关系、有时仅是信号关联；「关系」的松紧耦合由专家小组主观讨论确定，有时会造成客观结果很大偏差；可用「模糊偏好」和「模糊聚类」优化，但会增加客观上的复杂性。因此数学计算得出的结构模型仅提供参考依据，须「再次回到专家系统，进行实际环境的模拟和优化，才能得到最终的解释结构模型」。</div></div>
  <div class="qa-item"><div class="qa-q" onclick="toggleAns(this)">医院经营效益文献为什么不从邻接矩阵推算可达矩阵？[[考点:common-methods]]</div><div class="qa-a">因为「医院经营效益的各个影响因素间存在关系的复杂性和非直接性，要直接得出系统各因素的邻接矩阵比较困难」，所以根据可达矩阵系统因素的关联情况，<strong>直接由系统因素的关系得出可达矩阵</strong>；原文认为这在面向社会经济系统的因素关系分析中更为可行。做法是填影响关系表：Si 对 Sj 有影响填 1，无影响填 0；对有相互影响的因素取影响大的一方。</div></div>
  <div class="qa-item"><div class="qa-q" onclick="toggleAns(this)">煤矿安全文献给出的分层计数与结论是什么？[[考点:paper-models]]</div><div class="qa-a">摘要：48 个主要影响因素中，26 个（员工自主管理、安全素质等）为表层直接影响因素，18 个（从业年限、人力资源管理等）为中层间接影响因素，4 个（安全文化、国家行业法律法规等）为深层根本影响因素。正文：49 个要素（S49 为煤矿安全水平）、10 级多层级递阶结构，第二级为表层，第三至七级为中层，第八至十级为深层。对策：从完善国家法律法规、规范政府监察体系、提高煤矿自身监管水平、加强安全文化建设入手。</div></div>
 '''),
 ('practice', '✏️ 自测题', r'''
  <div class="pq-item"><div class="pq-q" onclick="toggleAns(this)"><div class="pq-num">1</div><div>写出翻转课堂案例表 4 的四层分解结果，以及 PPT 第 4 页的调查数据。[[考点:flipped-classroom]]</div></div><div class="pq-a"><span class="ans-tag">参考答案</span>第 1 层 7,8；第 2 层 2,4,5,6；第 3 层 3,9；第 4 层 1。调查数据：仅有 <strong>28.6%</strong> 的学生认为翻转课堂上气氛活跃。</div></div>
  <div class="pq-item"><div class="pq-q" onclick="toggleAns(this)"><div class="pq-num">2</div><div>写出医院经营效益文献 L1–L6 的分级结果。[[考点:paper-models]]</div></div><div class="pq-a"><span class="ans-tag">参考答案</span>L1={S0}；L2={S1}；L3={S2,S3,S4}；L4={S7,S8}；L5={S6,S9,S10}；L6={S5,S11}。</div></div>
  <div class="pq-item"><div class="pq-q" onclick="toggleAns(this)"><div class="pq-num">3</div><div>写出城市轨道交通文献的 5 级划分与共同集 T。[[考点:paper-models]]</div></div><div class="pq-a"><span class="ans-tag">参考答案</span>T={2,6,9,12,13}；L1={1,7,8,14}；L2={5,10,12,15}；L3={3,4,9,13}；L4={11}；L5={2,6}。要素 3 和 4 的行列完全相同，是强连通块，取一个代表即可。</div></div>
  <div class="pq-item"><div class="pq-q" onclick="toggleAns(this)"><div class="pq-num">4</div><div>写出电子商务项目风险文献的三层结果与可达矩阵表达式。[[考点:paper-models]]</div></div><div class="pq-a"><span class="ans-tag">参考答案</span>(A+I)²≠(A+I)³=(A+I)⁴，故 M=(A+I)³。第一层 S2、S6；第二层 S1、S3、S4、S5、S8、S9、S10、S12；第三层 S7、S11。</div></div>
  <div class="pq-item"><div class="pq-q" onclick="toggleAns(this)"><div class="pq-num">5</div><div>填空：煤矿安全文献共 ______ 个要素、______ 个主要影响因素，表层/中层/深层分别为 ______ / ______ / ______ 个，可达矩阵 M=______。[[考点:paper-models]]</div></div><div class="pq-a"><span class="ans-tag">参考答案</span>49；48；26；18；4；M=(R+I)⁷。</div></div>
  <div class="pq-item"><div class="pq-q" onclick="toggleAns(this)"><div class="pq-num">6</div><div>把五篇文献的可达矩阵求法各写一句。[[考点:common-methods]]</div></div><div class="pq-a"><span class="ans-tag">参考答案</span>翻转课堂：(A+I)ʳ=(A+I)ʳ⁻¹ 收敛（MATLAB）；医院：直接由因素关系得出可达矩阵；城轨：A+I≠(A+I)²=(A+I)³；煤矿：M=(R+I)⁷；电商：(A+I)²≠(A+I)³=(A+I)⁴，M=(A+I)³。</div></div>
 '''),
 ('keypoints', '⭐ 重难点', r'''
  <div class="sec-title">核心记忆点</div>
  <div class="keypoint"><div class="keypoint-num">1</div><div class="keypoint-body"><strong>翻转课堂范例</strong>[[考点:flipped-classroom]]：9 要素、两套编号、表 3、表 4 四层、5 点分析、4 条建议、28.6%。最可能作为「给出一个 ISM 应用，请说明其建模流程与结论」的题型。</div></div>
  <div class="keypoint"><div class="keypoint-num blue">2</div><div class="keypoint-body"><strong>四组分级数字</strong>[[考点:paper-models]]：翻转课堂 7,8 / 2,4,5,6 / 3,9 / 1；医院 L1–L6；城轨 L1–L5；电商三层。数字不要串。</div></div>
  <div class="keypoint"><div class="keypoint-num gold">3</div><div class="keypoint-body"><strong>方法变体</strong>[[考点:common-methods]]：可达矩阵的四种幂次写法与「医院直接写可达矩阵」的特殊做法；城轨对「推移律假定」的批评。</div></div>
  
 '''),
 ]
},
{
 'id': 11, 'file': 'unit/REFERENCE.html', 'icon': '∑', 'group': '速查',
 'title': '名词 · 公式 · 模型速查', 'tag': 'Reference',
 'subtitle': '全书术语、公式、模型流程、年份人物、关键数字一页速查',
 'source': '全书 6 讲讲义 + 2 个案例 + 讨论课材料 + ISM 应用文献（汇总）',
 'desc': '考前速查：术语、公式规则、流程主线、年份人物、数字与自测题',
 'tabs': [
 ('overview', '📋 速查索引', r'''
  <div class="sec-title">全书单元地图</div>
  <div class="mindmap"><div class="mindmap-center">管理系统工程 · 全书速查</div>
    <div class="mindmap-branches">
      <div class="branch"><div class="branch-head red">课程讲义 1–3</div><ul class="branch-body">
        <li>1 绪论：泡茶问题、线性规划引题</li>
        <li>2 系统与系统思想：属性、分类、结构功能、思想演变</li>
        <li>3 系统工程概述：三论、三阶段、定义、基本观点</li>
      </ul></div>
      <div class="branch"><div class="branch-head blue">课程讲义 4–6</div><ul class="branch-body">
        <li>4 方法论：霍尔 / 切克兰德 / SA / 七步成诗</li>
        <li>5 结构化模型：ISM 实用与规范方法</li>
        <li>6 系统动力学：流图与 DYNAMO 方程</li>
      </ul></div>
      <div class="branch"><div class="branch-head gold">案例与讨论</div><ul class="branch-body">
        <li>7 曼哈顿计划、8 贝尔电话实验室</li>
        <li>9 都江堰 / 港珠澳大桥 / ISM 分组讨论</li>
        <li>10 ISM 应用文献与课程论文范例</li>
      </ul></div>
      <div class="branch"><div class="branch-head green">六个速查表</div><ul class="branch-body">
        <li>名词与缩写 · 公式与规则[[考点:quick-reference]]</li><li>模型流程主线 · 年份与人物[[考点:quick-reference]]</li>
        <li>关键数字[[考点:quick-reference]] · 自测题[[考点:self-test]]</li>
      </ul></div>
    </div>
  </div>
  <div class="sec-title">一条贯穿全书的逻辑链[[考点:core-topics]]</div>
  <div class="flow"><span>系统是什么（第 2 讲）</span><i>→</i><span>系统工程是什么（第 3 讲）</span><i>→</i><span>怎么按程序做（第 4 讲）</span><i>→</i><span>怎么把结构建出来（第 5 讲 ISM）</span><i>→</i><span>怎么把动态行为仿出来（第 6 讲 SD）</span><i>→</i><span>在真实复杂系统中验证（第 7–10 单元）</span></div>
  <div class="alert alert-blue">两条常考对照：<strong>ISM = 静态的层次结构（无反馈回路）</strong> vs <strong>SD = 动态的多重信息反馈（有时滞、反直观）</strong>；<strong>霍尔 = 优化分析 / 定量 / 硬系统</strong> vs <strong>切克兰德 = 比较学习 / 定性定量结合 / 软系统</strong>。</div>
  <div class="sec-title">考试题型与分值分布[[考点:exam-format]]</div>
  <p>论述 30 分、综合 30 分、问答 20 分、填空 10 分、判断 10 分，共 100 分。</p>
 '''),
 ('terms', '📖 名词与缩写', r'''
  <div class="sec-title">方法与模型缩写[[考点:quick-reference]]</div>
  <table><tr><th>缩写 / 术语</th><th>含义</th><th>出处</th></tr>
    <tr><td>SE</td><td>系统工程：开发、运行、革新大规模复杂系统所需思想、程序、方法的总和</td><td>第 3、4 讲</td></tr>
    <tr><td>SA</td><td>系统分析：为决策者选择满意的系统方案提供决策依据的分析研究过程；SE 的核心内容</td><td>第 4 讲</td></tr>
    <tr><td>ISM</td><td>解释结构模型（原文括注 Interactive Structure Modeling），1973 年美国华费尔特教授提出</td><td>第 5 讲</td></tr>
    <tr><td>SD</td><td>System Dynamics 系统动力学，J.W. Forrester（MIT）</td><td>第 6 讲</td></tr>
    <tr><td>DYNAMO</td><td>SD 使用的仿真语言，含 L / R / A / C / N 五类方程</td><td>第 6 讲</td></tr>
    <tr><td>L / R / A</td><td>水准变量（Level）/ 速率变量（Rate）/ 辅助变量</td><td>第 6 讲</td></tr>
    <tr><td>PERT / PPBS</td><td>计划评审技术（1958 北极星导弹）/ 规划、计划、预算系统（1962 美国国防部）</td><td>第 3 讲</td></tr>
    <tr><td>JIS</td><td>日本工业标准，给出系统工程的定义之一</td><td>第 3 讲</td></tr>
    <tr><td>IIASA</td><td>国际应用系统分析研究所，1972 年由 17 国在维也纳成立</td><td>第 3 讲</td></tr>
    <tr><td>5W1H</td><td>What / Why / Who / Where / When / How，做好初步 SA 的基本线索</td><td>第 4 讲</td></tr>
    <tr><td>80/20</td><td>麦肯锡第 3 步「淘汰非关键问题」与工作计划里程碑的思考方式</td><td>第 4 讲</td></tr>
    <tr><td>ATP / ATO / ISCS / PIS / FAS</td><td>列车运行安全防护 / 列车操纵与速度控制 / 综合监控 / 旅客信息 / 火灾自动报警系统</td><td>第 10 单元（城轨文献）</td></tr>
  </table>
  <div class="sec-title">矩阵与集合符号[[考点:quick-reference]]</div>
  <table><tr><th>符号</th><th>含义</th></tr>
    <tr><td>S / Rb</td><td>要素集合 / 二元关系集合；S = &lt;A, R&gt; 为系统形式化描述（第 2 讲）</td></tr>
    <tr><td>A（邻接矩阵）</td><td>表示直接联系；行影响列；1 的个数 = 有向边数</td></tr>
    <tr><td>A（方格图符号）</td><td>列要素直接影响行要素；与邻接矩阵 A 不同</td></tr>
    <tr><td>A(Sᵢ)（先行集）</td><td>可到达 Si 的诸要素，看列（mji=1）</td></tr>
    <tr><td>R(Sᵢ)（可达集）</td><td>由 Si 可到达的诸要素，看行（mij=1）</td></tr>
    <tr><td>C(Sᵢ) / T（共同集）</td><td>R∩A，即交集</td></tr>
    <tr><td>B(S) / E(S)</td><td>起始集（只影响别人、输入要素）/ 终止集（最高级要素）</td></tr>
    <tr><td>M / M′</td><td>可达矩阵 / 缩减可达矩阵</td></tr>
    <tr><td>M(P) / M(L)</td><td>区域划分后的块对角矩阵 / 级位划分后的区域块三角矩阵</td></tr>
    <tr><td>M′(L) / M″(L) / A′</td><td>强连接缩减矩阵 / 剔除超级关系后的矩阵 / 骨架矩阵（= M″(L) − I）</td></tr>
    <tr><td>∏(S) / ∏(P)</td><td>区域划分结果 P1…Pm / 级位划分结果 L1…Ll</td></tr>
    <tr><td>V / X（方格图）</td><td>行要素直接影响列要素 / 行列要素互相影响；加括号表示递推二元关系</td></tr>
    <tr><td>ψ / ∅ / Φ</td><td>空集（不同文献记法不同）</td></tr>
    <tr><td>Rᵗ</td><td>传递 t 次的间接联系</td></tr>
  </table>
  <div class="sec-title">易混术语速辨[[考点:quick-reference]]</div>
  <div class="concept-grid">
    <div class="concept-item"><div class="term">结构 vs 功能</div><div class="def">内在组织方式（内部秩序） vs 同环境联系的外在活动形式（外部秩序）。</div></div>
    <div class="concept-item"><div class="term">回路 vs 环</div><div class="def">经其它节点各一次回到该节点 vs 有向边直接连回本节点。</div></div>
    <div class="concept-item"><div class="term">传递性 vs 强连接</div><div class="def">间接联系（SiRSj、SjRSk ⇒ SiRSk） vs 互相影响（要素间存在替换性）。</div></div>
    <div class="concept-item"><div class="term">最优 vs 满意</div><div class="def">整体最优化是目标导向；满意性是多目标冲突下的现实取舍。</div></div>
    <div class="concept-item"><div class="term">硬系统 vs 软系统</div><div class="def">物理型、机理明显、可定量、良好结构 vs 生物型/社会型、机理不清、较难定量、不良结构。</div></div>
    <div class="concept-item"><div class="term">方法论层次 vs 技术层次</div><div class="def">思想、程序、基本原则（霍尔、切克兰德） vs 具体方法（模型化、SA、评价、仿真）。</div></div>
  </div>
 '''),
 ('formulas', '🧮 公式与规则', r'''
  <div class="sec-title">一、第一讲 · 两个引题</div>
  <div class="formula-box"><div class="formula-name">泡茶问题总时间</div>
    <div class="formula-body">甲 = 1 + 0.5 + 0.3 + 15 + 2 + 2.2 = 21
乙 = 1 + 1 + 1 + 0.5 + 0.3 + 15 + 2.2 = 21
丙 = 1 + 0.5 + (0.3 + 15) + 2.2 = 19   ← 最优</div></div>
  <div class="formula-box"><div class="formula-name">产品结构优化（线性规划）</div>
    <div class="formula-body">max  10x₁ + 18x₂
s.t. 5x₁ + 2x₂ ≤ 170   （B1 储量）
     2x₁ + 3x₂ ≤ 100   （B2 储量）
     x₁  + 5x₂ ≤ 150   （B3 储量）
     x₁ ≥ 0，x₂ ≥ 0</div>
    </div>
  <div class="sec-title">二、第二讲 · 系统形式化</div>
  <div class="formula-box"><div class="formula-name">系统的形式化描述</div><div class="formula-body">S = &lt;A, R&gt;</div>
    <div class="formula-note">A 为全部元素构成的集合，r 记元素间关系，R 为所有关系的集合；A 中不存在相对于 R 的孤立的元。</div></div>
  <div class="sec-title">三、第五讲 · ISM 核心公式</div>
  <div class="formula-box"><div class="formula-name">二元关系集合与可达矩阵</div>
    <div class="formula-body">Rb = { (Si, Sj) | Si、Sj ∈ S，SiRSj，i、j = 1,2,…,n }
M = (A + I)ʳ
A1 = (A+I)，A2 = (A+I)² = A1²，…，Ar−1 = (A+I)ʳ⁻¹
若 A1 ≠ A2 ≠ … ≠ Ar−1 = Ar（r &lt; n−1），则 Ar−1 = M</div>
    <div class="formula-note">布尔代数法则：1+1=1，1+0=0+1=1，1×1=1，1×0=0×1=0。</div></div>
  <div class="formula-box"><div class="formula-name">三个集合与两条判定规则</div>
    <div class="formula-body">R(Si) = { Sj | Sj∈S，mij = 1 }              （看行）
A(Si) = { Sj | Sj∈S，mji = 1 }              （看列）
C(Si) = { Sj | Sj∈S，mij = 1 且 mji = 1 }   （交集）
区域划分：R(bu) ∩ R(bv) ≠ ψ → 同一区域；= ψ → 至少两个区域
级位划分：C(Si) = R(Si) → 当前最高级要素
骨架矩阵：A′ = M″(L) − I</div></div>
  <div class="formula-box"><div class="formula-name">矩阵变换主线（必背）</div>
    <div class="formula-body">M → M(P) → M(L) → M′(L) → M″(L) → A′ → D(A′)</div>
    <div class="formula-note">区域划分 → 级位划分 → 强连接缩减 → 剔除超级二元关系 → 去掉自身关系 → 绘图。</div></div>
  <div class="sec-title">四、第六讲 · DYNAMO 五类方程</div>
  <div class="formula-box"><div class="formula-name">基本方程</div>
    <div class="formula-body">L   L1·K = L1·J + DT*(RI·JK − RO·JK)
R   R1·KL = f ( L1·K, A1·K, … )
A   A1·K = g ( L1·K, A2·K, R1·JK, … )
C   C1 = 数值
N   L1 = 数值   或「L1 = L10，L10 = 数值」</div></div>
  <div class="formula-box"><div class="formula-name">一阶正反馈（人口）/ 一阶负反馈（库存）</div>
    <div class="formula-body">人口：L P·K=P·J+DT*PR·JK；N P=100；R PR·KL=C1*P·K；C C1=0.02
库存：L I·K=I·J+DT*R1·JK；N I=1000；R R1·KL=D·K/Z；A D·K=Y−I·K；C Z=5；C Y=6000</div></div>
  <div class="sec-title">五、流程类「公式」[[考点:quick-reference]]</div>
  <table><tr><th>流程</th><th>步骤链</th></tr>
    <tr><td>泡茶工程经验总结 7 步</td><td>确定问题 → 目标分析 → 需求分析 → 方案策划 → 系统分析 → 决策建议 → 方案实施</td></tr>
    <tr><td>SA 基本过程</td><td>认识问题 → 探寻目标 → 综合方案 → 模型化 → 仿真分析 → 系统评价 → 优化或决策</td></tr>
    <tr><td>方案状态演化</td><td>可行方案 → 非劣方案 → 经排序的非劣方案</td></tr>
    <tr><td>麦肯锡七步成诗</td><td>陈述问题 → 分解问题 → 淘汰非关键 → 工作计划 → 关键分析 → 综合论证 → 讲述来龙去脉</td></tr>
    <tr><td>ISM 实用化 6 步</td><td>方格图定关系 → 可达矩阵 → 缩减矩阵 → 层次化 → 多级递阶有向图 → 解释结构模型</td></tr>
    <tr><td>ISM 规范方法 4 阶段</td><td>区域划分 → 级位划分 → 骨架矩阵 → 多级递阶有向图</td></tr>
    <tr><td>SD 流图绘制 4 步</td><td>明确问题与要素 → 因果回路图 → 确定 L/R/A 变量 → 形成子结构及流图</td></tr>
    <tr><td>霍尔时间维 7 阶段</td><td>规划 → 拟定方案 → 系统研制 → 生产 → 安装 → 运行 → 更新</td></tr>
  </table>
 '''),
 ('timeline', '🗓 年份与人物', r'''
  <div class="sec-title">系统工程发展年表[[考点:quick-reference]]</div>
  <div class="timeline">
    <div class="tl-item"><div class="tl-date">1940</div><div class="tl-body">美国贝尔电话实验室首次提出「系统工程」名称（第三讲第 4 页）。</div></div>
    <div class="tl-item"><div class="tl-date">1940 – 1945</div><div class="tl-body">二战期间产生运筹学；美国提出「曼哈顿」计划。</div></div>
    <div class="tl-item"><div class="tl-date">1945 / 1950</div><div class="tl-body">美国兰德公司发明系统分析方法；麻省理工学院开设系统工程——运用数学方法研究管理问题。</div></div>
    <div class="tl-item"><div class="tl-date">1948</div><div class="tl-body">维纳《控制论》、香农「A Mathematical Theory of Communication」、贝塔朗菲开始讲授 General System Theory——「三论」同年。</div></div>
    <div class="tl-item"><div class="tl-date">1957 / 1958 / 1962 / 1963</div><div class="tl-body">哥德与麦克霍尔《系统工程》；北极星导弹 PERT；美国国防部 PPBS；美国大学设系/专业与学科委员会（1964 起年会）。</div></div>
    <div class="tl-item"><div class="tl-date">1965 / 1969</div><div class="tl-body">《系统工程手册》出版（成熟标志）；阿波罗 11 号登月成功；霍尔三维结构（1969）；贝尔实验室 UNIX / C / CCD。</div></div>
    <div class="tl-item"><div class="tl-date">1972 / 1973 / 1978 / 1980</div><div class="tl-body">17 国在维也纳成立国际应用系统分析研究所；华费尔特提出 ISM（1973）；钱学森发表《一门组织管理的技术——系统工程》（1978）；中国系统工程学会成立（1980）。</div></div>
  </div>
  <div class="sec-title">系统动力学脉络（第 6 讲第 7 页）</div>
  <div class="flow"><span>1959 Industrial Dynamics</span><i>→</i><span>1968 Principles of Systems</span><i>→</i><span>1969 Urban Dynamics</span><i>→</i><span>1971 World Dynamics</span><i>→</i><span>1972 SD</span></div>
  <div class="sec-title">人物速查[[考点:quick-reference]]</div>
  <table><tr><th>人物</th><th>关联知识点</th></tr>
    <tr><td>钱学森</td><td>系统的定义；「系统工程是组织管理的技术」；1978 年发文</td></tr>
    <tr><td>贝塔朗菲</td><td>系统是「相互作用的多元素的复合体」；1948 系统论、整体观念</td></tr>
    <tr><td>维纳 / 香农</td><td>1948 控制论（信息与反馈的普遍性）/ 信息论（信源编码定理等三个定律）；香农 1941–1972 任职贝尔实验室 31 年</td></tr>
    <tr><td>霍尔 / 切克兰德</td><td>1969 三维结构 / 20 世纪 70 年代中期软系统方法论（英国兰卡斯特大学）</td></tr>
    <tr><td>笛卡儿</td><td>1637《方法论》四步骤与「怀疑一切」</td></tr>
    <tr><td>华罗庚 / 李冰 / 丁渭 / 田忌</td><td>泡茶问题 / 都江堰、无坝引水 / 北宋皇宫修复「一举三役济」/ 赛马变阵</td></tr>
    <tr><td>J.W. Forrester / 彼得·圣吉</td><td>SD 创立（MIT）/《第五项修炼》学习型组织</td></tr>
    <tr><td>华费尔特（Warfield）</td><td>1973 年提出 ISM</td></tr>
    <tr><td>格罗夫斯 / 奥本海默</td><td>曼哈顿计划军方主管 / 科学核心</td></tr>
    <tr><td>James O'McKensey</td><td>1926 年创建麦肯锡公司，「七步成诗」</td></tr>
  </table>
 '''),
 ('numbers', '🔢 关键数字', r'''
  <div class="sec-title">课程与案例数字[[考点:quick-reference]]</div>
  <table><tr><th>主题</th><th>数字</th></tr>
    <tr><td>课程组织</td><td>32 学时 / 2 学分；全班分 6 组；闭卷考试；系统分析小组 3 人（第 4 讲第 31 页）</td></tr>
    <tr><td>泡茶问题</td><td>洗壶 1、灌水 0.5、放壶 0.3、等水开 15、洗杯 1、找茶叶 1、泡茶 2.2（分）；甲 21、乙 21、丙 19</td></tr>
    <tr><td>产品结构优化</td><td>B1/B2/B3 储量 170/100/150 kg；A1 耗 5/2/1，A2 耗 2/3/5；利润 10 / 18 元</td></tr>
    <tr><td>阿波罗计划</td><td>11 年、255 亿美元、200 多所大学、80 多个机构、2 万多家企业、超 30 万人、1000 多万件零部件、上万种科学技术</td></tr>
    <tr><td>火电厂案例</td><td>烟尘超标 4.84 倍、SO₂ 超标 10.84 倍；120 m 烟囱/22 万；除尘效率 93.8%→99%/70 万；换锅炉 200 万/年损失 11.76 万元；优质煤 85.53 kg/h、129.7 kg/h、节约 191.7 万元/年</td></tr>
    <tr><td>锻造厂案例</td><td>年产 1.8 万根、年产值 130 万元、23 道工序；9 道 120–190 根、6 道 70–90 根、其余 30–45 根；投资上限 20 万元</td></tr>
    <tr><td>曼哈顿计划</td><td>13 万余人、近 20 亿美元（≈2024 年 302 亿美元）、超九成经费建厂、10 余处地点、橡树岭耗全国 10% 电力、20 万平方米工厂</td></tr>
    <tr><td>贝尔实验室</td><td>1925 成立、1950 年约 30% 专业人员在研究部门、放大倍数约 50→100、触须间距 0.05 毫米、香农 31 年、光纤 20→2.5 dB/km、2006 年合并 134 亿美元</td></tr>
    <tr><td>都江堰</td><td>公元前 256 年、距今 2281 年、三大主体工程、120 多个附属渠堰、8 市 41 县、超 3000 万人口</td></tr>
    <tr><td>港珠澳大桥</td><td>多花几十亿元、造价上千亿、120 年寿命、上万个传感器</td></tr>
  </table>
  <div class="sec-title">ISM 应用文献数字[[考点:quick-reference]]</div>
  <table><tr><th>文献</th><th>数字</th></tr>
    <tr><td>翻转课堂</td><td>9 个因素、6 个维度、四层递阶、28.6% 气氛活跃、表 4：7,8 / 2,4,5,6 / 3,9 / 1</td></tr>
    <tr><td>医院</td><td>11 个导致因素（S1–S11）+ 关键问题 S0；6 级 L1–L6；ISM 小组一般 10 人左右</td></tr>
    <tr><td>城轨</td><td>15 个功能要素、5 个连通域、5 级 L1–L5；设市城市 650 余个、百万人口以上特大城市 120 多个</td></tr>
    <tr><td>煤矿</td><td>49 个要素（48 个影响因素）、26 / 18 / 4 分层、10 级递阶、M=(R+I)⁷</td></tr>
    <tr><td>电商</td><td>12 种风险、M=(A+I)³、3 层；划去 7 个强连接节点</td></tr>
  </table>
  <div class="sec-title">均匀分布的高频填空点[[考点:core-topics]]</div>
  <div class="card"><ul class="styled">
    <li>系统六大属性：集合性、目的性、相关性、整体性、层次性、环境适应性。</li>
    <li>社会经济系统五特点：因果规律、多重反馈、反直观性、时滞、不适合直接试验。</li>
    <li>系统工程六个基本观点：系统观点、整体最优化、满意性、综合运用技术、定性定量结合、实践性。</li>
    <li>SD「四二三一」：状态/信息/决策/行动；L/R 变量；抉择性/自律性/非线性；反馈控制。</li>
    <li>ISM 七要素例题最终分级：第 1 级 S1、S5；第 2 级 S2、S4、S6；第 3 级 S7、S3。</li>
  </ul></div>
 '''),
 ('practice', '✏️ 综合自测', r'''
  <div class="sec-title">综合自测题[[考点:self-test]]</div>
  <div class="pq-item"><div class="pq-q" onclick="toggleAns(this)"><div class="pq-num">1</div><div>默写 ISM 规范方法的矩阵变换主线，并写出每一步对应的操作。</div></div><div class="pq-a"><span class="ans-tag">参考答案</span>M → M(P)（区域划分）→ M(L)（级位划分）→ M′(L)（强连接要素缩减）→ M″(L)（剔除超级二元关系）→ A′（减单位矩阵去掉自身关系）→ D(A′)（绘图）。</div></div>
  <div class="pq-item"><div class="pq-q" onclick="toggleAns(this)"><div class="pq-num">2</div><div>对比霍尔三维结构与切克兰德方法论的三点不同，并写出共同前提。</div></div><div class="pq-a"><span class="ans-tag">参考答案</span>共同：均为系统工程方法论，都是问题导向，具有相应逻辑过程即注重程序及阶段。不同：领域（工程系统 / 社会经济与经营管理软系统）、核心（优化分析 / 比较学习）、基本方法（更多关注定量 / 定性或定性与定量有机结合）。</div></div>
  <div class="pq-item"><div class="pq-q" onclick="toggleAns(this)"><div class="pq-num">3</div><div>写出 SA 的必须环节、六要素与五个特点。</div></div><div class="pq-a"><span class="ans-tag">参考答案</span>必须环节：认识问题、综合方案、系统评价（环境分析贯穿全过程）。六要素：问题、目的及目标、方案、模型、评价、决策者。五特点：问题导向；以整体为目标；多方案模型分析和选「优」；定量定性结合；多次反复进行。</div></div>
  <div class="pq-item"><div class="pq-q" onclick="toggleAns(this)"><div class="pq-num">4</div><div>写出 DYNAMO 五类方程的代号，并说明 L 与 R 变量的区别。</div></div><div class="pq-a"><span class="ans-tag">参考答案</span>L 水准、R 速率、A 辅助、C 常量、N 赋初值。L 是积累变量、可定义在任何时点；R 只在一个时段才有意义；决策者最关注/需输出的要素一般处理成 L；两个 L 或两个 R 不能直接相连。</div></div>
  <div class="pq-item"><div class="pq-q" onclick="toggleAns(this)"><div class="pq-num">5</div><div>综合题：为什么 ISM 与 SD 对「反馈」的处理不同？</div></div><div class="pq-a"><span class="ans-tag">参考答案</span>ISM 把要素关系层次化，建立多级递阶结构模型，其缺点之一是「级与级间不存在反馈回路」；SD 则把社会系统当作非线性（多重）信息反馈系统研究，强调抉择性（决策环节）、自律性（反馈环节）、非线性（延迟环节）。城轨文献还指出 ISM「最大的问题是推移律的假定」，实际要素间有时存在反馈关系。</div></div>
 '''),
 ('keypoints', '⭐ 重难点', r'''
  <div class="sec-title">考前最后五分钟</div>
  <div class="steps">
    <div class="step">能画出「系统 → 系统工程 → 方法论 → 结构模型 → 仿真 → 应用」的全书地图。</div>
    <div class="step">能默写 4 条流程链：SA 基本过程、七步成诗、ISM 实用 6 步、ISM 规范 4 阶段 / 矩阵主线。</div>
    <div class="step">能写出 5 组公式：泡茶时间、线性规划、S=&lt;A,R&gt;、M=(A+I)ʳ 与三个集合、DYNAMO 五类方程。[[考点:quick-reference]]</div>
    <div class="step">能说清 3 组对比：霍尔/切克兰德、ISM/SD、结构/功能（或最优/满意）。</div>
    <div class="step">能复述 4 个案例结论：泡茶选丙、产品结构优化化为线性规划、火电厂选优质煤、锻造厂选增加空气锤。</div>
  </div>
  
  
 '''),
 ]
},
]
