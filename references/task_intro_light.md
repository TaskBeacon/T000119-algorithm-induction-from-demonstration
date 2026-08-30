# 示范驱动的算法归纳：儿童序列结构学习、抽象迁移及其测量边界

人类能够依据少量观察形成适用于新对象和新情境的规则，但行为上重现一个序列，并不足以区分逐项模仿、局部关联与生成性结构学习。示范驱动的算法归纳任务（Algorithm Induction from Demonstration）通过改变反应材料、符号种类及序列长度，检验学习者能否保留示范中的关系组织。Pitt 等于 2026 年提出的实验将彩球动作续接与几何图案迁移结合，并以反应序列的结构建模补充正确率分析，其核心问题是儿童是否能够在缺乏规则说明与正误反馈时推断潜在生成程序（[Pitt et al., 2026](https://doi.org/10.1038/s41467-026-73029-9)）。该范式目前主要提供发展与跨文化行为证据，相关脑成像研究来自具有相近结构操作的序列任务，须与直接验证严格区分。

## 1. 范式提出与理论背景

算法归纳将学习表述为发现能够生成观察结果的规则组合。思维语言（Language of Thought, LoT）模型假定，重复、条件判断及列表操作等基本运算可以组合为复杂程序；候选程序依据解释数据的能力与复杂度获得不同权重。由此，同一短序列可能对应若干合理程序，学习的结果也可能是部分正确或系统偏离的规则。Rule 等（2020）将程序构建与修改引入发展理论，强调学习者已有的运算、搜索过程及评价目标均需明确规定；这一理论并不意味着儿童必须掌握计算机编程或能够口头报告规则（[Rule et al., 2020](https://doi.org/10.1016/j.tics.2020.07.005)）。

本任务有两条直接相关的方法学来源。婴儿人工语言研究使用新音节检验重复位置关系的迁移，例如熟悉 ABB 后区分新材料中的同构与异构序列（[Marcus et al., 1999](https://doi.org/10.1126/science.283.5398.77)）。早期数学研究则比较重复、增长图案以及续接、转译、识别等操作，发现图案类型与反应要求共同影响儿童表现（[Wijns et al., 2019](https://doi.org/10.1016/j.ecresq.2019.06.004)）。前者说明跨材料测试的必要性，后者提示简单续接不能代表所有形式的结构理解。

几何序列研究进一步把重复、旋转和对称组合成可计算的描述语言，以最小描述长度（minimum description length, MDL）预测空间序列学习。成人、学前儿童及接受较少正规教育的群体均表现出对部分几何规则的敏感性（[Amalric et al., 2017](https://doi.org/10.1371/journal.pcbi.1005273)）。Pitt 等（2026）的推进在于降低对特定知识的依赖，同时要求学习者生成完整反应，再比较程序模型与局部统计模型。其任务名称因此应指向这一新近的两实验组合，不能将所有模式识别或序列学习任务视为同一范式。

## 2. 任务逻辑、流程与核心参数

原始动作实验由实验者将彩球放入左右两个容器，按 Sort、Double、Hitch 的顺序示范。每个条件展示四步，随后儿童在约 50 秒内继续操作，不规定固定动作数，也不提供正误反馈。Sort 要求按照颜色分配容器并交替操作；Double 在此基础上增加单球与双球数量的交替；Hitch 则要求每次主色球操作均带有第三色球。颜色、方向、数量及其组合为可分离的行为特征，能够识别“已学会分类、尚未学会交替”等局部规则获得情况（Pitt et al., 2026）。

原始图案实验采用持续可见的印刷样例和实体图块，依次呈现 ABAB、ABBA、ABCB、ABCCBA、AAABBB、ABBCCC 六种结构，分别涉及交替、镜像、伴随、分组与增长。每个样例依次完成四个条件。Copy 使用相同图块和长度，检验任务理解；Translate 更换全部图块而保持长度，检验关系结构能否脱离具体颜色与形状；Integrate 增添一种图块并加长反应板，要求至少使用每种材料一次；Extend 使用转译后的材料，将反应长度增至 12。不同条件的反应板为 4—12 格，每次重新构造，样例全程保留。原始方法未规定统一的图案作答秒数，也未采用自适应难度控制（Pitt et al., 2026）。

Copy 是理解检查，而不是算法归纳的充分证据。原始研究允许未正确复制者再尝试，并在持续失败时排除该样例的后续分析。Translate 相对 Copy 增加材料替换，但逐项建立对应关系仍可支持成功；Integrate 与 Extend 则进一步增加未知符号或未示范位置，更有助于检验生成性迁移。不过，这些对比同时改变长度、选择集合及反应负荷，不能直接解释为纯粹的“抽象能力成本”。对条件差异的研究应保留每一步选择与完成状态，并考虑长度及材料数量的影响。

原始分析区分两种结果：反应与样例目标结构有多接近，以及反应自身有多强的算法规律性。前者使用特征准确度，或到若干允许目标中最近目标的 Damerau–Levenshtein 编辑距离，并通过打乱反应顺序建立保留材料频数的机会基线；后者逐一遮蔽反应中的位置，由程序模型预测该位置，另与一元、二元、三元统计模型比较。二者联合才能区分随机作答、规则误解和规则迁移，单独报告完全匹配率会损失这一解释能力（Pitt et al., 2026）。

## 3. 主要行为与神经科学发现

### 3.1 结构获得与跨材料迁移

原始研究最有解释力的发现是，儿童的偏离反应仍具有结构。美国及玻利维亚 Tsimane’ 儿童在动作任务中常能保留颜色分配、交替或伴随关系的部分特征；掌握完整计数程序并非观察到这类表现的必要条件。程序模型对反应中遮蔽位置的预测优于所比较的局部统计模型，支持对生成规则的建模。图案实验在 Tsimane’ 儿童中进一步表明，反应通常与当前样例的结构对应，且在增添符号、增加长度时仍有规律；但特定镜像转译条件出现向交替结构偏移，提示既有偏好及固定呈现顺序可能共同作用（Pitt et al., 2026）。

这一结果与“结构压缩减轻记忆需求”的证据相容，但两者所测过程不同。Planton 等（2021）在视觉与听觉二元序列中发现，由嵌套重复和交替的最短描述定义的复杂度，能够预测主观复杂度及违例检测表现，且在纳入转移概率后仍提供额外解释（[Planton et al., 2021](https://doi.org/10.1371/journal.pcbi.1008598)）。这些实验要求学习并检测序列偏差；Pitt 范式要求从有限样例生成新序列。因此，压缩理论提供了候选表征，尚不能凭行为相似性认定两类任务使用相同的搜索过程。

跨发展阶段的结果也需要校准。婴儿抽象重复规则的元分析显示，刺激是否具有经验上的意义会影响学习表现（[Rabagliati et al., 2019](https://doi.org/10.1111/desc.12704)）。随后四实验室、96 名婴儿的近似重复研究未复现 Marcus 等的注视时间差异（[Geambașu et al., 2023](https://doi.org/10.1111/desc.13244)）。这一结果不能否定年长儿童的主动构造证据，但限制了从学龄儿童迁移表现直接推断婴儿已具有同等算法归纳能力的论证，也说明材料、参与方式及测量指标可能改变可观察的效应。

### 3.2 相关序列研究的空间与时间证据

目前核实的原始范式研究未采集功能磁共振成像（functional magnetic resonance imaging, fMRI）或脑电图（electroencephalography, EEG）。最接近的神经证据来自可压缩序列加工。Wang 等（2019）将空间位置序列中的嵌套规则与眼动预测相联系，发现客观复杂度与双侧额下回活动相关，对嵌套结构的主观预测则与右侧背外侧前额叶等区域活动相关。相关额顶区域与数学任务定位区有重叠，但未表现为经典语言网络的同等参与（[Wang et al., 2019](https://doi.org/10.1016/j.neuroimage.2018.10.061)）。这支持按规则层级而非按单个动作描述序列加工；工作记忆需求和控制负荷仍是重要解释因素。

Al Roumi 等（2023）将 fMRI 与脑磁图（magnetoencephalography, MEG）用于 16 项二元声音序列。随最短描述复杂度增加，熟悉序列诱发活动增强，而违例反应减弱、延迟，符合复杂序列较难形成精确预测的解释（[Al Roumi et al., 2023](https://doi.org/10.7554/eLife.84376)）。该时间证据来自 MEG，不能转称 EEG 成分；其材料、训练量和违例检测要求也不同于示范后的主动归纳。结合符号程序理论，较合理的推论是多个神经系统可能采用相似的组合原则；本任务尚未确立专属神经表征及其因果必要性（[Dehaene et al., 2022](https://doi.org/10.1016/j.tics.2022.06.010)）。

## 4. 范式发展与主要应用

该范式目前最明确的应用是检验算法归纳与正规教育、数概念发展的关系。跨文化设计将算法表现与计数知识分开测量，避免用学校数学熟练度直接定义结构学习能力。原始研究中，有关学校教育的关联随实验及结果指标而异：接近预设目标的程度与反应自身的规律性并不总受同一因素影响。故“较少学校教育的儿童也能归纳规则”不等同于“经验或教育对归纳没有影响”（Pitt et al., 2026）。

教育应用需要联系特定数学结果。Di Lonardo Burr 等（2022）发现，幼儿园非数值重复图案能力能够在语言、注意、数量能力及母亲教育程度之外，预测一年后的应用题和算术流畅性，但对数字排序未体现同等增量贡献（[Di Lonardo Burr et al., 2022](https://doi.org/10.1016/j.jecp.2022.105478)）。与 Wijns 等（2019）的条件差异结合，这说明图案学习可以作为数学发展的相关前驱能力，但作用依赖操作和结局指标。现有证据未建立本两区组任务的临床诊断效度，也未证明训练该任务可以改善广泛认知能力。

## 5. 测量效度与解释边界

有限示范存在不可消除的规则不确定性。例如 ABBA 可被解释为四项整体重复，也可被解释为围绕中心的镜像；延长时两者产生不同答案。评价应预先规定可接受规则及材料置换等价类，保留开放反应，并分别分析样例特异性和反应规律性。原始程序模型只观察被试反应，不观察示范，因此模型预测成功主要说明反应可由较简洁程序描述；只有再结合反应与给定样例的对应关系，才支持从示范获得规则的解释（Pitt et al., 2026）。

模型优势取决于候选模型和信息条件。原文二元、三元基线依据前一或前两项预测，程序模型利用遮蔽位置以外的序列信息；两者可利用的上下文不同。有限长度反应对局部概率估计不利，程序模型则受基本运算、简洁性先验及搜索预算影响。因此，优于特定 n 元模型不等于排除了所有关联学习、知觉组织或混合策略（Pitt et al., 2026）。未来的区分性检验应使候选机制在新刺激上产生不同预测，并比较独立保留数据中的表现；复杂度指标也需区分物理序列长度与所假定语言中的描述长度（Planton et al., 2021）。

截至 2026 年 8 月，已核实文献尚未提供本范式的独立多中心重复、重测信度、年龄常模或个体诊断阈值。少量且结构异质的项目，不宜直接假定可汇总为单一稳定能力。固定顺序可能造成策略迁移，复制失败后的排除会改变样本构成；保留样例降低记忆保持要求，却增加视觉比较的可用性。研究设计应预先定义有效试次、超时与理解失败的处理，并将感知辨别、说明理解和操作熟练度与结构归纳区分。跨群体分数可比性需要直接验证，不能仅由相同刺激与程序保证。

## 6. TaskBeacon 中的任务实现

### 6.1 任务资源与访问入口

| 资源 | ID | 用途 | 地址 |
|---|---|---|---|
| 完整本地源码 | T000119 | 中文 PsyFlow/PsychoPy 行为实验 | [源仓库](https://github.com/TaskBeacon/T000119-algorithm-induction-from-demonstration) |
| 浏览器配套源码 | H000119 | 中文行为型浏览器预览 | [源仓库](https://github.com/TaskBeacon/H000119-algorithm-induction-from-demonstration) |
| 在线体验 | H000119 | 共享运行器入口 | [运行任务](https://taskbeacon.github.io/psyflow-web/?task=H000119-algorithm-induction-from-demonstration) |

上述仓库与公开运行器任务清单已核验。T000119 为完整本地行为实现；H000119 保留相同 27 个逻辑试次与配置时长，未缩短条件覆盖。浏览器预览不构成独立心理测量验证，也不代表 EEG 或 MRI 采集版本。

### 6.2 实现流程与关键参数

![TaskBeacon 示范驱动算法归纳流程](../task_flow.png)

图 1. 当前实现的两区组流程与条件示意。动作区组按 Sort、Double、Hitch 各呈现四步示范，每步 1 秒；红、蓝球分别与左右容器配对，Double 增加单球/双球交替，Hitch 每步增加黑色伴随球。反应期保留示范摘要，50 秒内按顺序点击八个动作选项。图案区组按正文列出的六种结构，各完成 Copy、Translate、Integrate、Extend，样例持续可见，反应窗均为 60 秒。样例 A/B/C 为绿三角、蓝菱形、橙方形；转译材料 A/B/C/D 为黑圆、红梯形、白菱形、紫五边形，实际使用的种类依条件确定。Copy 保持材料与长度；Translate 更换材料；Integrate 使用新材料并增加一种，六样例的目标长度依次为 6、6、6、8、9、10；Extend 使用转译材料填满 12 格。每试次后为空屏 0.5 秒，无抖动、正误反馈、奖励或自适应规则。起始颜色、颜色—容器及 Double 颜色—数量配对按参与者确定性平衡。图为概念示意，完整样例与材料映射以本图注为准。

当前版本将原研究的两个独立实验合并为 3 个动作试次及 24 个图案试次；固定八次动作选择、每步 1 秒和图案 60 秒截止为数字化改编。Copy 不通过时不自动重试或跳过迁移。系统记录有序选择、逐次时间、首反应及完成时延、超时、完全匹配、位置准确度、编辑距离和材料覆盖。评分以单一固定目标计算普通 Levenshtein 距离，Extend 目标统一为样例重复至 12 项；这与原文允许多种目标及置换等价答案的分析不同。正式研究需据原始序列重建结构评分，不能将程序给出的完全匹配率直接作为原论文算法归纳指标。

## 参考文献

Al Roumi, F., Planton, S., Wang, L., & Dehaene, S. (2023). Brain-imaging evidence for compression of binary sound sequences in human memory. *eLife, 12*, e84376. https://doi.org/10.7554/eLife.84376

Amalric, M., Wang, L., Pica, P., Figueira, S., Sigman, M., & Dehaene, S. (2017). The language of geometry: Fast comprehension of geometrical primitives and rules in human adults and preschoolers. *PLOS Computational Biology, 13*(1), e1005273. https://doi.org/10.1371/journal.pcbi.1005273

Dehaene, S., Al Roumi, F., Lakretz, Y., Planton, S., & Sablé-Meyer, M. (2022). Symbols and mental programs: A hypothesis about human singularity. *Trends in Cognitive Sciences, 26*(9), 751–766. https://doi.org/10.1016/j.tics.2022.06.010

Di Lonardo Burr, S. M., Xu, C., Douglas, H., LeFevre, J.-A., & Susperreguy, M. I. (2022). Walking another pathway: The inclusion of patterning in the pathways to mathematics model. *Journal of Experimental Child Psychology, 222*, 105478. https://doi.org/10.1016/j.jecp.2022.105478

Geambașu, A., Spit, S., van Renswoude, D., Blom, E., Fikkert, P. J. P. M., Hunnius, S., Junge, C. C. M. M., Verhagen, J., Visser, I., Wijnen, F., & Levelt, C. C. (2023). Robustness of the rule-learning effect in 7-month-old infants: A close, multicenter replication of Marcus et al. (1999). *Developmental Science, 26*(1), e13244. https://doi.org/10.1111/desc.13244

Marcus, G. F., Vijayan, S., Bandi Rao, S., & Vishton, P. M. (1999). Rule learning by seven-month-old infants. *Science, 283*(5398), 77–80. https://doi.org/10.1126/science.283.5398.77

Pitt, B., Leib, E., O’Shaughnessy, D., Gallardo, C., Ferrigno, S., & Piantadosi, S. T. (2026). Children use algorithm induction to discover patterns in data. *Nature Communications, 17*, 7017. https://doi.org/10.1038/s41467-026-73029-9

Planton, S., van Kerkoerle, T., Abbih, L., Maheu, M., Meyniel, F., Sigman, M., Wang, L., Figueira, S., Romano, S., & Dehaene, S. (2021). A theory of memory for binary sequences: Evidence for a mental compression algorithm in humans. *PLOS Computational Biology, 17*(1), e1008598. https://doi.org/10.1371/journal.pcbi.1008598

Rabagliati, H., Ferguson, B., & Lew-Williams, C. (2019). The profile of abstract rule learning in infancy: Meta-analytic and experimental evidence. *Developmental Science, 22*(1), e12704. https://doi.org/10.1111/desc.12704

Rule, J. S., Tenenbaum, J. B., & Piantadosi, S. T. (2020). The child as hacker. *Trends in Cognitive Sciences, 24*(11), 900–915. https://doi.org/10.1016/j.tics.2020.07.005

Wang, L., Amalric, M., Fang, W., Jiang, X., Pallier, C., Figueira, S., Sigman, M., & Dehaene, S. (2019). Representation of spatial sequences using nested rules in human prefrontal cortex. *NeuroImage, 186*, 245–255. https://doi.org/10.1016/j.neuroimage.2018.10.061

Wijns, N., Torbeyns, J., Bakker, M., De Smedt, B., & Verschaffel, L. (2019). Four-year olds’ understanding of repeating and growing patterns and its association with early numerical ability. *Early Childhood Research Quarterly, 49*, 152–163. https://doi.org/10.1016/j.ecresq.2019.06.004
