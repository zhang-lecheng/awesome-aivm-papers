# Awesome AIVM Papers

[English](README.md) | **简体中文**

面向人工智能与虚拟代谢研究的论文、教程和学习入口。持续完善，欢迎通过 Issue 或 Pull Request 补充资料。

**[浏览学术看板](https://zhang-lecheng.github.io/awesome-aivm-papers/)** · [阅读方法](METHODOLOGY.md) · [贡献文献](CONTRIBUTING.md)

已收录 **45 篇**文献。入门库长期维护；近期论文每周日 09:00（Asia/Shanghai）由 DeepSeek Harness 更新，模型为 `westlake/deepseek-flash`。

本项目覆盖代谢网络重建、酶约束模型、酶动力学预测、组学与通量、机制与机器学习融合，以及单细胞代谢。

## 建议阅读顺序

1. **理解约束与通量**：从 FBA 的守恒条件、反应边界和目标函数开始，再用 COBRApy 动手。 入口：FBA、COBRApy、COBRA Toolbox 3.0。
2. **读懂一个代谢网络**：比较酵母、人类和自动重建模型；学习基因、反应与代谢物如何对应。 入口：Yeast9、Human1、Recon3D、CarveMe、MEMOTE。
3. **加入酶容量与动力学**：理解酶丰度和 kcat 如何约束通量，再研究 AI 参数预测与系统优化。 入口：GECKO、DLKcat、UniKP、EnzymeTuning。
4. **连接数据与机制**：比较组学到通量的监督学习，以及神经网络和约束优化共同预测表型。 入口：组学到通量的监督学习、神经网络与机制模型融合。
5. **走向细胞状态与实验**：比较单细胞代谢推断与实测证据，研究推断出的差异能否指导干预。 入口：scFEA、Compass、METAFlux、SCOOTI。

## 本周更新

最新一期：[2026-11-29](weekly/2026-11-29.md)。

本期窗口为 2026-11-19 至 2026-11-29：自上次成功的 2026-11-22 向前重叠三天，共返回 46 条候选，是近期数量最多的一期。arXiv 采集在修复后首次成功返回，本周有 1 篇 arXiv 预印本进入候选，连续三周的 arXiv 故障到此结束；Europe PMC 第 1 路完整返回，第 2、3 路触及每查询 30 条上限（各命中 43 条），属常规上限而非故障，可能遗漏部分条目。本期直接相关的论文异常集中，可称为酶约束模型的一周。ENCORE 把从宏基因组到群落酶约束模型再到报告代谢物的流程打通，用帕金森病队列检验；M-SCAN 把表达量、有害突变、预测 kcat、可逆反应方向与组织特异营养约束逐样本拼成通量状态，对 11 个细胞系的交换通量得到 Spearman 0.70；FluxStack 用酶约束通量景观预测蓝细菌的 CRISPRi 适应度，四分类任务准确率 0.97；而 van den Bogaard 等人的 PAMparametrizer 给出了本期最重要的负面信息：只用四个胞外交换速率去标定五千多个 kcat 时问题本身欠定，虽然能复现生长与交换表型，十个替代模型之间的胞内通量分布却差异显著，说明胞外表型拟合得好不等于内部通量可信。这一条直接限定了另外三篇的可信边界：凡是靠表型或丰度约束反推胞内通量的工作，都必须报告参数与通量的不确定性范围。本周另有两篇 OUP 文章两次返回 403，只能按摘要收录并降级观察区。

## 前瞻与综述

- **代谢通路重建框架** — [Artificial intelligence revolutionizes cellular metabolic pathway reconstruction](https://doi.org/10.1016/j.tibs.2026.01.003)。Trends in biochemical sciences, 2026。
  文章讨论如何把逆合成规划与生物约束结合，重建有生物可行性的代谢通路；同时连接单个通路和系统层面的建模，以及大语言模型参与理解、设计、评价和优化的可能方式。
  - 为什么读：从通路设计与系统约束两端理解 AI 如何参与代谢研究。
  - 阅读时注意：这是概念框架；具体路线的有效性仍需要依赖相应的模型与实验结果。

- **AI Virtual Cell** — [How to build the virtual cell with artificial intelligence: Priorities and opportunities](https://doi.org/10.1016/j.cell.2024.11.015)。Cell, 2024。
  这篇前瞻提出用多尺度、多模态神经网络表示并模拟分子、细胞与组织，讨论构建虚拟细胞所需的数据、评价与协作。它提供整体研究愿景，适合先理解代谢模型在虚拟细胞中的位置。
  - 为什么读：先理解虚拟细胞要支持哪些科学问题，再决定代谢模块该预测什么。
  - 阅读时注意：文章提出研究议程，没有给出一个已经完成全部能力的虚拟细胞系统。

- **新收录** — [AI-enabled fungal biomanufacturing: from genome mining to the artificial intelligence virtual cell](https://europepmc.org/article/PMC/PMC13647374)。Mycology, 2026。
  这是一篇综述，梳理 AI 在丝状真菌生物制造中的作用，覆盖基因组挖掘、酶与通路分析、基因组编辑、代谢网络建模和发酵控制，并把组学、机制模型与机器学习整合表述为 AIVC 统一多尺度框架。文中强调真菌必须有隔室化代谢、复杂分泌与形态依赖产量等真核特异性，且把数据质量与标准化、跨尺度整合与可解释性、以及计算预测和实验验证之间的差距列为关键挑战。
  - 为什么读：它在阅读路径上把 GEM 与机器学习融合放到具体生物制造场景中，明确虚拟细胞在真核体系中必须补上隔室与分泌两类结构，可作为判断 AIVC 类工作是否真正超出任务级拼装问题的检查清单。
  - 阅读时注意：全文以条目式回顾为主，未给出跨尺度融合的定量基准、误差传播分析或新验证实验；对真菌 GEM 的评述只提到已有模型与动态 FBA 的历史案例，读者无法据此判断 AIVC 框架相对现有混合模型的增量收益。

- **新收录** — [Roadmap for inferring metabolic regulation using multiomics, machine learning, and genome-scale modeling.](https://doi.org/10.1038/s44324-026-00138-w)。npj metabolic health and disease, 2026。
  这是一篇方法路线图综述，把代谢调控分为转录、翻译后修饰与别构三类，分别梳理数据驱动方法与基因组尺度模型方法，重点在“发现新的调控因子”而非按已知机制模拟。文章用两张表逐条列出代表方法的数学框架、所需组学数据、是否稳态或动态、以及验证状态，并给出从选定物种到机制推断的决策流程图。作者明确指出，所列工具中大多数只有回溯性验证，并建议把计算提出的调控关系再次用于建模，以同时改进预测并充当一种验证。
  - 为什么读：它提供了当前最实际的一张清单：哪类调控层需要哪些组学输入、方法在稳态还是动态下成立、以及验证到底走到哪一步。对设计“从组学到调控再到通量”的研究链条、以及判断一个号称发现新调控因子的结果是否可信，这张表比泛泛讨论 AI 有用得多。
  - 阅读时注意：作为综述，它本身不产生新的实验数据，也没有对所列方法做统一定量基准；表格中的验证状态多为作者转述，回溯性验证与前瞻实验的界限依赖各原始研究自述，读者仍须回到原文确认样本与划分。此外语料限定在模式微生物与人类细胞，非模式物种的经验不能直接沿用。

## FBA 与约束建模

- **COBRA Toolbox 3.0** — [Creation and analysis of biochemical constraint-based models using the COBRA Toolbox v.3.0](https://doi.org/10.1038/s41596-018-0098-2)。Nature protocols, 2019。
  这篇协议系统介绍如何建立和分析生化约束模型，覆盖模型重建、分析与多种应用。它适合与 FBA 入门配合使用，帮助读者把一个数学优化问题扩展为规范的代谢模型工作流程。
  - 为什么读：查阅约束建模的标准操作、分析方法与可复现流程。
  - 阅读时注意：教程包含多种方法，实际研究需要按数据和目标选择，而非全部套用。

- **COBRApy** — [COBRApy: COnstraints-Based Reconstruction and Analysis for Python](https://doi.org/10.1186/1752-0509-7-74)。BMC systems biology, 2013。
  COBRApy 提供 Python 接口建立、修改和分析约束代谢模型，是运行 FBA、基因删除和模型分析的常用工具。读完 FBA 基础后，可以用它把化学计量矩阵、培养基和基因反应关系转化成可执行实验。
  - 为什么读：作为动手入口，复现最简单的生长预测和单基因删除实验。
  - 阅读时注意：软件工具提供求解能力；模型的生物学正确性仍取决于网络和约束。

- **FBA** — [What is flux balance analysis?](https://doi.org/10.1038/nbt.1614)。Nature biotechnology, 2010。
  通量平衡分析的入门文章，介绍如何用化学计量矩阵、稳态质量守恒、反应上下界及目标函数刻画可行通量。它是理解基因组尺度代谢模型、酶约束模型与后续机器学习融合方法的理论起点。
  - 为什么读：掌握 Sv=0、可行解空间和目标函数，后面的 GEM 工作才容易读懂。
  - 阅读时注意：FBA 依赖稳态、网络边界和目标函数；一个最优解不能自动代表细胞的真实通量。

- **新收录** — [gpuGEM: GPU-based linear optimisation of genome-scale metabolic models](https://arxiv.org/abs/2610.24106v1)。arXiv, 2026。
  作者发布开源 Python 库 gpuGEM，把 FBA 及其耦合约束写成线性规划后交给 NVIDIA cuOpt 的 PDLP 求解器，并给出按反应数 10 万为界的大小自适应精度、容差与预求解设置。在覆盖 95 到 118 万变量、共十个模型的基准上，以目标值、原始可行性与边界满足性对照 HiGHS 与 Gurobi，报告 1.1 到 94 倍加速；其中八个模型的客观反应由自身边界钉住，该项一致只算一致性检查。另在候选基因优先级流程中把端到端时间从 41 秒降到 21 秒。
  - 为什么读：基因敲除扫描、通量变异分析、模型个体化和队列研究都要成百上千次求解，求解器耗时直接决定可行性。这篇把求解器选择、可行性与数值稳定性当成主要变量来验证，并给出可复现的开源栈，对把 GEM 工作流接进 GPU 训练与推理管线有直接参考价值。
  - 阅读时注意：方法页正文在 Results 一节因 LaTeXML 转换失败而截断，大模型加速倍数、残差放宽与迭代次数关系等细节只能在摘要层面采信。所报加速来自单一工作站（RTX A4500），且未评估不同退化程度模型上可行性判定的生物后果，实际收益需自行复现。

- **新收录** — [Advances and challenges in the prediction of atom transition maps.](https://doi.org/10.1016/j.biotechadv.2026.109087)。Biotechnology advances, 2026。
  系统综述梳理生化反应原子转移图的预测方法，把反应级别与全网络级别的方法分类比较，并重点讨论深度学习单独使用或与优化方法结合的趋势。作者指出在共享反应机理的数据上用机器学习预测原子转移图存在数据泄漏，并用统一测试集重新检验若干代表性深度学习模型来展示问题严重性。由于该刊未开放全文且 Europe PMC 全文接口报错，本期仅依据摘要。
  - 为什么读：原子转移图是同位素示踪通量估计的前提，若预测本身存在泄漏，下游通量估计的分辨率与置信度会被系统性高估。它把评估泄漏问题直接摆在代谢网络方法面前，对判断能否依赖模型产生的原子映射来做 13C 通量分析很关键。
  - 阅读时注意：未取得全文，统一测试集如何构造、泄漏的定义与量化指标、以及重评后各模型性能下降的具体幅度都无法核实；因此该文指出的问题虽重要，目前不能引用具体数字。

- **新收录** — [SABIO-RK in 2027: enzyme kinetics data with modernized framework and enhanced data access.](https://doi.org/10.1093/nar/gkag1118)。Nucleic acids research, 2026。
  SABIO-RK 是专家策展的生化反应与酶动力学参数数据库，本期报道其基础设施与接口全面重构：以统一的 JSON 框架整合数据录入、策展与公开访问，并加入完整版本控制以保证可复现；新检索界面支持 60 余个字段，提供只读 RESTful API，可返回 JSON、CSV、SBML 与 EnzymeML 格式。截至 2026 年 9 月，该库包含 76,973 条记录、来自 8,149 篇文献，覆盖 10,375 个反应、2,315 个 EC 编号与 14,224 个化合物。因出版商页面两次返回 403，本期仅依据摘要。
  - 为什么读：酶约束模型的参数来源是被反复低估的瓶颈。版本控制加 REST/EnzymeML 导出意味着同一批次训练数据与模型参数可以被固定和复现，这对把 kcat 预测接入重建流程、以及避免训练集与评测集随数据库更新而漂移，是直接的基础设施保障。
  - 阅读时注意：未取得全文，版本控制的具体粒度（按条目还是按整库快照）、历史数据能否回溯访问、以及 REST 接口的稳定性承诺与限流策略都无法核实；这些细节决定了它能否真正支撑可复现的研究流程。

- **新收录** — [Interpreting NADH fluorescence lifetime across timescales.](https://doi.org/10.1038/s42003-026-11344-z)。Communications biology, 2026。
  这篇工作讨论 NADH 荧光寿命成像的解读前提：该方法通常被读作糖酵解与氧化呼吸之间的平衡，而这种解读默认实验中 NADH 结合的有效构象景观足够稳定。作者指出该假设会在两个方向上失效，一是较慢方向，即长时间处理或分化在数小时到数天内重塑 NADH 结合酶的身份与丰度；二是较快方向。因出版商页面仅返回摘要、Europe PMC 检索接口返回 503，本期未取得全文，具体时间尺度与验证方式无法核实。
  - 为什么读：NADH 荧光寿命常被当作代谢状态的实时代理来使用，若其解读前提只在短时扰动下成立，那么任何用它来佐证模型预测的长期实验都需要重新界定证据强度。这直接关系到虚拟代谢的验证链条：什么信号可以作为通量或氧化还原状态的独立佐证。
  - 阅读时注意：本期仅有摘要，具体的时间尺度边界、所用细胞体系与实证验证方式均未核实，因此无法判断这一批评是方法学推理还是有定量实验支撑；在拿到全文前不应把它当作已确立结论引用。

- **新收录** — [Principles of evolution guide parametrization of enzyme turnover numbers to support cellular objectives.](https://doi.org/10.1038/s41540-026-00844-7)。NPJ systems biology and applications, 2026。
  作者把 sEnz（量化各酶对通量的控制系数）与遗传算法结合，构成 PAMparametrizer，让蛋白质分配模型中的 kcat 朝实测交换通量进化。在 E. coli 中，仅用四个胞外交换速率去标定五千多个 kcat，问题本身欠定；作者用十个替代模型的变异系数把酶分成四类区制，显示胞内通量与 kcat 的变化幅度显著分化。尽管十个替代模型中有九个对实验残差离散度小于原 GotEnzymes 参数模型（四个达到 p≤0.01），预测的胞内通量分布仍差异明显。该流程在谷氨酸棒杆菌上提高了代谢行为预测，在恶臭假单胞菌上因实测数据有限只能恢复交换表型。
  - 为什么读：这是本期最有信息量的一篇，因为它把“胞外表型拟合得好”与“胞内通量可信”明确拆开，并用替代模型集合给出量化证据：同一套交换数据可以支撑多个通量分布。对任何用丰度或表型约束反推通量的工作，这篇提供了必须报告的不确定性度量（kcat 与通量的变异系数、区制分类），也解释了为什么高度通用的菌株更难参数化。
  - 阅读时注意：训练与评估都用同一套交换通量，替代模型之间差异大正说明解不唯一，但没有独立的胞内通量测量（如 13C-MFA）来判定哪一个替代模型更接近真实；十个替代模型的改进幅度用离散度检验衡量，并非预测精度；恶臭假单胞菌的结果表明该流程在数据少的物种上基本失效。

## GEM 与模型重建

- **Yeast9** — [Yeast9: a consensus genome-scale metabolic model for S. cerevisiae curated by the community](https://doi.org/10.1038/s44320-024-00060-7)。Molecular systems biology, 2024。
  社区持续维护的酿酒酵母基因组尺度代谢模型。作者将单细胞转录组、蛋白组和大量突变株表达数据接入模型，研究渗透压和氮源适应，并比较模型通量表示与表达表示在功能预测中的表现。
  - 为什么读：适合学习真实 GEM 如何维护、如何整合组学，以及如何设计遗传扰动分析。
  - 阅读时注意：由表达约束得到的通量属于模型推断，需要与实测通量或独立表型核对。

- **Human1** — [An atlas of human metabolism](https://doi.org/10.1126/scisignal.aaz1482)。Science signaling, 2020。
  Human1 将既有的人类代谢重建整合成统一模型，为组学数据分析和组织、疾病相关代谢研究提供共同起点。它适合与酵母模型并读，理解人类细胞的代谢网络、基因注释与条件化分析如何衔接。
  - 为什么读：从微生物过渡到人类细胞时，使用一个有持续维护基础的参考模型。
  - 阅读时注意：通用人类网络需要按组织、细胞状态和培养条件设置，不能直接视为特定细胞的模型。

- **Virtual Metabolic Human** — [The Virtual Metabolic Human database: integrating human and gut microbiome metabolism with nutrition and disease](https://doi.org/10.1093/nar/gky992)。Nucleic acids research, 2019。
  Virtual Metabolic Human 将人类和肠道微生物代谢与营养、疾病信息整合到数据库中。它提供跨宿主、微生物和饮食的反应与代谢物索引，可以作为搭建代谢研究数据入口和检查标识符的参考。
  - 为什么读：查代谢物、反应和生物背景，了解宿主与微生物代谢的组织方式。
  - 阅读时注意：数据库中的关联和模型条目需要按具体研究情境核实，不能替代条件化测量。

- **Recon3D** — [Recon3D enables a three-dimensional view of gene variation in human metabolism](https://doi.org/10.1038/nbt.4072)。Nature biotechnology, 2018。
  Recon3D 将人类代谢网络和蛋白三维结构等信息联系起来，支持分析基因变异对代谢功能的可能影响。它提供从基因、酶结构到系统代谢表型的跨尺度组织方式，是理解机制约束如何扩充的重要资源。
  - 为什么读：了解人类 GEM 如何连接蛋白结构与遗传变异。
  - 阅读时注意：把结构信息映射到网络，并不自动确定每个变异的细胞内动力学效应。

- **CarveMe** — [Fast automated reconstruction of genome-scale metabolic models for microbial species and communities](https://doi.org/10.1093/nar/gky537)。Nucleic acids research, 2018。
  CarveMe 自动从通用模型出发，为微生物物种和群落重建基因组尺度代谢网络。它让重建成为可重复的计算流程，适合研究大规模自动建模、网络缺口和群落代谢交换。
  - 为什么读：理解自动重建与人工审校之间的分工，建立微生物模型作为方法实验平台。
  - 阅读时注意：自动重建和补洞依赖先验与培养条件，关键反应和预测表型仍需审查。

- **新收录** — [Nutrient control enables metabolic reconstruction of <i>Lacticaseibacillus rhamnosus</i> GG and analysis of secretions.](https://doi.org/10.1128/msystems.01124-26)。mSystems, 2026。
  作者为益生菌鼠李糖乳杆菌 GG（LGG）给出首个手工整理基因组尺度代谢模型，做法是联合多个自动草稿模型、已发表研究文献与高通量确定成分培养基实验完成重建与验证。结果包含一系列化学确定成分培养基、大量单组分营养缺失生长数据，以及关于分泌产物、乳酸与吲哚-3-甲醛的计算与体外对照，并据此刻画 LGG 的最小营养需求。此条依据摘要，因该刊非开放获取且无 PMCID，未取得全文。
  - 为什么读：营养需求数据是约束可用性的直接来源。与只做网络拓扑重建的草稿模型相比，这类以营养缺失实验闭环的重建方式，是判断模型能否可信地用于培养基设计与肠道环境模拟的关键依据。
  - 阅读时注意：未取得全文，实验重复数、具体生长判定阈值、模型预测与体外实验结果的一致性程度均无法核实；因此在确认这些数字之前，不应把该模型当作已验证的代谢模拟工具引用。

- **新收录** — [Transcriptome-Based, Genome-Scale Metabolic Modeling of <i>Haemonchus contortus</i> during Development and between Sexes.](https://doi.org/10.34133/csbj.0262)。Computational and structural biotechnology journal, 2026。
  作者构建了吸血线虫捻转血矛线虫的基因组尺度代谢模型 HaeconGEM v1：经同源推断、补缺与人工策展后含 1,420 个基因、11,873 个反应、8,206 个代谢物与 9 个分区，基因关联反应约占非边界反应的 70%。用 RIPTiDe 整合虫卵、L1 至 L3 幼虫、雌雄 L4 及成虫雌雄共 8 套公开 RNA-seq 数据，生成 8 个转录组约束模型，各模型共享代谢骨架但在反应组成与规模上差异明显。原始子系统比较显示转运与脂质功能差异受模型规模影响，因此改用通量采样，每个模型生成四组各 1,000 个通量向量，识别出转运、脂质与酰基辅酶 A、中心碳代谢、核苷酸、氨基酸及氧化磷酸化的配对差异。
  - 为什么读：这是一个寄生虫非模式物种的重建案例，值得注意的不是模型规模，而是方法上的自我校正：作者发现子系统层面的比较被模型规模混淆后改用通量采样，并明确指出采样分布描述的是模型允许的通量模式而非实测细胞内通量。对转录组如何进入模型（RIPTiDe 收缩而非直接当通量）与如何避免把模型规模误读成生物学差异，有直接示范作用。
  - 阅读时注意：没有任何同位素或通量实测数据，所有通量结论都是约束范围内的采样结果，无法判断哪一组可行通量更接近真实；模型本身继承同源分配、模板模型、补缺与人工策展的不确定性，反应与分区标注大量来自模板；作者明确表示本研究不识别也不验证药物靶点，因此这些差异目前是待检验假设。

- **新收录** — [Rule-based curation and validation in batch fermentation of a genome-scale metabolic model of the mycoprotein fungus Fusarium venenatum A3/5](https://arxiv.org/abs/2611.21775v1)。arXiv, 2026。
  作者为丝状真菌 Fusarium venenatum A3/5 构建了基因组尺度模型 iJL1143：从黑曲霉模型迁移，按同源性、热力学方向与文献规则逐项策展，并在 4 次富氧分批发酵（葡萄糖与果糖）中与未策展草稿模型对比。修正热力学方向与线粒体 GTP/GDP 载体方向后，草稿模型的最高 ATP 产率回到理论范围；在顺序糖摄取且不拟合参数的条件下，最终生物量平均偏差从 20% 降至 6%，再加入拟合的滞后时间后，生物量时间程误差从 4.88 降至 0.42 g/L。验证只比较生物量，没有代谢物或通量实测。
  - 为什么读：这篇论文给出把模板模型迁移到新物种的可复用流程：先用同源性与热力学规则修正反应方向和转运方向，再用发酵批次的时间程生物量做外部验证。对判断 GEM 的可信度来自哪一步策展、以及自动或学习型重建结果应当如何验收，是一个具体的对照案例。
  - 阅读时注意：验证只有生物量与时间程，没有代谢物、同位素或通量测量，因此无法判断模型内部的通量分配是否正确；4 个批次都限于富氧条件与葡萄糖/果糖，其他碳源与放大条件的预测能力未检验；模型仍继承黑曲霉模板的反应与基因关联，同源性规则也可能系统漏掉该真菌特有的代谢。

## 酶约束与动力学

- **EnzymeTuning** — [EnzymeTuning improves enzyme-constrained metabolic modeling and proteome abundance prediction through deep learning](https://doi.org/10.1038/s41467-026-73744-3)。Nature communications, 2026。
  EnzymeTuning 用生成对抗网络全局优化酶约束代谢模型中的 kcat，并结合蛋白降解常数推断蛋白合成率。作者在多种酵母与大肠杆菌中评价代谢模型和蛋白组丰度预测，分析不同营养限制下的酶资源分配。
  - 为什么读：比较独立预测 kcat 与为系统模型联合优化参数这两种研究路线。
  - 阅读时注意：优化后的参数服务于模型拟合；是否对应独立测得的细胞内酶动力学，需要额外核实。

- **UniKP** — [UniKP: a unified framework for the prediction of enzyme kinetic parameters](https://doi.org/10.1038/s41467-023-44113-1)。Nature communications, 2023。
  UniKP 将蛋白质和底物表示用于预测多类酶动力学参数。它可以与 DLKcat 对照阅读，比较数据整理、序列与化学表示、参数预测任务以及对酶工程和系统建模的用途。
  - 为什么读：横向比较 kcat、Km 等参数的学习问题，建立简单且可检查的基线。
  - 阅读时注意：相近序列和相同底物如何分到训练与测试，会显著影响对泛化能力的解释。

- **DLKcat** — [Deep learning-based kcat prediction enables improved enzyme-constrained model reconstruction](https://doi.org/10.1038/s41929-022-00798-z)。Nature Catalysis, 2022。
  DLKcat 从酶蛋白序列和底物结构预测催化周转数 kcat，并把预测参数接入酶约束模型的构建。它连接了酶级别的监督学习与系统级代谢表型预测，展示参数预测如何改变下游模型的用途。
  - 为什么读：从序列和底物出发，追踪 AI 预测误差如何传到整个代谢网络。
  - 阅读时注意：训练中的体外动力学值稀疏且有噪声；预测值不能直接等同于细胞内的实际周转数。

- **GECKO** — [Improving the phenotype predictions of a yeast genome-scale metabolic model by incorporating enzymatic constraints](https://doi.org/10.15252/msb.20167411)。Molecular systems biology, 2017。
  GECKO 把酶加入代谢反应约束，使每条通量受酶丰度和催化周转数的乘积限制。论文在酵母中比较不同碳源、胁迫和通路过表达，并展示如何把定量蛋白组接入模型，缩小可行通量范围。
  - 为什么读：理解 GEM 如何变成酶约束 GEM，以及蛋白组和动力学参数各自提供什么信息。
  - 阅读时注意：对酶丰度、动力学参数和酶容量的设置，会影响最后得到的通量范围。

- **新收录** — [Going beyond labels: Semi-supervised learning for enzyme kinetic parameter prediction](https://doi.org/10.64898/2026.10.15.759462)。预印本, 2026。
  预印本提出用正则化半监督学习改进 kcat 预测：不给无标签样本打伪标签，而是把缺少 kcat、但有其他动力学参数记录的酶-底物对当作无标签数据，与有标签数据一起参与任务训练。以按 40% 序列一致性聚类的 CataPro 数据集为基准，神经一致性正则与图拉普拉斯正则各在加入无标签记录后好于仅用有标签正则；收益需要充足有标签数据，在数千条无标签记录处饱和。以上内容依据摘要。
  - 为什么读：酶约束模型的瓶颈是 kcat 标注稀少且覆盖偏窄，这篇把不完整动力学记录视为可用信息，并给出特征空间密度而非近邻关系的判别，可作为构建酶参数训练集与划分基准时的思路参考。
  - 阅读时注意：目前只能依据摘要判断，缺少数据集划分细节、是否按序列簇或酶家族留出的明确说明，以及增益在独立外部数据集上的幅度；页面未提供可核实的酶约束模型端表现，因此不能据此评估对预测通量的实际影响。

- **新收录** — [A Two-Stage ESM-Based Machine Learning Pipeline for Robust Hierarchically Evaluated Enzyme Function Prediction.](https://doi.org/10.34133/csbj.0246)。Computational and structural biotechnology journal, 2026。
  作者构建 ESM-ECForest 两段式流程：先用 ESM-2 蛋白语言模型产生固定长度嵌入，再用随机森林在 UniProtKB/Swiss-Prot 2026_01 构建的数据上先区分酶与非酶，随后对判定为酶的蛋白做 EC 层次多标签预测。在两万五千余条序列的外部基准上，加权 F1 从 EC 一级 0.94 降至四级 0.90；消融显示若用真实酶状态替代预测门控，四级加权 F1 从 0.902 升到 0.921，去掉门控则降至 0.863，说明误差主要来自门控而非 EC 分类本身。
  - 为什么读：酶注释是 GEM 反应与基因映射的上游入口，错误注释会直接变成网络里的假反应。这篇把评分按 EC 层级拆开，并明确误差来自门控而不是分类，对决定是否值得把语言模型注释接进重建流程、以及在哪一层补人工核查，有直接的判断价值。
  - 阅读时注意：只用 UniProtKB/Swiss-Prot 构建训练与验证集，评估被限制在训练中出现的分类与 EC 标签空间；未报告在未参与训练的微生物基因组或宏基因组上的表现，也未给出注释错误传播到 GEM 的定量影响。

- **新收录** — [Harnessing artificial intelligence to understand enzyme catalysis and discover new enzymes.](https://doi.org/10.1016/j.sbi.2026.103422)。Current opinion in structural biology, 2026。
  该综述概述 AI 与机器学习在计算酶学中的四类作用：酶发现与功能注释、动力学参数预测、蛋白动力学与反应机理理解、以及蛋白别构的解码，并讨论其中尚未解决的技术挑战。文章面向的是模拟与设计而非具体数据集的基准比较。因 Europe PMC 全文接口两次返回 500、未能取得任何全文，本期仅依据摘要。
  - 为什么读：酶约束模型的可用性取决于 kcat 与动力学参数能否可靠预测。这篇给出该方向的分区框架，便于判断哪一类参数预测已可进入模型约束、哪一类仍停留在机理探索。
  - 阅读时注意：未取得全文，四类方向各自的代表工作、性能水平与失败模式均无法核实；作为观点性综述，它也不提供可比的定量结论，不能用来支持“某类参数预测已足够准确”的说法。

- **新收录** — [kinGEMs: A robust and scalable framework for resource-constraint models through stochastic tuning of deep learning-predicted kinetic parameters.](https://doi.org/10.1371/journal.pcbi.1014881)。PLoS computational biology, 2026。
  作者提出 CPI-Pred 与 kinGEMs 组合框架：前者从序列与化合物嵌入预测 kcat 并给出不确定性，后者把这些参数按不同约束强度接入酶约束 GEM，再用模拟退火在模型层面回调动力学参数。以 FVA 衡量精度时，中位通量变异性从基线 GEM 的 4.7 单调降至 0.05，约 94 倍收缩，且调参后生物量通量得以恢复；与实测 13C MFA 通量范围比较显示约束后区间更贴近实验值。跨 15 个条件与 4 种 kcat 来源，预测酶丰度与实测蛋白组的 Pearson r 仅 0.27 至 0.46。流程已批量生成 93 个 BiGG 模型的酶约束版本。
  - 为什么读：它把评测从“kcat 预测相关性”换成两个模型层面的轴：解空间收缩多少（精度）与是否更贴近实测通量和蛋白组（准确度），并用消融逐级展示约束强度与生物量代价的权衡。对判断酶约束模型能否用于非模式物种、以及如何诚实地报告其收益与代价，这是可直接借用的评测结构。
  - 阅读时注意：仅有 46% 的最高蛋白组相关性说明参数预测的分子层面误差仍然很大，模型层面的改善部分是靠模拟退火在系统层面补偿得到的；93 个模型只做了可行性等整体统计，没有逐一独立验证，且未能处理基因 ID 无法映射的模型，因此批量生成不等于批量可信。所有验证都是与已发表数据比较，没有新做的同位素实验。

- **新收录** — [ENCORE: An End-to-End Pipeline to Reconstruct Enzyme-Constrained Metabolic Models for Microbial Communities and Identify Reporter Metabolites from Metagenomes.](https://doi.org/10.34133/csbj.0276)。Computational and structural biotechnology journal, 2026。
  作者提出 ENCORE 流程：直接从鸟枪法宏基因组序列重建物种分辨的酶约束群落模型，依据潜在互养关系构建群落级微生物与代谢物交互网络，再结合丰度谱与强制交换反应识别报告代谢物。流程在两批土耳其帕金森病队列上评估：先用 23 名轻中度患者接受 84 天复方代谢激活剂干预前后的粪便宏基因组，ENCORE 把干预主成分 L-丝氨酸识别为报告代谢物，且模型与临床血液代谢组匹配的代谢物对中有 45% 变化方向一致；再用于 26 名轻度与 18 名中度患者组成的更大队列考察疾病进展，识别出的报告代谢物在多个通路显著富集，以碳代谢相关通路为主。
  - 为什么读：它把酶约束重建的适用面从单菌推到群落，并且第一次给出可操作的端到端链路：宏基因组直接进流程、不需要外部提供分类与丰度，酶约束又让交换反应从宽泛利用转向酶效率更高的资源分配。对构建群落级虚拟代谢、以及用丰度与交换作为约束来源时的取舍，有直接的流程参考价值。
  - 阅读时注意：关键结论只有 45% 的匹配代谢物对方向一致，即超过一半不一致，作者也自述后续仍需对实测代谢物谱做验证；没有通量实测，报告代谢物是模型推断而非实测通量；两批队列规模小（23 人与 44 人），且 L-丝氨酸本身就是干预药物的主要成分，把它识别为报告代谢物存在循环论证风险。

- **新收录** — [Predicting Light-Dependent Gene Fitness from Enzyme-Constrained Flux Landscapes and Genome-Wide CRISPRi in the Cyanobacterium Synechocystis PCC 6803.](https://doi.org/10.1093/plphys/kiag824)。Plant physiology, 2026。
  作者在蓝细菌 Synechocystis PCC 6803 中提出 FluxStack，把静态代谢网络转成动态的酶约束通量景观，并针对光依赖的 CRISPRi 适应度任务引入 light-aware kdFBA：以降低目标基因相关反应的催化能力来表征分级抑制，并对低光与高光分别施加约束，而不是直接关闭反应。把空间通量变化整合进多视图表示后，FluxStack 在无需依赖简单生长比的情况下优于标准 FBA 的二元敲除必需性预测；四分类 CRISPRi 任务经严格嵌套五折交叉验证达到准确率 0.966、宏 F1 0.960。因 OUP 页面两次返回 403，本期只依据摘要。
  - 为什么读：光合生物的光保护蛋白投入会压缩其余通路的酶容量，这正是普通 FBA 失效而酶约束有意义的地方；用分级抑制而非完全敲除来对应 CRISPRi 的实际效应，也是把实验设计与模型假设对齐的好例子。嵌套交叉验证的防泄漏做法值得借鉴；但具体特征构造与标签定义需核实后才能采信。
  - 阅读时注意：未取得全文，多视图表示具体包含哪些特征、四分类标签如何界定、以及训练中是否已用过 CRISPRi 数据本身都无法核实；此外该评估是模型内交叉验证，没有独立的实验复测或通量测量，准确率高可能部分来自同一数据集的内部规律。

## 机器学习与机制融合

- **组学到通量的监督学习** — [Predicting metabolic fluxes from omics data via machine learning: Moving from knowledge-driven towards data-driven approaches](https://doi.org/10.1016/j.csbj.2023.10.002)。Computational and structural biotechnology journal, 2023。
  论文用大肠杆菌转录组、蛋白组和通量数据训练监督学习模型，比较内部与外部通量预测和简约 FBA 的表现。它提供一个直接切入点：先比较数据驱动映射与经典约束优化，再讨论两者如何结合。
  - 为什么读：建立组学到通量的简单基线，弄清训练标签和目标条件。
  - 阅读时注意：数据规模、条件划分和可用输入决定外推能力；目前没有核实 ML2Flux 是正式方法名。

- **神经网络与机制模型融合** — [A neural-mechanistic hybrid approach improving the predictive power of genome-scale metabolic models](https://doi.org/10.1038/s41467-023-40380-0)。Nature communications, 2023。
  作者让神经网络与约束代谢模型共同预测微生物表型，在不同培养基和基因敲除条件下评估大肠杆菌及恶臭假单胞菌。该路线尝试用数据学习补充不充分的机制输入，同时保留反应网络的机制约束。
  - 为什么读：学习神经网络究竟补了哪个未知量，以及机制约束如何进入训练和预测。
  - 阅读时注意：模型仍需要训练表型；跨物种或超出培养条件的泛化，必须分别验证。

- **新收录** — [Uncertainty-aware integration of deuterium metabolic imaging with genome-scale metabolic modeling reveals diet-associated feasible-space remodeling in mouse skeletal muscle](https://arxiv.org/abs/2610.15175v1)。arXiv, 2026。
  预印本建立一条不确定性感知流程，把动态氘代谢成像数据以软通量约束接入基因组尺度代谢模型。对对照与高脂饮食小鼠的腓肠肌、比目鱼肌与胫骨前肌采集 [6,6'-2H2] 葡萄糖注射后的动态谱，用层级四态动力学模型估计标记参数。因葡萄糖标记比乳酸和谷氨酸/谷氨酰胺信号可靠，只用两个量做锚点：葡萄糖处理映射到己糖激酶通量，葡萄糖来源的氧化进入映射到丙酮酸脱氢酶通量。以上内容依据摘要。
  - 为什么读：它示范了一种把有噪声的在体示踪信号以区间形式而非点估计接入 GEM 的做法，并明确指出哪些信号不可靠就排除，对判断可行性通量区间与实测通量之间的边界、以及如何报告通量变异分析结果有直接参考。
  - 阅读时注意：仅有摘要，未核实可行性区间相对数据驱动的具体稳健性、重采样策略与是否用独立示踪数据交叉验证；因此文中各亚系统可行性改变的幅度与高脂饮食差异的可信度目前无法确认，只能作为待核对的线索。

- **新收录** — [Investigation of iModulons in Clostridium thermocellum to characterize condition-specific changes in co-regulated genes](https://doi.org/10.21203/rs.3.rs-11542608/v1)。预印本, 2026。
  预印本对 223 个 RNA-seq 样本（来自 10 项独立研究）做独立成分分析，为热纤梭菌解析出 67 个 iModulon，解释 80.4% 的转录组方差。作者把这些模块活性与乙醇产量做回归，用留一交叉验证与 AIC 筛选，发现硫酸盐同化模块是较强预测因子（单因子留一 R²=0.48，双因子模型 0.51，仅硫酸盐模块显著），随后在该菌的基因组尺度模型上用 FBA 模拟基因敲除与稀释率约束，提出硫酸盐同化与乙醇生产通过胞内氧化还原平衡耦合的机制与工程靶点。
  - 为什么读：它展示了顶向下调控推断与 GEM 结合的一条具体路径：先用无监督分解从公开转录组里得到模块，再用 FBA 把模块活性翻译成通量与氧化还原解释。对如何让转录组真正进入模型（而不是直接把表达量当通量）、以及如何用交叉验证而非样本内拟合来筛选调控因子，有直接示范作用。
  - 阅读时注意：调控与产量的耦合完全建立在关联性和模拟之上：留一交叉验证 R² 约 0.51 意味着仍有近一半方差未解释，且作者自述第二模块并未显著；FBA 提出的氧化还原耦合与工程靶点尚无突变体或发酵验证。因此该机制目前只是待检验的假设，不能当作已验证的调控关系引用。

- **新收录** — [HyperGenie: A method for predicting enzymatic gene essentiality using hypergraph neural networks and genome-scale metabolic models](https://doi.org/10.64898/2026.11.15.766798)。预印本, 2026。
  预印本提出 HyperGenie：把基因组尺度代谢模型表示为有向超图，代谢物为节点、反应为超边，直接在野生型通量特征上预测酶的基因必需性，从而不需要敲除后最大生长的目标函数假设。在葡萄糖好氧条件下，较依赖目标函数的方法 PR-AUC 提升约 13%，与计算代价高昂的通量采样基线相当；仅用 20% 到 40% 训练数据仍保持 90% 以上 PR-AUC；对比同特征的多层感知机，超图结构在葡萄糖带来 2% 以上、六种替代碳源 4% 以上的准确率增益，并可在葡萄糖上训练后零样本预测替代碳源的获得性必需。作者据此锁定与文献冲突的位点，生长曲线证实三大位点在不补充极限培养基中完全停止生长，并用 PCR 复核了两个敲除。
  - 为什么读：它把 AI 模型的价值放在两处：一是表示，用超边天然承载多反应物多产物的化学计量，避免质量流图把反应拆成成对交互造成的失真；二是策展，把预测与文献的冲突当作数据错误的信号去驱动实验。对判断模型分数提升之外什么才是有信息量的结果，以及参考重建的标注质量如何影响 AI 评测，都有直接参考价值。
  - 阅读时注意：验证靶点只有三个位点，且只做了生长曲线与 PCR 的敲除确认，没有测代谢物、没有通量测量，因此它证明的是“模型找出了标注错误”，而不是“模型的机理推断正确”；零样本泛化只对获得性必需有效，缺失性必需仍然困难；预印本尚未同行评议，iML1515 三处错标是否会被上游采纳还需看后续更新。

## 单细胞与空间代谢

- **SCOOTI** — [Inferring metabolic objectives and trade-offs in single cells during embryogenesis](https://doi.org/10.1016/j.cels.2024.12.005)。Cell systems, 2025。
  SCOOTI 结合组学、代谢建模和机器学习，推断单细胞所优先满足的代谢目标及其取舍。作者在胚胎发育、细胞周期和静息状态中分析目标变化，并用 CRISPR 筛选中的必需基因等结果验证推断。
  - 为什么读：从固定最大化生物量，转向研究不同细胞实际优先满足什么代谢需求。
  - 阅读时注意：推断目标依赖模型和候选目标集合，独立功能测量仍决定其生物学解释。

- **METAFlux** — [Characterizing cancer metabolism from bulk and single-cell RNA-seq data using METAFlux](https://doi.org/10.1038/s41467-023-40457-w)。Nature communications, 2023。
  METAFlux 使用整体和单细胞 RNA 数据刻画肿瘤代谢，把基因表达与约束代谢建模连接起来。它与 scFEA、Compass 提供互补入口，适合比较网络定义、细胞间差异和下游验证如何影响结论。
  - 为什么读：用同一生物学问题比较不同 RNA 到代谢推断方法。
  - 阅读时注意：转录水平到反应活性的映射含有假设，不能仅凭几种方法结果一致就确定真实通量。

- **scFEA** — [A graph neural network model to estimate cell-wise metabolic flux using single-cell RNA-seq data](https://doi.org/10.1101/gr.271205.120)。Genome research, 2021。
  scFEA 把代谢网络表示为因子图，用图神经网络和通量平衡约束从单细胞 RNA 推断细胞级代谢通量。作者还生成配对代谢组与 RNA 数据，比较氧气和遗传扰动下的预测变化及代谢物变化。
  - 为什么读：理解从 RNA 推断代谢状态的完整假设链，以及细胞异质性如何进入模型。
  - 阅读时注意：验证中的代谢物丰度变化与通量直接测量不同，RNA 推断结果需要保留这一差别。

- **Compass** — [Metabolic modeling of single Th17 cells reveals regulators of autoimmunity](https://doi.org/10.1016/j.cell.2021.05.045)。Cell, 2021。
  Compass 结合单细胞 RNA 和代谢网络分析 Th17 细胞的代谢状态，提出与致病潜力有关的多胺代谢假设。作者通过代谢实验、化学与遗传扰动及体内研究检验候选，展示计算代谢分析如何引导生物学实验。
  - 为什么读：观察从转录组推断、候选通路选择到功能实验的具体研究过程。
  - 阅读时注意：计算得分描述网络支持的代谢状态，不能直接当作每个细胞实测的绝对通量。

- **新收录** — [FluxSprout: Single-cell metabolic modeling of vascular sprouting in zebrafish](https://doi.org/10.64898/2026.10.24.761567)。预印本, 2026。
  预印本提出 FluxSprout 框架，把 10,090 个质控后的单细胞转录组数据与 Zebrafish-GEM 结合，为 14 种内皮与造血状态重建网络集合，并设四道审计：化学计量审计、环路审计、细胞周期对照测试与集合特异性筛选。结果指出四个被误注为氧化磷酸化的焦磷酸酶反应，只要交换通量不受限就会造成虚假通路必需性；19.5% 的反应可携带热力学不可行环路通量，而常规筛选的全部候选都在其中；在 825 个基因与四种网络提取设置下，没有一个候选被多于一个设置同时选中。以上内容依据摘要。
  - 为什么读：它把网络注释不确定性、热力学可行性和集合特异性当作与通量预测同等重要的评价对象，并用具体数字说明常规单细胞代谢筛选有多容易被重建假象带走。对设计单细胞代谢推断的评价协议、以及判断某个候选靶点是否稳健，是可直接套用的检查清单。
  - 阅读时注意：作者自认数据来自单一 pooled clutch 且需实验验证；更关键的是目前只读到摘要，四道审计的具体实现、细胞周期对照如何定义、以及转录组如何进入通量约束均未核实，无法判断这些折扣比例在其他组织或模型上是否同样成立。

- **新收录** — [M-SCAN: Multi-Scale Constrained Analysis of Metabolic Networks for Genome-Scale Flux Inference in Pan-Cancer Cohorts.](https://doi.org/10.1093/gigascience/giag104)。GigaScience, 2026。
  作者提出 M-SCAN，一个可在异质癌症队列中逐样本推断基因组尺度通量的可复现流程：保留 Human1 作为共享反应骨架，通过 RNA 表达量、有害突变效应、预测的 kcat、可逆反应的方向性处理以及组织特异的营养约束引入样本特异性。作者用 11 个癌细胞系的实测交换通量做基准，并与一个含胞内通量的独立 13C-MFA 数据集比较，预测与实测交换通量显著相关，Spearman ρ=0.704。因 OUP 页面两次返回 403，本期只依据摘要，其余指标与结果无法核实。
  - 为什么读：它以 13C-MFA 的胞内通量作为独立验证集，而不只是比对交换通量，这正好回应 von den Bogaard 等人指出的“胞外拟合不等于胞内可信”问题。若能核实其胞内通量的一致性指标，将是队列尺度通量推断的直接参照；但在拿到全文前不宜采信具体数值。
  - 阅读时注意：未取得全文，13C-MFA 验证的胞内通量一致性到底有多大、涉及的样本数与通量条目数、以及 kcat 与突变效应引入的方式都无法核实；摘要只报告交换通量相关性，没有给出独立胞内通量的检验结果，因此其核心卖点目前无法确认。

## 实验数据与模型验证

- **MEMOTE** — [MEMOTE for standardized genome-scale metabolic model testing](https://doi.org/10.1038/s41587-020-0446-y)。Nature biotechnology, 2020。
  MEMOTE 为基因组尺度代谢模型建立标准化测试，检查注释、化学计量一致性等模型质量问题。它把模型重建后的技术验证变成可以重复执行和比较的流程，适合所有新模型或自动重建项目作为基础检查。
  - 为什么读：在比较预测性能前，先检查模型本身是否满足基本结构与一致性要求。
  - 阅读时注意：结构和注释测试通过，不等同于生长、扰动或通量预测已得到实验验证。

- **新收录** — [An experimentally validated manually curated genome-scale metabolic model of Enterococcus faecium TX0016 reproduces high-throughput phenotyping data](https://europepmc.org/article/PMC/PMC13691439)。Frontiers in microbiology, 2026。
  作者基于心内膜炎患者分离株 TX0016 的手工重建得到 iDR478，用 COBRApy 0.25 与 glpk 做 FBA，依 BiGG 与粪肠球菌模板模型设定可逆性边界并用间隙填充补全网络，再进行表型验证。以 0.078 h⁻¹ 生长阈值判定，模型对 Biolog 判定可利用的 46 种碳源预测出 40 种，准确率 86.9%，其中 6 种为假阴性；氨基酸缺失实验的必需性判定与实验完全一致；但基因必需性只有 MCC 0.27、灵敏度 0.39，作者归因于表达调控与表型端点差异。
  - 为什么读：这是少见的把手工重建、高通量表型验证和诚实错误分解写在一起的案例。对判断一个同物种模型能否用于营养控制、培养基设计与基因必需性筛选，它给出了可比较的基准线，也明确示范了不同验证端点之间的差距如何改变结论。
  - 阅读时注意：验证集中在单一菌株与批量表型芯片，未使用同位素示踪或实测通量；基因必需性 MCC 0.27 意味着直接用该模型做必需基因或药物靶点筛选会产生大量假阳性和假阴性，报告中未给出在给定假阳性率下可容许的使用边界。

- **新收录** — [An integrated identifiability and metabolic flux analysis workflow for reducing and repairing dynamic CHO metabolic models](https://doi.org/10.64898/2026.10.26.761781)。预印本, 2026。
  预印本给出整合式工作流：以 Fisher 信息矩阵做可辨识性诊断、传播不确定性，并结合代谢通量分析，用于削减并修复 CHO 灌流培养的动力学约束动态 FBA 模型。作者用 Control 培养基数据把模型从 48 个动力学参数削减到 43 个，仍能拟合 23 种胞外物质；模型可预测添加氨基酸的 Medium C 中的活细胞密度与抗体滴度，却未捕捉到谷氨酸代谢逆转与乳酸升高，79% 的实验点落在 95% 参数传播区间之外，作者据此把失败归因于结构缺失而非参数不确定性。以上依据摘要。
  - 为什么读：它示范了一种常被忽略的判断：模型预测失败时，先用区间覆盖率区分结构错误与参数不确定性，再决定是补参数还是改网络。对动态通量模型与发酵过程数字孪生的可迁移性评估，这个顺序比直接重拟合更有用。
  - 阅读时注意：只读到摘要，Fisher 信息矩阵的具体构造、不确定性传播的假设（尤其参数相关性与分布）以及 MFA 如何估计那两个速率常数均未核实；模型仍限于单一细胞系与两种培养基，作者自述失败项尚未完全修复，因此不能据此认为该修复流程已解决结构误差问题。

- **新收录** — [Computational tools for biomarker identification in inborn errors of metabolism: A rapid systematic review.](https://doi.org/10.1016/j.ymgme.2026.110316)。Molecular genetics and metabolism, 2026。
  这是一篇按 PRISMA 2020 执行的快速系统综述，检索 PubMed 与 EMBASE 近十年文献，从 955 条记录中筛出 13 项研究，评述先天性代谢缺陷中用于生物标志物发现的计算工具，分为机器学习与 AI、基因组尺度与约束模型、系统生物学与网络建模、定量系统药理学四类。作者认为计算工具与常规方法结合可提高机制可解释性。因 Europe PMC 全文接口不可用且未取得全文，本期仅依据摘要。
  - 为什么读：它给出一个稀有的量化信号：十年检索仅 13 项合格研究，说明约束模型与机器学习在罕见代谢病这一最需要虚拟代谢的场景里证据仍然稀薄。对判断该方向是方法缺口还是数据缺口有价值。
  - 阅读时注意：未取得全文，13 项研究各自的模型类型、验证方式与偏倚评估无法核实，作者对“结合可提高可解释性”的结论也没有在摘要中给出量化依据；此外检索限于 PubMed 与 EMBASE，可能遗漏工程与预印本文献。

## 历期周报

- [2026-11-29](weekly/2026-11-29.md)
- [2026-11-22](weekly/2026-11-22.md)
- [2026-11-15](weekly/2026-11-15.md)
- [2026-11-08](weekly/2026-11-08.md)
- [2026-11-01](weekly/2026-11-01.md)
- [2026-10-23](weekly/2026-10-23.md)

## 数据与维护

- `data/papers.json`：文献库及中英文导读。
- `data/weeks/`：每期候选、检索来源和编辑选择的快照。
- `scripts/radar.py`：采集、校验、重建与推送。
- `prompts/weekly.zh-CN.md`：DeepSeek Harness 每周任务指令。

参考文献的标题、期刊和日期优先核对 DOI 注册信息与 Europe PMC。每篇记录核查日期及证据层级。欢迎提交更正。
