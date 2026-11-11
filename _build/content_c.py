# -*- coding: utf-8 -*-
"""案例研讨与课堂讨论课"""
UNITS = [
{
 'id': 7, 'file': 'unit/7.html', 'icon': '案1', 'group': '案例研讨',
 'title': '案例研讨 · 曼哈顿计划', 'tag': 'Case 1',
 'subtitle': '并行策略 · 集中决策与分散执行 · 系统集成 · 系统伦理',
 'source': '曼哈顿计划-S.pdf（15 页）',
 'desc': '13 万人 / 近 20 亿美元 / 三年完成，系统工程的里程碑与其伦理争议',
 'tabs': [
 ('overview', '📋 案例概览', r'''
  <div class="sec-title">一句话定位</div>
  <div class="lead">曼哈顿计划既是系统工程<strong>「并行策略 + 集中决策、分散执行、科学自主」</strong>的成功典范，也是最具争议的复杂系统案例——它提醒我们：系统工程本身不决定系统建设的目标。</div>
  <div class="sec-title">案例结构</div>
  <div class="mindmap"><div class="mindmap-center">曼哈顿计划 · 系统工程解读</div>
    <div class="mindmap-branches">
      <div class="branch"><div class="branch-head red">背景与启动[[考点:manhattan-facts]]</div><ul class="branch-body">
        <li>1938 核裂变发现、1939 爱因斯坦致信罗斯福</li>
        <li>1941.10.9 批准启动，由陆军主导</li>
        <li>1942.6 项目启动，1945.7 首次核试验，历时约三年</li>
      </ul></div>
      <div class="branch"><div class="branch-head blue">规模与布局[[考点:manhattan-facts]]</div><ul class="branch-body">
        <li>13 万余人、近 20 亿美元（≈2024 年 302 亿美元）</li>
        <li>超九成经费用于建厂与生产可裂变物质</li>
        <li>橡树岭 / 汉福德 / 洛斯阿拉莫斯三地分工</li>
      </ul></div>
      <div class="branch"><div class="branch-head gold">方法论启示[[考点:manhattan-view]]</div><ul class="branch-body">
        <li>不可预见的不确定性 → 多方案并行[[考点:coordination]]</li>
        <li>集中决策、分散执行、科学自主[[考点:coordination]]</li>
        <li>知识集成需要物理集中</li>
        <li>识别系统「重心」：核材料生产而非炸弹设计</li>
      </ul></div>
      <div class="branch"><div class="branch-head green">反思</div><ul class="branch-body">
        <li>科学家与管理者、工业合作方的协同[[考点:coordination]]</li>
        <li>系统伦理与负责任创新</li>
        <li>「正确完成任务」vs「完成正确的任务」</li>
      </ul></div>
    </div>
  </div>
  <div class="sec-title">复习抓手</div>
  <div class="card"><ul class="styled">
    <li>能把每个关键数字与它支撑的系统工程结论对应起来（不要只背数字）。</li>
    <li>能解释「为什么由军方而非科学界主导」与「为什么采用并行策略」。</li>
    <li>能用霍尔 / 切克兰德 / 系统分析的术语复述案例。</li>
  </ul></div>
 '''),
 ('facts', '📅 时间线与关键事实', r'''
  <div class="sec-title">时间线[[考点:manhattan-facts]]</div>
  <div class="timeline">
    <div class="tl-item"><div class="tl-date">1938 – 1939</div><div class="tl-body">德国科学家奥托·哈恩与弗里茨·斯特拉斯曼发现核裂变现象；1939 年德国在原子分裂实验领域取得突破，从理论层面证明制造新型核武器具备可行性。大量逃离纳粹德国的科学家移居美国并担忧德国抢先。</div></div>
    <div class="tl-item"><div class="tl-date">1939</div><div class="tl-body">爱因斯坦在匈牙利物理学家利奥·西拉德劝说下签署致罗斯福总统信件，警示风险并建议启动核研究；罗斯福批准初步研究计划，但进展缓慢。</div></div>
    <div class="tl-item"><div class="tl-date">1941 年 10 月 9 日</div><div class="tl-body">罗斯福批准启动原子弹开发项目；决定由<strong>陆军主导</strong>，原因是军方拥有大型建设项目管理的成熟经验。</div></div>
    <div class="tl-item"><div class="tl-date">1942 年 6 月 / 9 月 / 11 月</div><div class="tl-body">6 月项目启动；9 月格罗夫斯被任命为曼哈顿计划主管（刚完成五角大楼建设工程）；11 月格罗夫斯主持决定性会议，确定铀浓缩技术路线，决策<strong>并行推进</strong>气体扩散法、反应堆法、气态扩散法与电磁分离法，直接启动全面规模化建设，跳过中间试验厂。</div></div>
    <div class="tl-item"><div class="tl-date">1942 年春 / 1944 年 3 月</div><div class="tl-body">奥本海默 1942 年春受邀赴芝加哥大学参与讨论，被任命为「金属计划」理论部主任，经康普顿等推荐任新原子弹实验室主任；1944 年 3 月确定转向内爆式设计。</div></div>
    <div class="tl-item"><div class="tl-date">1945 年 7 月 16 日 / 8 月</div><div class="tl-body">人类首次核试验「三位一体」在新墨西哥州阿拉莫戈多附近实施，引爆一颗钚弹；同年 8 月两颗原子弹投送至广岛与长崎。1945 年 7 月完成首次核试验，距 1942 年 6 月启动<strong>历时约三年</strong>。</div></div>
  </div>
  <div class="sec-title">规模与投入（第 2–3 页）[[考点:manhattan-facts]]</div>
  <table><tr><th>项目</th><th>数据</th></tr>
    <tr><td>人员</td><td>总计雇佣 <strong>13 万余人</strong>；截至 1945 年洛斯阿拉莫斯有 2000 余名文职研究人员、3000 余名军事人员，科学家超 1000 名</td></tr>
    <tr><td>经费</td><td>总花费接近 <strong>20 亿美元</strong>，折合 2024 年币值约 <strong>302 亿美元</strong>；<strong>超过九成</strong>用于建设工厂与生产可裂变物质，不到一成用于武器研发与生产</td></tr>
    <tr><td>地点</td><td>分散于美国境内 <strong>10 余处</strong>；橡树岭（田纳西，铀浓缩与钚生产）、汉福德（华盛顿，钚生产反应堆与化学分离厂）、洛斯阿拉莫斯（新墨西哥，理论设计与总装）</td></tr>
    <tr><td>资源占用</td><td>橡树岭核工厂一度消耗美国全国 <strong>10%</strong> 的电力供应；建成总面积达 <strong>20 万平方米</strong>的工厂</td></tr>
    <tr><td>技术路线</td><td>铀-235 与钚-239 <strong>两条路线并行</strong>且最终均成功（铀弹「小男孩」用铀-235，钚弹「胖子」用钚-239）；铀-235 分离同步推进电磁分离法、气体扩散法、离心机分离法和热扩散法</td></tr>
    <tr><td>合作契约</td><td>杜邦公司仅要求结算实际成本并收取 <strong>一美元</strong>报酬，承诺战后退出核武器相关业务、将专利移交美国政府</td></tr>
  </table>
  <div class="card"><div class="card-title">人物与选址细节[[考点:manhattan-facts]]</div><p>格罗夫斯（军方负责人）、奥本海默（科学核心）、费米、泰勒、玻尔、贝特、劳伦斯、杜邦公司。洛斯阿拉莫斯距最近城镇约 48 千米；奥本海默最初估计仅需 6 名物理学家和 100 余名工程技术人员。汉福德因充足水源电力、远离人口密集区，由橡树岭迁来，综合考量安全、资源、运输。</p></div>
 '''),
 ('analysis', '🔍 系统工程解读', r'''
  <div class="sec-title">一、为什么由军方而非科学界主导（第 2 页）[[考点:manhattan-view]]</div>
  <div class="alert alert-blue">项目涉及<strong>数十万人员、数十亿美元投资、分布于多个地点</strong>，核心是<strong>组织协调与管理能力</strong>而非科研能力。军方拥有大型建设项目管理的成熟经验。</div>
  <div class="sec-title">二、「不可预见的不确定性」与并行策略（第 6–7、11–12 页）[[考点:coordination]]</div>
  <div class="card"><p>1942 年无人能确认：铀-235 分离能否工业规模实现、钚反应堆能否稳定运行、「枪式」与「内爆式」哪条路径成功。做法是<strong>同时开展多个可行方案，待信息足够再筛选</strong>；且管理者无需「二选一」，可组合方案、纳入新方案。</p>
    <p style="margin-bottom:0">具体表现：铀-235 与钚-239 两条材料路线并行；四种铀浓缩方法同步推进；跳过中间试验厂直接进入全面工程建设。</p></div>
  <div class="sec-title">三、组织管理体系三关键词（第 7–8、13 页）[[考点:coordination]]</div>
  <div class="compare-grid">
    <div class="compare-card"><div class="compare-head b">集中决策</div><div class="compare-body">军方主导重大路线与资源决策，1942 年 11 月一次会议确定并行技术路线。</div></div>
    <div class="compare-card"><div class="compare-head g">分散执行</div><div class="compare-body">橡树岭、汉福德、洛斯阿拉莫斯三地分工，10 余处地点并行建设。</div></div>
    <div class="compare-card"><div class="compare-head r">科学自主</div><div class="compare-body">加州大学任洛斯阿拉莫斯名义管理单位以保内部自由讨论；军方仅负责建设、后勤与安保。</div></div>
  </div>
  <div class="alert alert-green">形成「<strong>军事管理提供基础保障、科学自治保障创新活力</strong>」「<strong>外部封闭、内部开放</strong>」的模式。</div>
  <div class="sec-title">四、知识集成与物理集中（第 8–9 页）[[考点:coordination]]</div>
  <div class="card"><p>因不同实验室中子截面测量数值差异显著、条块分割，奥本海默认为须将研究团队集中一处随时校正。启示：<strong>当系统复杂性主要来源于知识集成时，物理层面的集中布局比分散布局更为有效</strong>。</p></div>
  <div class="sec-title">五、识别系统「重心」（第 2、10–13 页）[[考点:manhattan-view]]</div>
  <div class="card"><p>超九成经费投向工厂与可裂变物质生产，说明<strong>最大挑战不是炸弹设计而是足量核材料生产</strong>；系统集成与规模化生产是最大重心。系统工程师需要识别系统的「重心」——这与第一讲泡茶问题识别「唯一可节约的资源是时间」是同一种能力。</p></div>
  <div class="sec-title">六、选址的系统性（第 10 页）[[考点:manhattan-view]]</div>
  <div class="card"><p>汉福德因充足水源电力、远离人口密集区，由橡树岭迁来，综合考量<strong>安全、资源、运输</strong>；橡树岭消耗全国 10% 电力，也说明能源供给被纳入系统边界。</p></div>
  <div class="sec-title">七、科学家与管理者协同（第 13–14 页）[[考点:coordination]]</div>
  <div class="card"><p>科学家明确「<strong>什么是可能实现的</strong>」，管理者推进「<strong>什么是落地可行的</strong>」；工业合作方不仅是执行者，更是<strong>共同设计者</strong>。</p></div>
 '''),
 ('ethics', '⚖️ 伦理反思', r'''
  <div class="sec-title">双刃剑：系统伦理与负责任创新（第 14–15 页）[[考点:manhattan-view]]</div>
  <div class="alert alert-red"><strong>核心命题：</strong>系统工程本身<strong>不决定系统建设目标</strong>；追求「<strong>正确完成任务</strong>」不能忽视「<strong>完成正确的任务</strong>」。</div>
  <div class="card"><div class="card-title">原文强调的三层反思</div><ul class="styled">
    <li>强调「<strong>系统伦理</strong>」与「<strong>负责任创新</strong>」。</li>
    <li>复杂系统决策涉及<strong>科学家、军方、政治家、普通民众</strong>的多方价值冲突。</li>
    <li>曼哈顿计划既是成功典范又最具争议——作为系统工程专业的学习者，应当如何看待这一问题（原文第 14 页设问）。</li>
  </ul></div>
  <div class="card"><div class="card-title">与其他单元的联系</div>
    <p>①第三讲「系统中的人是最重要的要素，强调以人为中心」；②第三讲「整体最优化要处理眼前与长远关系」，并给出前苏联开荒、我国过量采伐的反面案例；③第四讲切克兰德软系统方法论强调「比较学习」而非最优化，适用于价值冲突难以量化的情境；④第九单元港珠澳大桥讨论中的「权衡（Trade-off）」与「可行且满意」。</p></div>
 '''),
 ('qa', '❓ 重点问答', r'''
  <div class="qa-item"><div class="qa-q" onclick="toggleAns(this)">曼哈顿计划为什么选择军方而非科学界主导？[[考点:manhattan-view]]</div><div class="qa-a">项目涉及数十万人员、数十亿美元投资、分布于多个地点，核心是<strong>组织协调与管理能力</strong>而非科研能力；军方拥有大型建设项目管理的成熟经验，罗斯福因此决定由陆军主导。格罗夫斯刚完成五角大楼建设工程即被任命为主管。</div></div>
  <div class="qa-item"><div class="qa-q" onclick="toggleAns(this)">什么是「不可预见的不确定性」？曼哈顿计划如何应对？[[考点:coordination]]</div><div class="qa-a"><strong>是什么：</strong>1942 年无人能确认铀-235 分离能否工业规模实现、钚反应堆能否稳定运行、枪式与内爆式哪条路径成功。<strong>怎么做：</strong>同时开展多个可行方案，待信息足够再筛选；管理者无需二选一，可组合方案、纳入新方案。具体为铀-235 与钚-239 两条路线并行，四种铀浓缩方法同步推进，并跳过中间试验厂直接进入全面工程建设。</div></div>
  <div class="qa-item"><div class="qa-q" onclick="toggleAns(this)">「超九成经费用于建厂与生产可裂变物质」说明了什么系统工程道理？[[考点:manhattan-view]]</div><div class="qa-a">说明最大挑战不是炸弹设计，而是<strong>足量核材料的生产</strong>；系统集成与规模化生产才是系统重心。系统工程师必须识别系统的「重心」，把资源投向真正的瓶颈，而不是最容易看见的环节。可与第一讲泡茶问题「唯一可节约的资源是时间」对照。</div></div>
  <div class="qa-item"><div class="qa-q" onclick="toggleAns(this)">「集中决策、分散执行、科学自主」具体如何落地？[[考点:coordination]]</div><div class="qa-a">集中决策：军方主导重大路线与资源决策（1942 年 11 月会议一次确定并行技术路线）；分散执行：橡树岭、汉福德、洛斯阿拉莫斯三地分工，10 余处地点并行建设；科学自主：加州大学任洛斯阿拉莫斯名义管理单位以保内部自由讨论，军方仅负责建设、后勤与安保。由此形成「军事管理提供基础保障、科学自治保障创新活力」「外部封闭、内部开放」。</div></div>
  <div class="qa-item"><div class="qa-q" onclick="toggleAns(this)">为什么奥本海默坚持把研究团队集中到一处？[[考点:coordination]]</div><div class="qa-a">不同实验室的中子截面测量数值差异显著、条块分割，需要把团队集中一处随时校正。启示：<strong>当系统复杂性主要来源于知识集成时，物理层面的集中布局比分散布局更为有效</strong>。</div></div>
  <div class="qa-item"><div class="qa-q" onclick="toggleAns(this)">曼哈顿计划带来的系统伦理反思是什么？</div><div class="qa-a">系统工程本身不决定系统建设目标；追求「正确完成任务」不能忽视「完成正确的任务」；强调「系统伦理」与「负责任创新」；复杂系统决策涉及科学家、军方、政治家、普通民众的多方价值冲突。</div></div>
 '''),
 ('practice', '✏️ 讨论题', r'''
  <div class="sec-title">（一）讨论问题</div>
  <div class="pq-item"><div class="pq-q" onclick="toggleAns(this)"><div class="pq-num">1</div><div>如果曼哈顿计划没有采取并行策略，而是集中资源仅推进一种铀浓缩方法，结果会如何？[[考点:coordination]]</div></div><div class="pq-a"><span class="ans-tag">要点</span>第 6–7、11–12 页：1942 年三条技术不确定性均无法预判；并行策略的作用是待信息足够再筛选、可组合方案、可纳入新方案；1942 年 11 月跳过中间试验厂直接全面建设。另可引用「铀-235 与钚-239 两条路线最终均成功」。</div></div>
  <div class="pq-item"><div class="pq-q" onclick="toggleAns(this)"><div class="pq-num">2</div><div>曼哈顿计划中「军方管理提供保障、科学自治保证创新」的模式，对当代大型科研项目的组织有何启示？[[考点:coordination]]</div></div><div class="pq-a"><span class="ans-tag">要点</span>第 7–8、13–14 页：三关键词、加州大学名义管理单位、「外部封闭、内部开放」、科学家明确「什么是可能实现的」/管理者推进「什么是落地可行的」、工业合作方是共同设计者。</div></div>
  <div class="sec-title">（二）延伸思考</div>
  <div class="pq-item"><div class="pq-q" onclick="toggleAns(this)"><div class="pq-num">3</div><div>当代人工智能大模型研发能否借鉴曼哈顿计划的并行策略？</div></div><div class="pq-a"><span class="ans-tag">要点</span>可对照「不可预见的不确定性」的适用条件：当技术路线结果不可预判、且资源允许同时试错时，并行策略更有价值。</div></div>
  <div class="pq-item"><div class="pq-q" onclick="toggleAns(this)"><div class="pq-num">4</div><div>选取一个你所熟悉的现代复杂系统（例如芯片制造、新药研发等），分析其当前面临的不确定性类型，以及应当采用何种系统工程策略。</div></div><div class="pq-a"><span class="ans-tag">要点</span>不确定性类型 → 并行/集中/知识集成/识别重心。</div></div>
  <div class="sec-title">补充设问（原文正文中的提问）</div>
  <div class="pq-item"><div class="pq-q" onclick="toggleAns(this)"><div class="pq-num">5</div><div>为何选择军方而非科学界主导该项目？（第 2 页）[[考点:manhattan-view]]</div></div><div class="pq-a"><span class="ans-tag">要点</span>规模：数十万人员、数十亿美元、多地点；核心是组织协调与管理能力；军方有大型建设项目管理经验。</div></div>
  <div class="pq-item"><div class="pq-q" onclick="toggleAns(this)"><div class="pq-num">6</div><div>作为系统工程专业的学习者，我们应当如何看待这一问题（既是成功典范又最具争议）？（第 14 页）</div></div><div class="pq-a"><span class="ans-tag">要点</span>「正确完成任务」vs「完成正确的任务」、系统伦理、负责任创新、多方价值冲突。</div></div>
 '''),
 ('keypoints', '⭐ 重难点', r'''
  <div class="sec-title">必须记住的数字[[考点:manhattan-facts]]</div>
  <div class="card"><ul class="styled">
    <li>13 万余人；近 20 亿美元 ≈ 2024 年 302 亿美元；<strong>超九成</strong>经费用于建厂与生产可裂变物质。</li>
    <li>1941.10.9 批准、1942.6 启动、1945.7.16 首次核试验，约三年；1942.9 格罗夫斯、1942.11 并行路线会议。</li>
    <li>10 余处地点；橡树岭耗全国 10% 电力、20 万平方米工厂；洛斯阿拉莫斯距最近城镇约 48 千米。</li>
    <li>杜邦「一美元报酬」；铀弹「小男孩」/ 钚弹「胖子」。</li>
  </ul></div>
  <div class="sec-title">八个方法论要点[[考点:manhattan-view]]</div>
  <div class="steps">
    <div class="step">军方主导的理由：组织协调与管理能力</div>
    <div class="step">不可预见的不确定性与并行策略</div>
    <div class="step">集中决策、分散执行、科学自主</div>
    <div class="step">知识集成需要物理集中</div>
    <div class="step">识别系统重心：核材料生产</div>
    <div class="step">选址的系统性：安全、资源、运输</div>
    <div class="step">科学家与管理者、工业合作方协同</div>
    <div class="step">系统伦理与负责任创新</div>
  </div>
  <div class="alert alert-red"><strong>易错：</strong>把「并行策略」简单说成「多花钱」——原文强调的是在结果不可预判时保留选项、待信息足够再筛选，且可组合方案、纳入新方案。<br><strong>易错：</strong>把「九成经费」记成用于武器研发——恰恰相反，用于<strong>建厂与生产可裂变物质</strong>。</div>
 '''),
 ]
},
{
 'id': 8, 'file': 'unit/8.html', 'icon': '案2', 'group': '案例研讨',
 'title': '案例研讨 · 贝尔电话实验室', 'tag': 'Case 2',
 'subtitle': '基础研究 · 系统工程部门 · 创新生态 · 系统环境的变迁',
 'source': '贝尔电话实验室-S.pdf（17 页）',
 'desc': '1925 成立，晶体管 / 信息论 / 激光 / Unix / CCD / 光纤，以及创新系统的兴衰',
 'tabs': [
 ('overview', '📋 案例概览', r'''
  <div class="sec-title">一句话定位</div>
  <div class="lead">贝尔电话实验室把「<strong>将各项技术集成为一套可靠运行的系统</strong>」提升到与新技术原始发现同等重要，是「基础科研—技术开发—产业落地」协同的系统工程创新典范；其衰落则说明<strong>创新系统嵌入更大规模的经济、政策与产业系统</strong>。</div>
  <div class="sec-title">案例结构</div>
  <div class="mindmap"><div class="mindmap-center">贝尔电话实验室 · 系统工程解读</div>
    <div class="mindmap-branches">
      <div class="branch"><div class="branch-head red">为什么成立[[考点:bell-facts]]</div><ul class="branch-body">
        <li>电话网络扩张带来的长距离传输、衰减噪声、海底电缆、交换、可靠性问题</li>
        <li>涉及物理、数学、材料、电子、声学、统计、机械与制造</li>
        <li>1925 年成立，使命是持续研究、开发与技术支援</li>
      </ul></div>
      <div class="branch"><div class="branch-head blue">制度设计[[考点:bell-view]]</div><ul class="branch-body">
        <li>基础研究 / 系统工程 / 应用开发三类并行</li>
        <li>系统工程部由一名副总裁直接管辖</li>
        <li>「繁荣期不扩张、萧条期不削减」</li>
        <li>研究资源仅受研究构想约束</li>
      </ul></div>
      <div class="branch"><div class="branch-head gold">成果链[[考点:bell-facts]]</div><ul class="branch-body">
        <li>1947 晶体管、1948 信息论、激光、太阳能电池[[考点:bell-information]]</li>
        <li>Telstar1、射电天文学、宇宙微波背景辐射</li>
        <li>UNIX / C / C++、CCD、光纤</li>
      </ul></div>
      <div class="branch"><div class="branch-head green">兴衰与反思</div><ul class="branch-body">
        <li>1984 拆分 AT&T、1995–96 朗讯、2006 阿尔卡特合并</li>
        <li>困境源于更大系统的结构性变迁[[考点:bell-view]]</li>
        <li>组织架构与外部环境的适配性</li>
      </ul></div>
    </div>
  </div>
 '''),
 ('facts', '🔬 成果年表与关键数字', r'''
  <div class="sec-title">成立与组织（第 1–3、13 页）[[考点:bell-facts]]</div>
  <div class="card"><p>19 世纪末至 20 世纪初电话网络快速扩张，长距离传输清晰度、信号衰减与噪声、海底电缆铺设、交换系统设计、网络可靠性、百万级用户接入等问题涉及物理学、数学、材料科学、电子工程、声学、统计学、机械工程与制造技术——<strong>电话网络本身是一套庞大复杂系统</strong>。AT&T 及其制造部门 Western Electric 需设立专门机构长期处理整个通信系统的科学与工程问题；<strong>1925 年贝尔电话实验室正式成立</strong>，使命不是单一短期项目，而是为整个贝尔电话系统提供持续研究、开发与技术支援。</p>
    <p>首任总裁 F.B. 尤厄特发现信号衰减、噪声干扰、信息泄露源于电子管固有缺陷，须从基础研究颠覆创新。研究分<strong>基础研究、系统工程、应用开发</strong>三类；系统工程设为独立部门、由一名副总裁直接管辖，与另两类平行；应用开发部门规模最大。<strong>1950 年约 30% 专业人员任职于研究与基础发展部门</strong>。「系统工程」这一术语<strong>最早由贝尔实验室启用</strong>，最初用于二战期间大型项目（多数为盟军战争工作提供支持），统计学家还参与弹药与材料抽样工作。</p></div>
  <div class="sec-title">重大成果时间线[[考点:bell-facts]]</div>
  <div class="timeline">
    <div class="tl-item"><div class="tl-date">1933</div><div class="tl-body">卡尔·央斯基通过长途通讯静电噪声研究发现银河中心持续发射无线电波，<strong>射电天文学由此创立</strong>。</div></div>
    <div class="tl-item"><div class="tl-date">1941 – 1948[[考点:bell-information]]</div><div class="tl-body">香农 1941 年以数学研究员身份加入，工作至 1972 年共 <strong>31 年</strong>（24 岁至 55 岁）；1948 年完成《通信的数学理论》开创信息论；MIT 硕士论文从理论上证明二进制电路可实现逻辑运算；将信息从语义剥离、抽象为比特集合。</div></div>
    <div class="tl-item"><div class="tl-date">1945 秋 – 1947 年 12 月 – 1956</div><div class="tl-body">1945 年秋成立以肖克利为负责人的半导体研究小组（核心成员布拉顿、巴丁等），聚焦硅、锗；布拉顿实验发现放大效应，巴丁与布拉顿最初制备的固体器件放大倍数约 <strong>50</strong>；后以间距 <strong>0.05 毫米</strong>的两个触须接点替代金箔接点制出「点接触型晶体管」；<strong>1947 年 12 月</strong>世界首款实用化半导体器件问世，首次测试实现音频信号 <strong>100 倍</strong>放大。1948 年 7 月 1 日《纽约时报》仅以 8 句话公布；<strong>1956 年</strong>巴丁、布拉顿、肖克利共获诺贝尔物理学奖。</div></div>
    <div class="tl-item"><div class="tl-date">1954 / 1962 / 1964</div><div class="tl-body">1954 年首个具备实际应用价值的太阳能电池；1962 年世界第一颗通信卫星 <strong>Telstar1</strong> 发射成功并首次实现跨大西洋电视实时直播；Charles Townes 与 Arthur Schawlow 提出激光概念，1964 年研制出连续波二氧化碳激光器（激光器与原子能、半导体、计算机并称 20 世纪四大发明）；1964 年阿诺·彭齐亚斯与罗伯特·威尔逊发现宇宙微波背景辐射（最初归因于鸽子粪便，清理后噪声未消），获 <strong>1978 年</strong>诺贝尔物理学奖。</div></div>
    <div class="tl-item"><div class="tl-date">1969 – 1973 / 1980 年代</div><div class="tl-body">1969 年丹尼斯·里奇与肯·汤普生研发 <strong>UNIX 系统与 C 语言</strong>；1973 年用 C 重写 Unix 大部分内容；20 世纪 80 年代比加尼·斯楚士舒普在 C 基础上发展出 <strong>C++</strong>；Linux、macOS、iOS、Android 设计思想可追溯至 Unix。1969 年乔治·埃尔伍德·史密斯与威拉德·博伊尔发明 <strong>CCD</strong>，获 2009 年诺贝尔物理学奖。</div></div>
    <div class="tl-item"><div class="tl-date">1966 / 1973 / 2009</div><div class="tl-body">1966 年英籍华人高锟提出石英玻璃丝可实现损耗低至 <strong>20 dB/km</strong> 的大容量光纤通信，2009 年获诺贝尔物理学奖；1973 年贝尔实验室发明 <strong>MCVD 法</strong>制备光纤，将损耗降至 <strong>2.5 dB/km</strong>。</div></div>
  </div>
  <div class="sec-title">兴衰时间线（第 10–11 页）[[考点:bell-facts]]</div>
  <div class="timeline">
    <div class="tl-item"><div class="tl-date">1984</div><div class="tl-body">美国司法部依据《反托拉斯法》拆分 AT&T。</div></div>
    <div class="tl-item"><div class="tl-date">1995 – 1996</div><div class="tl-body">新一轮拆分，贝尔实验室与设备制造部门分离组建<strong>朗讯科技</strong>。</div></div>
    <div class="tl-item"><div class="tl-date">2000 / 2002</div><div class="tl-body">2000 年起全球电信设备市场需求大幅下滑；2002 年行业声誉受冲击。</div></div>
    <div class="tl-item"><div class="tl-date">2006</div><div class="tl-body">朗讯与法国阿尔卡特完成总额 <strong>134 亿美元</strong>合并，贝尔实验室被整合为阿尔卡特-朗讯旗下业务部门，甚至被迫出售标志性大楼。</div></div>
  </div>
 '''),
 ('analysis', '🔍 系统工程解读', r'''
  <div class="sec-title">一、定位：整个通信网络的认知核心（第 2 页）[[考点:bell-view]]</div>
  <div class="alert alert-blue">面向持续扩张的复杂系统，贝尔实验室是「<strong>整个通信网络的认知核心</strong>」，连接现实工程需求与基础科学研究。</div>
  <div class="sec-title">二、制度设计：把「系统集成」提到与「原始发现」同等重要（第 3、13 页）[[考点:bell-information]]</div>
  <div class="card"><p>研究分基础研究、系统工程、应用开发三类，<strong>系统工程设为独立部门并由一名副总裁直接管辖</strong>，与另两类平行。系统工程部门是「<strong>枢纽桥梁</strong>」：主动把工程问题反馈研究部门、评估新发现能否落地为实际系统。「系统工程」这一术语最早由贝尔实验室启用。</p></div>
  <div class="sec-title">三、经费原则与研究文化（第 4、14 页）[[考点:bell-view]]</div>
  <div class="concept-grid">
    <div class="concept-item"><div class="term">「繁荣期不扩张、萧条期不削减」</div><div class="def">研究资源<em>仅受研究构想约束、不受经费限制</em>；以实际问题为导向；支持跨学科融合。</div></div>
    <div class="concept-item"><div class="term">「开放中保留独立、协作中给予自由」</div><div class="def">跨学科团队与开放文化；原文以<em>香农常年关闭的办公室</em>为例。</div></div>
    <div class="concept-item"><div class="term">创新链良性循环</div><div class="def">「<em>稳定垄断利润 → 持续基础研究投入 → 长期创新产出 → 系统能力提升</em>」；基础科研、技术开发、产业落地协同。</div></div>
    <div class="concept-item"><div class="term">晶体管的完整链条</div><div class="def">1945 半导体小组（基础研究）→ 1947 点接触型晶体管（技术开发）→ 通信系统器件（产业落地与系统集成），完整覆盖「<em>从研究到开发再到系统集成</em>」。</div></div>
  </div>
  <div class="sec-title">四、方法论启示五条（第 16–17 页）[[考点:bell-view]]</div>
  <div class="steps">
    <div class="step">需求驱动的研究管理</div>
    <div class="step">稳定的资源保障与长期投入</div>
    <div class="step">跨学科团队与开放文化</div>
    <div class="step">从研究到系统的完整链条</div>
    <div class="step">组织架构对创新的支撑</div>
  </div>
 '''),
 ('decline', '📉 兴衰与系统性反思', r'''
  <div class="sec-title">困境不是自身运营失败（第 11–12 页）[[考点:bell-view]]</div>
  <div class="alert alert-red">贝尔实验室的困境<strong>并非自身运营失败</strong>，而是所处的更大系统（美国电信产业）<strong>结构性变迁</strong>的结果。<strong>创新系统嵌入更大规模的经济、政策与产业系统，必须考量组织与外部环境的适配性</strong>。</div>
  <div class="card"><div class="card-title">原文的两处设问</div><ul class="styled">
    <li>第 11 页：「当支撑创新系统的外部环境发生根本性改变时，创新系统本身应当如何实现适应性调整？」</li>
    <li>第 12 页：「为何诸多改变世界的发明集中诞生于同一机构？」</li>
  </ul>
    </div>
  <div class="sec-title">与课程知识点的对照[[考点:bell-view]]</div>
  <table><tr><th>案例事实</th><th>可对照的课程概念</th></tr>
    <tr><td>电话网络是庞大复杂系统，问题横跨 8 个学科</td><td>第三讲「应用知识综合性」「多学科综合运用、多方面专家协调配合」；第二讲「复杂巨系统」</td></tr>
    <tr><td>系统工程部门独立于基础研究与应用开发</td><td>第四讲「方法论层次 vs 技术层次」；系统分析的模型化与评价</td></tr>
    <tr><td>稳定垄断利润支撑长期基础研究</td><td>第三讲「整体最优化要处理眼前与长远关系」</td></tr>
    <tr><td>外部环境结构变迁导致衰落</td><td>第二讲「环境适应性」；第三讲「系统的开放性」</td></tr>
  </table>
 '''),
 ('qa', '❓ 重点问答', r'''
  <div class="qa-item"><div class="qa-q" onclick="toggleAns(this)">贝尔实验室为什么会成立？它的使命是什么？[[考点:bell-information]]</div><div class="qa-a">19 世纪末至 20 世纪初电话网络快速扩张带来的长距离传输、信号衰减与噪声、海底电缆、交换系统、可靠性、百万级用户接入等问题横跨物理学、数学、材料、电子、声学、统计、机械与制造，电话网络本身是一套庞大复杂系统。AT&T 及 Western Electric 需设立专门机构长期处理整个通信系统的科学与工程问题；1925 年正式成立，使命不是单一短期项目，而是为整个贝尔电话系统提供持续研究、开发与技术支援。</div></div>
  <div class="qa-item"><div class="qa-q" onclick="toggleAns(this)">贝尔实验室的组织架构有何特别之处？[[考点:bell-view]]</div><div class="qa-a">研究分基础研究、系统工程、应用开发三类；<strong>系统工程设为独立部门、由一名副总裁直接管辖</strong>，与另两类平行；应用开发部门规模最大；1950 年约 30% 专业人员在研究与基础发展部门。「系统工程」这一术语最早由贝尔实验室启用。系统工程部门是枢纽桥梁：把工程问题反馈研究部门、评估新发现能否落地为实际系统。</div></div>
  <div class="qa-item"><div class="qa-q" onclick="toggleAns(this)">「繁荣期不扩张、萧条期不削减」反映了什么？[[考点:bell-view]]</div><div class="qa-a">反映研究资源的稳定性与长期主义：研究资源<strong>仅受研究构想约束、不受经费限制</strong>，以实际问题为导向，支持跨学科融合。它与「稳定垄断利润—持续基础研究投入—长期创新产出—系统能力提升」的良性循环互为因果，也是「跨学科团队与开放文化」得以维持的前提。</div></div>
  <div class="qa-item"><div class="qa-q" onclick="toggleAns(this)">为什么说贝尔实验室的衰落是「系统性」的？[[考点:bell-view]]</div><div class="qa-a">1984 年反托拉斯法拆分 AT&T、1995–96 年拆分组建朗讯、2000 年起全球电信设备市场需求大幅下滑、2006 年 134 亿美元合并并整合为业务部门——链条上的关键变化都来自<strong>外部法律、产业与市场结构</strong>，而非实验室自身运营。结论：创新系统嵌入更大规模的经济、政策与产业系统，须考量组织与外部环境的适配性；当支撑创新系统的外部环境根本改变时，创新系统本身必须适应性调整。</div></div>
  <div class="qa-item"><div class="qa-q" onclick="toggleAns(this)">列举晶体管案例中的关键数字，并说明它如何体现「从研究到系统」的链条。[[考点:bell-facts]]</div><div class="qa-a">1945 年秋成立肖克利负责的半导体小组（布拉顿、巴丁等），聚焦硅、锗；最初固体器件放大倍数约 50；以间距 0.05 毫米的两个触须接点替代金箔接点制成点接触型晶体管；1947 年 12 月世界首款实用化半导体器件问世，首次测试实现音频信号 100 倍放大；1948 年 7 月 1 日《纽约时报》仅 8 句话公布；1956 年三人共获诺贝尔物理学奖。链条：基础研究（半导体小组）→ 技术开发（点接触型晶体管）→ 产业落地与系统集成（通信器件）。</div></div>
 '''),
 ('practice', '✏️ 讨论题', r'''
  <div class="sec-title">（一）讨论问题</div>
  <div class="pq-item"><div class="pq-q" onclick="toggleAns(this)"><div class="pq-num">1</div><div>贝尔实验室的成功是否可复制？如果当前企业计划建立同类研究机构，需要满足哪些条件？[[考点:bell-view]]</div></div><div class="pq-a"><span class="ans-tag">要点</span>第 16–17 页五条方法论启示：需求驱动的研究管理、稳定的资源保障与长期投入、跨学科团队与开放文化、从研究到系统的完整链条、组织架构对创新的支撑；另可引用「繁荣期不扩张、萧条期不削减」。</div></div>
  <div class="pq-item"><div class="pq-q" onclick="toggleAns(this)"><div class="pq-num">2</div><div>贝尔实验室的衰落，多大程度上源于外部环境变化，多大程度上源于自身管理模式存在的问题？[[考点:bell-view]]</div></div><div class="pq-a"><span class="ans-tag">要点</span>第 11–12 页：原文倾向认为「并非自身运营失败，而是所处的更大系统结构性变迁的结果」；可对照 1984 / 1995–96 / 2000 / 2006 四个节点与第 12 页「组织架构对创新的支撑」。</div></div>
  <div class="pq-item"><div class="pq-q" onclick="toggleAns(this)"><div class="pq-num">3</div><div>如果由你为 XX 科技企业设计研究组织架构，你会从贝尔实验室的经验中借鉴哪些内容？又会做出哪些调整？[[考点:bell-view]]</div></div><div class="pq-a"><span class="ans-tag">要点</span>三类研究并行、系统工程部独立并由副总裁直辖、创新链闭环、开放文化；调整方向可结合「垄断利润模式在竞争性市场是否可行」（延伸思考第 1 题）。</div></div>
  <div class="sec-title">（二）延伸思考</div>
  <div class="pq-item"><div class="pq-q" onclick="toggleAns(this)"><div class="pq-num">4</div><div>贝尔实验室依托垄断利润支撑基础研究的模式，在当前竞争性市场环境下是否仍具备可行性？[[考点:bell-view]]</div></div><div class="pq-a"><span class="ans-tag">要点</span>可对照「稳定垄断利润—持续基础研究投入—长期创新产出—系统能力提升」循环的前提条件。</div></div>
  <div class="pq-item"><div class="pq-q" onclick="toggleAns(this)"><div class="pq-num">5</div><div>在贝尔实验室从晶体管到 Unix 的发明链条中，哪些属于「计划内」成果，哪些属于「意外」发现？系统工程如何为「意外发现」创造有利条件？</div></div><div class="pq-a"><span class="ans-tag">要点</span>典型「意外」：1933 央斯基由静电噪声发现射电天文学、1964 彭齐亚斯与威尔逊由「鸽子粪便」噪声发现宇宙微波背景辐射。条件可对照「研究资源仅受构想约束」「开放中保留独立」。</div></div>
  <div class="pq-item"><div class="pq-q" onclick="toggleAns(this)"><div class="pq-num">6</div><div>选取一个你熟悉的现代研究机构或企业实验室，分析其是否具备贝尔实验室式的创新生态？</div></div><div class="pq-a"><span class="ans-tag">要点</span>按五条方法论启示逐项分析。</div></div>
 '''),
 ('keypoints', '⭐ 重难点', r'''
  <div class="sec-title">必须记住的数字与年份[[考点:bell-facts]]</div>
  <div class="card"><ul class="styled">
    <li>1925 成立；1947.12 晶体管；1948 信息论；1954 太阳能电池；1962 Telstar1；1964 连续波 CO₂ 激光器与宇宙微波背景辐射；1969 UNIX/C 与 CCD；1973 MCVD 光纤与 C 重写 Unix。</li>
    <li>放大倍数约 50 → 首次测试 100 倍；触须接点间距 0.05 毫米；香农任职 31 年（24→55 岁）。</li>
    <li>1950 年约 30% 专业人员在研究与基础发展部门；光纤 20 dB/km → 2.5 dB/km；2006 年合并额 134 亿美元。</li>
    <li>诺奖：1956 巴丁/布拉顿/肖克利；1978 彭齐亚斯/威尔逊；2009 史密斯/博伊尔与高锟。</li>
  </ul></div>
  <div class="sec-title">两条主线</div>
  <div class="keypoint"><div class="keypoint-num">1</div><div class="keypoint-body"><strong>制度主线</strong>[[考点:bell-view]]：三类研究并行、系统工程部独立直辖、经费稳定、开放文化 → 创新链闭环 → 成果集中爆发。</div></div>
  <div class="keypoint"><div class="keypoint-num blue">2</div><div class="keypoint-body"><strong>环境主线</strong>[[考点:bell-view]]：反托拉斯拆分 → 朗讯 → 市场下滑 → 合并整合，说明创新系统的外部环境适配性。</div></div>
  <div class="alert alert-red"><strong>易错：</strong>把「系统工程部」说成隶属于应用开发部门——原文明确它<strong>独立且与另两类平行</strong>；把「意外发现」全部归入「计划内成果」也不符合原文（央斯基、宇宙微波背景辐射均为意外）。</div>
 '''),
 ]
},
{
 'id': 9, 'file': 'unit/9.html', 'icon': '讨', 'group': '课堂讨论',
 'title': '课堂讨论课与分组作业', 'tag': 'Seminar',
 'subtitle': '青城山与都江堰 · 港珠澳大桥 · ISM 分组建模',
 'source': '课堂讨论课1《青城山与都江堰》.pdf（4 页）、珠港澳大桥讨论.pptx、ISM课堂讨论.pdf',
 'desc': '19 + 4 + 6 道分组讨论题',
 'tabs': [
 ('overview', '📋 讨论课总览', r'''
  <div class="sec-title">三份讨论材料的组织方式</div>
  <div class="concept-grid">
    <div class="concept-item"><div class="term">讨论课 1 · 青城山与都江堰</div><div class="def">以央视纪录片《青城山—都江堰》（《人类的记忆——中国的世界遗产》系列）为素材；上集围绕都江堰的科学构成、建造过程、管理维护、拓展及影响，下集聚焦青城山的道教文化由来、传承与保护。采用「<em>观影 + 分组研讨 + 集中汇报 + 提问、补充</em>」模式；每组聚焦一个主题，派代表汇报（<em>每组 5—8 分钟</em>），其余组提问或补充。共 <strong>5 个主题、19 道题</strong>。</div></div>
    <div class="concept-item"><div class="term">港珠澳大桥讨论[[考点:group-modeling]]</div><div class="def">PPT 单页，4 组「背景 + 讨论问题」，分别对应<em>权衡（Trade-off）、切克兰德根定义/概念模型、冗余设计与风险管理、霍尔时间维与运维 KPI</em>。</div></div>
    <div class="concept-item"><div class="term">ISM 课堂讨论[[考点:group-modeling]]</div><div class="def">给出建模约定与 <strong>6 个分组题目</strong>。</div></div>
    <div class="concept-item"><div class="term">三个石匠（第二讲第 27 页）</div><div class="def">角色扮演题：每小组 2 个人扮演石匠和领导，回答「哪一个石匠最让你放心？哪一个最让你担心？」详见第 2 单元。</div></div>
  </div>
  <div class="sec-title">都江堰关键数字（第 1、2、4 页）</div>
  <table><tr><th>项目</th><th>数据 / 内容</th></tr>
    <tr><td>始建与存续</td><td>公元前 256 年，距今已有 <strong>2281 年</strong>，是<strong>全世界迄今唯一仍在使用的古代水利工程</strong>；有学者称其为「系统工程的伟大典范」</td></tr>
    <tr><td>三大主体工程[[考点:waterworks]]</td><td><strong>鱼嘴、飞沙堰、宝瓶口</strong></td></tr>
    <tr><td>附属工程</td><td><strong>120 多个</strong>附属渠堰工程</td></tr>
    <tr><td>今日规模</td><td>覆盖 <strong>8 市 41 县</strong>、服务超 <strong>3000 万人口</strong>的综合性灌区</td></tr>
    <tr><td>原文关键词</td><td>无坝引水、自动调控；分流、排沙、控流；乘势利导、因时制宜；深淘滩、低作堰；遇湾截角、逢正抽心；分四六，平潦旱；1+1+1&gt;3</td></tr>
  </table>
 '''),
 ('dujiangyan', '🏞 都江堰与青城山', r'''
  <div class="sec-title">导入问题（第 1 页）</div>
  <div class="lead">「今天我们从系统工程视角来审视：一座两千多年前的工程，如何用『无坝引水、自动调控』的方式，实现了分流、排沙、控流三大功能？它的设计思想对今天的系统工程有何启示？」</div>
  <div class="sec-title">主题一 · 都江堰的系统结构与功能分析（第 1–2 页）</div>
  <div class="pq-item"><div class="pq-q" onclick="toggleAns(this)"><div class="pq-num">1</div><div>系统要素识别：都江堰由哪些子系统或组成部分构成？鱼嘴、飞沙堰、宝瓶口三大主体工程各自承担什么功能？120 多个附属渠堰工程与主体工程之间是什么关系？[[考点:waterworks]]</div></div><div class="pq-a"><span class="ans-tag">要点</span>对应第二讲「系统的定义与属性」「结构与功能」「层次性」；</div></div>
  <div class="pq-item"><div class="pq-q" onclick="toggleAns(this)"><div class="pq-num">2</div><div>系统层次结构：能否建立都江堰的层次结构模型（如「渠首工程—干渠—支渠—田间工程」）？各层次之间的接口与交互是什么？</div></div><div class="pq-a"><span class="ans-tag">要点</span>可对照第五讲 ISM 多级递阶结构模型的层次化思路；</div></div>
  <div class="pq-item"><div class="pq-q" onclick="toggleAns(this)"><div class="pq-num">3</div><div>系统功能涌现：三大工程「相互承接、浑然一体」后，产生了哪些单个工程无法实现的新功能？如何理解「1+1+1&gt;3」的系统效应？</div></div><div class="pq-a"><span class="ans-tag">要点</span>对应第二讲「整体性」「层次性是涌现等级」；</div></div>
  <div class="pq-item"><div class="pq-q" onclick="toggleAns(this)"><div class="pq-num">4</div><div>系统边界与环境：都江堰系统的边界在哪里？它如何与岷江的自然水文环境进行物质、能量、信息的交换？</div></div><div class="pq-a"><span class="ans-tag">要点</span>对应第二讲「开放系统」「环境适应性」、第四讲「环境分析贯穿 SA 全过程」；</div></div>
  <div class="sec-title">主题二 · 都江堰的系统设计哲学（第 2 页）</div>
  <div class="pq-item"><div class="pq-q" onclick="toggleAns(this)"><div class="pq-num">5</div><div>「无坝引水」的设计理念：李冰为何选择「不筑高坝」而采用「无坝引水」的方案？这与现代水利工程「筑坝拦水」的思维有何本质区别？[[考点:design-tradeoff]]</div></div><div class="pq-a"><span class="ans-tag">要点</span>可对照第三讲「整体最优化 / 满意性」与「眼前和长远的关系」；</div></div>
  <div class="pq-item"><div class="pq-q" onclick="toggleAns(this)"><div class="pq-num">6</div><div>「乘势利导、因时制宜」的方法论：纪录片中提到的这一设计哲学，如何体现在工程选址、结构设计和运行管理中？这对应系统工程的什么原则？</div></div><div class="pq-a"><span class="ans-tag">要点</span>可对照第三讲「实践性观点」、第二讲「环境适应性」；</div></div>
  <div class="pq-item"><div class="pq-q" onclick="toggleAns(this)"><div class="pq-num">7</div><div>「深淘滩、低作堰」的维护策略：六字诀和「遇湾截角、逢正抽心」八字格言，反映了怎样的系统维护思想？如何理解「系统不仅要设计好，还要管好」？</div></div><div class="pq-a"><span class="ans-tag">要点</span>可对照霍尔时间维「运行阶段 / 更新阶段」与系统生命周期；</div></div>
  <div class="pq-item"><div class="pq-q" onclick="toggleAns(this)"><div class="pq-num">8</div><div>反馈与控制机制：都江堰如何实现「自动调控」？系统中是否存在类似现代控制理论中的反馈回路？[[考点:design-tradeoff]]</div></div><div class="pq-a"><span class="ans-tag">要点</span>可对照第六讲 SD「因果反馈回路」「自律性—反馈环节」；</div></div>
  <div class="sec-title">主题三 · 都江堰的系统工程方法论启示（第 3 页）</div>
  <div class="pq-item"><div class="pq-q" onclick="toggleAns(this)"><div class="pq-num">9</div><div>需求分析：都江堰要解决的核心问题是什么（防洪？灌溉？航运？）？李冰如何进行「需求定义」？</div></div><div class="pq-a"><span class="ans-tag">要点</span>可对照第四讲 SA「认识问题」「5W1H」与第一讲「确定问题 → 目标分析 → 需求分析」；</div></div>
  <div class="pq-item"><div class="pq-q" onclick="toggleAns(this)"><div class="pq-num">10</div><div>约束条件与资源利用：当时的约束条件有哪些（技术、材料、人力、资金）？李冰如何「因地制宜」地利用自然地形和水流规律来化解约束？</div></div><div class="pq-a"><span class="ans-tag">要点</span>可对照第一讲泡茶问题「资源需求分析」与产品结构优化「约束条件」；</div></div>
  <div class="pq-item"><div class="pq-q" onclick="toggleAns(this)"><div class="pq-num">11</div><div>系统生命周期：从规划、设计、建造到运行维护、持续改进，都江堰走过了怎样的系统生命周期？两千多年的持续运行说明了什么？</div></div><div class="pq-a"><span class="ans-tag">要点</span>可对照霍尔时间维七阶段；</div></div>
  <div class="pq-item"><div class="pq-q" onclick="toggleAns(this)"><div class="pq-num">12</div><div>风险管理：都江堰在设计上如何应对洪水、泥沙淤积等风险？鱼嘴的「分四六，平潦旱」动态平衡和飞沙堰的排沙功能体现了怎样的风险防控思想？[[考点:waterworks]]</div></div><div class="pq-a"><span class="ans-tag">要点</span>可对照港珠澳大桥「冗余设计」讨论题；</div></div>
  <div class="sec-title">主题四 · 青城山：文化系统的视角（第 3–4 页）[[考点:discussion]]</div>
  <div class="pq-item"><div class="pq-q" onclick="toggleAns(this)"><div class="pq-num">13</div><div>文化系统的构成：青城山作为道教发源地，其文化系统包含哪些要素（教义、建筑、仪式、传承人等）？这些要素如何构成一个有机整体？</div></div><div class="pq-a"><span class="ans-tag">要点</span>对应第二讲「概念（抽象）系统」「集合性、相关性、整体性」；</div></div>
  <div class="pq-item"><div class="pq-q" onclick="toggleAns(this)"><div class="pq-num">14</div><div>「道法自然」与系统工程：道教「道法自然」的思想，与都江堰「顺势而为、天人合一」的工程理念有何内在联系？</div></div><div class="pq-a"><span class="ans-tag">要点</span>可对照第二讲「古代朴素唯物主义—把自然界当作统一整体」；</div></div>
  <div class="pq-item"><div class="pq-q" onclick="toggleAns(this)"><div class="pq-num">15</div><div>「山」与「堰」的系统关联：青城山—都江堰作为世界文化遗产，「相生相伴、相得益彰」体现在哪些方面？自然系统、工程系统与文化系统如何互动？</div></div><div class="pq-a"><span class="ans-tag">要点</span>可对照第二讲系统分类（自然系统 / 人工系统 / 复合系统）与「开放性」；</div></div>
  <div class="sec-title">主题五 · 从都江堰看现代系统工程（第 4 页）[[考点:discussion]]</div>
  <div class="pq-item"><div class="pq-q" onclick="toggleAns(this)"><div class="pq-num">16</div><div>复杂系统 vs 精妙简约：都江堰「极简与高效」的设计风格，对今天日益复杂的系统设计有何启示？</div></div><div class="pq-a"><span class="ans-tag">要点</span>可对照第三讲「系统中的人是最重要的要素」、第二讲「复杂巨系统的最大特点是复杂性」；</div></div>
  <div class="pq-item"><div class="pq-q" onclick="toggleAns(this)"><div class="pq-num">17</div><div>可持续性：一个运行两千多年的系统，其「可持续设计」的密码是什么？</div></div><div class="pq-a"><span class="ans-tag">要点</span>可对照第三讲「眼前与长远的关系」两个反面案例；</div></div>
  <div class="pq-item"><div class="pq-q" onclick="toggleAns(this)"><div class="pq-num">18</div><div>系统演进：今日的都江堰已发展为覆盖 8 市 41 县、服务超 3000 万人口的综合性灌区。一个系统如何在保持核心功能的同时实现规模扩展和能力升级？</div></div><div class="pq-a"><span class="ans-tag">要点</span>可对照霍尔时间维「更新阶段」与第三讲「系统工程的产生—应用范围不断扩大」；</div></div>
  <div class="pq-item"><div class="pq-q" onclick="toggleAns(this)"><div class="pq-num">19</div><div>反面思考：如果让现代工程师用今天的技术重新设计都江堰，可能会做出哪些不同的选择？这些选择一定更好吗？</div></div><div class="pq-a"><span class="ans-tag">要点</span>可对照第三讲「满意性观点」与案例 1 曼哈顿计划「完成正确的任务」；</div></div>
 '''),
 ('bridge', '🌉 港珠澳大桥', r'''
  <div class="sec-title">讨论课题一 · 极限环境下的系统权衡与替代方案[[考点:design-tradeoff]]</div>
  <div class="card"><div class="card-title">背景</div><p>工程团队为了满足航空限高和保护白海豚，放弃了全桥方案，多花了几十亿元采用海底隧道方案。在实施过程中，面对沉管隧道基槽回淤问题，曾有过是否改用「浮桥」方案的争论。</p></div>
  <div class="pq-item"><div class="pq-q" onclick="toggleAns(this)"><div class="pq-num">1</div><div>如果你是总工程师，在面临「环保要求、通航安全、技术难度、预算超支」这四者冲突时，你如何用系统工程的「权衡（Trade-off）」思想来做决策？请列出你的优先级和决策逻辑。[[考点:design-tradeoff]]</div></div><div class="pq-a"><span class="ans-tag">要点</span>可对照第三讲「整体最优化 / 满意性观点」、第四讲 SA「评价（费用和效益、评价标准）」与火电厂四方案比较；</div></div>
  <div class="sec-title">讨论课题二 ·「一国两制」下的软系统协同[[考点:group-modeling]]</div>
  <div class="card"><div class="card-title">背景</div><p>港珠澳大桥涉及粤港澳三地，法律、标准、制度均不同。例如，大桥主体工程采用内地标准，但香港连接线采用香港标准，两地车辆的保险、救援方案也大不相同。</p></div>
  <div class="pq-item"><div class="pq-q" onclick="toggleAns(this)"><div class="pq-num">2</div><div>运用切克兰德「软系统方法论」，你认为在解决三地制度摩擦时，应该如何进行「根定义（Root Definition）」和「概念模型构建」？如何让各方放下争议，达成「可行且满意」的共识？</div></div><div class="pq-a"><span class="ans-tag">要点</span>对照第四讲切克兰德：核心不是最优化而是「调查、比较 / 学习」；流程「问题及其环境的识别与表达 → 建立概念模型/根底定义 → 比较 → 寻求改善途径 → 选择 → 设计 → 实施 → 评估」；</div></div>
  <div class="sec-title">讨论课题三 · 超大项目的风险管理与冗余设计[[考点:group-modeling]]</div>
  <div class="card"><div class="card-title">背景</div><p>在海底沉管隧道安装中，面临台风、波浪、突风等不可控因素。为了确保安装顺利，项目团队在珠海牛头岛建设了世界最大的沉管预制工厂，并对沉管进行了严密的密封测试。</p></div>
  <div class="pq-item"><div class="pq-q" onclick="toggleAns(this)"><div class="pq-num">3</div><div>我们在讲阿波罗计划时强调过「冗余设计」。请结合纪录片中的细节，分析港珠澳大桥在管理流程和物理设施上，是如何体现风险防范和冗余设计的？你认为这种超大型项目的「容错率」应该如何设定？</div></div><div class="pq-a"><span class="ans-tag">要点</span>可对照第三讲「阿波罗计划」数据、案例 1 曼哈顿计划「不可预见的不确定性与并行策略」；</div></div>
  <div class="sec-title">讨论课题四 · 从「建造」到「运维」的系统生命周期延伸[[考点:group-modeling]]</div>
  <div class="card"><div class="card-title">背景</div><p>大桥建成通车只是第一步。如何确保这座造价上千亿的超级工程在 <strong>120 年</strong>寿命里安全运行？视频中提到，大桥全线设有<strong>上万个传感器</strong>，构建了数字化监控体系。</p></div>
  <div class="pq-item"><div class="pq-q" onclick="toggleAns(this)"><div class="pq-num">4</div><div>运用霍尔三维结构的时间维，讨论大桥从「建设期」转入「运营维护期」后，管理系统的核心任务发生了怎样的转变？系统工程师应该建立什么样的评价指标体系（KPI）来评估大桥的运维效益？</div></div><div class="pq-a"><span class="ans-tag">要点</span>对照第四讲霍尔时间维七阶段（规划、拟定方案、系统研制、生产、安装、运行、更新）与知识维；</div></div>
  <div class="alert alert-blue">关键数字：多花几十亿元、造价上千亿、120 年寿命、上万个传感器。</div>
 '''),
 ('ism', '🧩 ISM 分组建模', r'''
  <div class="sec-title">建模约定[[考点:group-modeling]]</div>
  <div class="formula-box"><div class="formula-name">要素与关系集合</div>
    <div class="formula-body">1. 要素集合：用 S = {S₁, S₂, …, Sₙ} 表示，其中 Sᵢ 代表具体的要素。
2. 关系集合：用有向对的集合 R = { (Sᵢ, Sⱼ) | Sᵢ 直接影响 Sⱼ } 表示。</div>
    
  </div>
  <div class="sec-title">六个分组题目[[考点:group-modeling]]</div>
  <div class="pq-item"><div class="pq-q" onclick="toggleAns(this)"><div class="pq-num">一组</div><div>大学生「期末学业拖延与焦虑」的成因分析。情境：每到期末，很多同学都会陷入「越焦虑越刷手机，越刷手机越焦虑」的恶性循环，导致复习效率低下。</div></div><div class="pq-a"><span class="ans-tag">要点</span>写出 S 与直接关系 R，课后补全间接关系；可对照第六讲「因果反馈回路」理解「恶性循环」。</div></div>
  <div class="pq-item"><div class="pq-q" onclick="toggleAns(this)"><div class="pq-num">二组</div><div>大学生就业焦虑的驱动因素。情境：面临秋招和春招，很多同学感到前途迷茫，甚至产生严重的心理焦虑。</div></div><div class="pq-a"><span class="ans-tag">要点</span>写出 S 与直接关系 R，课后补全间接关系。</div></div>
  <div class="pq-item"><div class="pq-q" onclick="toggleAns(this)"><div class="pq-num">三组</div><div>大学生「创新竞赛参与度低」的阻碍因素。情境：学校鼓励大家参加学科竞赛，但很多同学觉得门槛太高，不敢报名。</div></div><div class="pq-a"><span class="ans-tag">要点</span>写出 S 与直接关系 R，课后补全间接关系。</div></div>
  <div class="pq-item"><div class="pq-q" onclick="toggleAns(this)"><div class="pq-num">四组</div><div>大学生「深夜手机依赖（报复性熬夜）」的成因。情境：白天上课太忙，到了半夜反而舍不得睡觉，一直刷手机。</div></div><div class="pq-a"><span class="ans-tag">要点</span>写出 S 与直接关系 R，课后补全间接关系。</div></div>
  <div class="pq-item"><div class="pq-q" onclick="toggleAns(this)"><div class="pq-num">五组</div><div>大学生「考研/保研信息焦虑」的成因分析。情境：备考期间频繁查看群聊和社交软件，生怕错过信息，导致复习效率低下。</div></div><div class="pq-a"><span class="ans-tag">要点</span>写出 S 与直接关系 R，课后补全间接关系。</div></div>
  <div class="pq-item"><div class="pq-q" onclick="toggleAns(this)"><div class="pq-num">六组</div><div>大学生「宿舍人际关系冲突」的成因分析。情境：宿舍因作息、卫生、性格等问题爆发冷战甚至激烈争吵。</div></div><div class="pq-a"><span class="ans-tag">要点</span>写出 S 与直接关系 R，课后补全间接关系。</div></div>
  <div class="sec-title">完成作业的流程</div>
  <div class="steps">
    <div class="step">小组讨论列出 8–12 个主要要素，编号 S₁…Sₙ，写清每个要素的含义。</div>
    <div class="step">用方格图逐对判断<strong>直接</strong>影响关系，按第五讲 V / A / X 记号填写。</div>
    <div class="step">课上先写直接关系 R；课后按<strong>传递性</strong>补全间接关系，构造邻接矩阵 A 并加入单位矩阵求可达矩阵 M。</div>
    <div class="step">检查强连接要素，仅保留代表要素形成缩减矩阵 M′。</div>
    <div class="step">按每行「1」的个数重排、分解最大单位矩阵划分层次，补回被缩减要素，绘制多级递阶有向图。</div>
    <div class="step">写成解释结构模型并给出结论与对策（参考第 5 单元「部门执行力」案例与第 10 单元应用文献）。</div>
  </div>
 '''),
 ('qa', '❓ 重点问答', r'''
  <div class="qa-item"><div class="qa-q" onclick="toggleAns(this)">都江堰的「无坝引水、自动调控」可以对应哪些课程知识点？[[考点:design-tradeoff]]</div><div class="qa-a">①第二讲：开放系统与环境适应性、结构与功能、整体性与涌现（「1+1+1&gt;3」）；②第三讲：整体最优化与满意性、眼前与长远关系；③第四讲：霍尔时间维（运行、更新阶段）、环境分析贯穿 SA 全过程、切克兰德「比较学习」；④第六讲：因果反馈回路、自律性—反馈环节、非线性—延迟环节。</div></div>
  <div class="qa-item"><div class="qa-q" onclick="toggleAns(this)">「根定义」与「概念模型构建」在切克兰德方法论中处于什么位置？[[考点:group-modeling]]</div><div class="qa-a">第四讲第 11 页流程：问题及其环境的识别与表达 → 建立概念模型（目标系统概念化）／根底定义（原文如此） → 比较 → 寻求改善途径 → 选择 → 设计 → 实施 → 评估。核心不是寻求最优化，而是「调查、比较」或学习，从模型和现状比较中寻求改善现存系统的途径，达成「可行且满意」。</div></div>
  <div class="qa-item"><div class="qa-q" onclick="toggleAns(this)">霍尔时间维七阶段中，「建设期 → 运营维护期」对应哪一段转变？[[考点:group-modeling]]</div><div class="qa-a">七阶段为规划阶段、拟定方案、系统研制、生产阶段、安装阶段、运行阶段、更新阶段。建设期大致覆盖前五阶段，运营维护期对应运行阶段与更新阶段；知识维要求相应切换专业知识，逻辑维在每一阶段都要重新走一遍思维步骤。</div></div>
  <div class="qa-item"><div class="qa-q" onclick="toggleAns(this)">ISM 分组作业中，「直接关系」与「间接关系」如何区分？[[考点:group-modeling]]</div><div class="qa-a">直接关系 R = {(Sᵢ, Sⱼ) | Sᵢ 直接影响 Sⱼ}，由方格图 V/A/X 判定；间接关系由第五讲的<strong>传递性</strong>产生（SiRSj、SjRSk ⇒ SiRSk），在可达矩阵 M=(A+I)ʳ 中体现为原本为 0 的元素变为 1。</div></div>
 '''),
 ('practice', '✏️ 作业清单', r'''
  <div class="sec-title">按材料归集的任务</div>
  <table><tr><th>材料</th><th>任务</th><th>数量</th><th>原文是否给答案</th></tr>
    <tr><td>课堂讨论课 1《青城山与都江堰》</td><td>5 个主题分组研讨，每组代表汇报 5—8 分钟，其余组提问或补充</td><td>19 题</td><td><strong>否</strong></td></tr>
    <tr><td>港珠澳大桥讨论[[考点:group-modeling]]</td><td>4 组背景 + 讨论问题（权衡 / 软系统 / 冗余 / 时间维）</td><td>4 题</td><td><strong>否</strong></td></tr>
    <tr><td>ISM 课堂讨论[[考点:group-modeling]]</td><td>6 个分组建模题，课上写直接关系、课后补间接关系</td><td>6 题</td><td><strong>否</strong></td></tr>
    <tr><td>第二讲 第 27 页</td><td>三个石匠角色扮演（每组 2 人）</td><td>1 题</td><td><strong>否</strong></td></tr>
    <tr><td>曼哈顿计划 / 贝尔实验室</td><td>讨论问题 + 延伸思考</td><td>4 + 6 题</td><td><strong>否</strong></td></tr>
  </table>
  <div class="sec-title">可改造成填空题的原始数据</div>
  <div class="card"><ul class="styled">
    <li>都江堰：公元前 256 年、距今 2281 年、120 多个附属渠堰、8 市 41 县、超 3000 万人口、三大主体工程鱼嘴/飞沙堰/宝瓶口。</li>
    <li>港珠澳大桥：多花几十亿元、造价上千亿、120 年寿命、上万个传感器。</li>
    <li>都江堰原文关键词：深淘滩、低作堰；遇湾截角、逢正抽心；分四六，平潦旱；乘势利导、因时制宜。</li>
  </ul></div>
 '''),
 ('keypoints', '⭐ 重难点', r'''
  <div class="sec-title">讨论题与知识点的对应表</div>
  <table><tr><th>讨论主题</th><th>主要调用的知识</th></tr>
    <tr><td>都江堰 主题一（结构功能、涌现、边界）</td><td>第二讲：系统定义、六大属性、结构与功能、开放系统、复杂巨系统</td></tr>
    <tr><td>都江堰 主题二（设计哲学、反馈）[[考点:design-tradeoff]]</td><td>第三讲整体最优化/满意性；第六讲因果反馈回路、负反馈、延迟</td></tr>
    <tr><td>都江堰 主题三（需求、约束、生命周期、风险）</td><td>第一讲两个引题；第四讲霍尔时间维、SA 程序与 5W1H</td></tr>
    <tr><td>都江堰 主题四、五（文化系统、简约、可持续、演进）[[考点:discussion]]</td><td>第二讲系统分类与系统思想三阶段；第三讲应用领域与学科性质</td></tr>
    <tr><td>港珠澳大桥 课题一、二[[考点:group-modeling]]</td><td>第三讲满意性；第四讲 SA 评价、切克兰德根定义与概念模型</td></tr>
    <tr><td>港珠澳大桥 课题三、四[[考点:group-modeling]]</td><td>第三讲阿波罗计划；第四讲霍尔三维结构</td></tr>
    <tr><td>ISM 六组题[[考点:group-modeling]]</td><td>第五讲 ISM 实用/规范方法；第六讲因果回路（恶性循环）</td></tr>
  </table>
  
 '''),
 ]
},
]
