# Rebuttal 写作经验总结

**先用一句话回答审稿人的问题，再给出可以核实的证据。** 问设置，一两句就够。问哪种解释成立，要说清比较了什么、结果如何、还不能判断什么。

这份指南源于 DeepShop 的会议回复写作复盘，也参考了 MACPO 的会议答复和 SACD 的期刊返修信。流程、模板和六类问题都在这一页。展开三角标记可以查看英文模板或详细案例。

| 现在要做什么 | 从这里开始 |
| --- | --- |
| 刚收到评审 | [准备材料](#一先确定这一轮交付什么) · [拆解原评](#二拆解原评并选择回应方式) · [判断何时承认或澄清](#什么时候承认什么时候澄清) |
| 正在写回复 | [逐位回复](#逐位回复) · [总回复](#总回复) · [期刊返修](#期刊返修) |
| 拿不准证据 | [按原问查六类问题](#根据原问选择证据) · [核对数字和结论](#五核实数字和结论) |
| 已有初稿 | [改写英文](#六让英文回复易读) · [删句四问](#七逐句删减并检查常见错误) · [模拟审稿](#八请一位读者模拟审稿人) · [提交检查](#九核对分稿和提交版本) |

## 一、先确定这一轮交付什么

先看本轮通知或决定信，记下截止时间、回复框、篇幅、匿名要求，以及能否补实验、放链接、上传附件或改论文。再决定哪些内容放在哪里。

| 本轮场景 | 起草和提交顺序 |
| --- | --- |
| 会议只有一个回复框 | 先按人逐题写。合稿时标清审稿人与问题编号，共同问题集中答一次，再补各自的子问。 |
| 会议只有逐位回复框 | 每份独立答清。相同证据可复用，读者在自己的回复里就能看到关键数字。 |
| 会议另有总回复框 | 先完成逐位回复，最后提炼共同关切、主要行动和影响结论的更正。 |
| 期刊返修 | 按决定信核对修改要求。写修订概况，单列编辑的独立要求，再逐位答复并定位实际改动。 |

**起草前准备三类材料。** 本轮原评和投稿版用来定位争议，逐题结果、日志和数据构造记录用来核对事实，一两份同类回复用来参考写法。

| 顺序 | 这一遍做什么 | 做完后手里有什么 |
| --- | --- | --- |
| 1 | 分开摘录审稿人认可的点和质疑，拆出每个子问 | 原意见与证据底稿，每个子问占一行 |
| 2 | 查原表和日志，给每行写一句回答，标明还缺什么 | 每项判断对应的证据或缺口 |
| 3 | 按原问顺序起草，必要时再合成总回复 | 各位审稿人能独立读懂的回复 |
| 4 | 对照样稿统一标题、数字和语气，删去答非所问的句子 | 交给独立读者的初稿 |
| 5 | 模拟追问，核对各稿和论文，再检查实际提交版本 | 已核验的提交稿 |

<details>
<summary>复制作者自用的证据底稿</summary>

一条实质问题占一行。同一原评含多个子问，可分行指向同一节。涉及数字时，记下数据版本、来源和统计单位。同一项结果被多人追问时，先共用一份证据，再分别起草。

| 原评位置与原话 | 要判断什么 | 一句话回答 | 证据来源与状态 | 还缺什么 | 回复与改稿位置 |
| --- | --- | --- | --- | --- | --- |
| [R1 W2 / Q1 原句] | [增益是否来自指定模块] | [已确认的范围] | [投稿表或日志及版本] | [还缺哪组对照] | [分稿第几条，拟改或已改位置] |
| [编辑原句] | [表格是否适用] | [为何应填 N/A] | [方法步骤和原表] | [新旧表号] | [编辑答复和修订表注] |

底稿只供作者核查。提交时移除内部备注、文件路径和占位文字。

</details>

## 二、拆解原评并选择回应方式

### 从一句质疑写出一条回复

下面用购物任务评测演示如何逐条作答。假设 A 在共同子集上领先 B。英文中的方括号需要用核实后的内容替换。

> One baseline was evaluated on only a subset of the tasks. How was the subset selected? Does the ranking hold on the full benchmark?

原评指出一个事实，又问了两件事。先查哪些任务分配给了各方法，再查选题规则和分数。**如果只解释计算预算有限，选题方式和全量排名就都没答到。**

| 原评中的问题 | 先查什么 | 从哪里开始写 |
| --- | --- | --- |
| 子集怎么选的？ | 任务清单、纳入规则、是否看过成绩才选题 | 交代选法、规模，以及两种方法是否用同一批任务。 |
| 全量排名是否保持？ | 所有方法的逐题结果、缺失项和计分规则 | 有全量结果就先答排名变没变。缺全量结果就说明当前能比较的范围。 |

**如果已补齐全量评测**，在第二问首句保留实际结果。若排名改变，连同原结论一起更正。

> **1. Task selection and full-benchmark results**
>
> **(a) Task selection.** We selected [n] of [N] tasks using [selection rule] [before / after] inspecting the scores. Both methods were evaluated on these tasks. We handled timeouts and failures using [scoring rule]. On this subset, [A] ranked above [B].
>
> **(b) Full-benchmark results.** **On the full benchmark, [A still ranked above B / B overtook A / the methods tied].** We evaluated [baseline] on the remaining tasks under the same protocol. Across all [N] tasks, [A] achieved [x]% success and [B] achieved [y]%.

**如果只完成了共同子集的比较**，保留 (a)，把 (b) 换成下面这段。若缺失集中在某类任务上，还要说明哪些任务没有覆盖。

> **(b) Coverage.** We have not evaluated [baseline] on the remaining [N − n] tasks. On the [n] tasks assigned to both methods, [A] achieved [x]% success and [B] achieved [y]%. We cannot determine the full-benchmark ranking from this comparison.

### 什么时候承认，什么时候澄清

把对方指出的事实、由此作出的推断和建议的改法分开判断。**承认可核实的事实，按影响范围调整结论。** 把篇幅留给影响核心结论的质疑。简单的设置问题直接答清，审稿人的评分高低不应改变事实陈述。

| 查证后的情况 | 回应方式 | 可用的英文开头 |
| --- | --- | --- |
| 数值或方法说明确实有错 | 先更正，说明原因、受影响的比较和排名 | “The original table used [wrong denominator]. With [correct denominator], the result is [value].” |
| 原文让人误读了设置 | 直接交代谁在何时看到什么，指出原文位置 | “During evaluation, the model receives [input]. Section [X] describes this step.” |
| 事实成立，推论还缺证据 | 说明能确认的部分和仍缺的对照 | “Both systems had the same token budget, but their encoders differed. We cannot attribute the gain to reranking alone.” |
| 限制确实存在 | 交代设计取舍、实际缓解措施和剩余限制 | “We fixed [condition] to measure [effect]. This leaves [setting] untested.” |
| 审稿人建议扩大任务范围 | 先答有没有测过，再说明当前任务能回答什么 | “We have not tested [setting]. Our evaluation covers [scope].” |

例如，已知两种方法只在共同子集上比较，写 “The comparison covers only the shared subset.” 就说明了限制。若两种方法原来用的任务集合不同，还得写清差异并重新对齐。泛称 “Our comparison was unfair.” 会让读者猜究竟哪里出了问题。

## 三、写逐位回复、总回复和期刊回复信

### 逐位回复

开头简短感谢对方具体认可的贡献或提出的建议。按原顺序保留问题，检查 *Weaknesses* 和 *Comments* 里有没有独立质疑。同一位审稿人反复提出的问题可合并，子问逐一对应。内部的 W/Q 映射留在底稿。

- **一句能答清的设置。** “The model selects the answer directly. Human annotators only evaluate its output.” 事实和角色讲清楚即可。
- **有新增分析的质疑。** 直接说做了什么。“We recomputed both scores on the same set of tasks.” 随后给出结果及含义。
- **包含几个子问的原评。** 用编号和主题短语作标题，再用 **(a)**、**(b)** 对应各子问。决定改稿时，结尾写清改什么、加在哪里。

<details>
<summary>复制会议逐位回复模板，含简答、复合问题和第二轮追问</summary>

如系统已有原问且限字，可只留编号和必要引文。使用前删去不适用的段落，替换所有方括号。

```markdown
**Reviewer [ID]**

- **Q1.** [Original question]
- **Q2.** [Original comment with both subquestions]

**Response**

Thank you for [specific suggestion or observation].

**1. [Short topic]**

[Direct answer.] [Evidence or location in the submitted paper.]

**2. [Short topic]**

To address this concern, we [specific action taken].

**(a) [First subtopic].** [Answer and supporting evidence.]

**(b) [Second subtopic].** We held [conditions] fixed and varied [factor].

| Condition | [Metric and unit] |
| --- | ---: |
| [Method] | [Verified result] |
| [Control] | [Verified result] |

**[What this comparison establishes under these conditions.]**
[What remains unresolved, if relevant.]

We will add [specific change] to Section [X] of the revised paper.
```

第二轮只回答新增加的限定条件。例如 [MACPO 的追问](https://github.com/youganglyu/paper_rebuttal/blob/main/参考rebuttal/ICLR_MACPO_rebuttal.md?plain=1#L62-L88)指定了使用 best-of-k 采样的教师。作者把这些教师和受其监督的学生逐轮配对，还单独说明了更新教师的采样开销。

```markdown
**Reviewer [ID] · Follow-up**

> [The narrower question]

Thank you for clarifying. Under [specified condition], [direct answer].
[Give the relevant result, or state what has not been tested.]
```

</details>

### 总回复

有独立入口时，参考 [MACPO 的开头](https://github.com/youganglyu/paper_rebuttal/blob/main/参考rebuttal/ICLR_MACPO_rebuttal.md?plain=1#L1-L21)，最后写 Overall。

1. **贡献。** 用两三句说明问题、本文做法和主要发现。基准论文可以说清能区分哪些能力、现有方法还有什么局限。
2. **认可点。** 用 *The + 名词短语* 概括原评明确肯定的方面，标注实际认可者。只肯定了动机，就把署名留在动机那一句。
3. **共同关切。** 逐项核对多位审稿人反复提出的问题。用 *We + 过去式* 概括实际动作和目的。具体表格留在分稿，影响主要结论的变化在总回复里点明。

<details>
<summary>复制会议总回复模板</summary>

原评没有共同认可点时省去相应清单。只有每位审稿人都明确认可同一点时，才署 *All Reviewers*。只做了澄清，就只写澄清。没有后续分稿时删去末句。

```markdown
**Overall response**

We thank all reviewers for their feedback.

[State the problem.] [Explain how the paper addresses it.]
[Summarize the main finding within the tested scope.]

**Aspects highlighted by the reviewers**

- The [contribution] [specific assessment]. (Reviewer [ID])
- The [evaluation] [shared assessment]. (Reviewers [IDs])

**How we addressed the main concerns**

- We clarified [setting] to explain [point].
- We reanalyzed [existing results] to check [concern].
- We compared [method] with [control] to test [explanation].

[State any correction that affects the main conclusion.]

We address each reviewer’s questions below.
```

</details>

### 期刊返修

修订概况告诉编辑本轮改了什么。对编辑的具体要求，给出结论和位置。对提出质疑的审稿人，再交代设置、依据和修改内容。表格改号时同时写旧号和新号。

[SACD 的表格更正](https://github.com/youganglyu/paper_rebuttal/blob/main/参考rebuttal/TOIS_major_rebuttal_SACD/main.tex#L343-L347)只用一段就交代清楚了。Self-Help 没有相应判断步骤，原表 6 的六个 0 在新表 9 改为 N/A，表注和第 5.6 节也同步修改。多处改动可像[这条复合回复](https://github.com/youganglyu/paper_rebuttal/blob/main/参考rebuttal/TOIS_major_rebuttal_SACD/main.tex#L240-L292)一样集中列出位置。[SACD 部分数据为模拟示例](https://github.com/youganglyu/paper_rebuttal/blob/main/参考rebuttal/README.md#sacd-数据说明)。

<details>
<summary>复制期刊返修回复信模板，含编辑答复和修改定位</summary>

称谓沿用决定信。只列实际提交的附件和标注方式。编辑仅转发审稿意见时可略去编辑答复。纯澄清指向已有证据，资源问题给出核实过的入口或发布状态。

```markdown
Dear [recipient],

Thank you for the opportunity to revise “[title]” ([manuscript ID]).
[Identify the submitted files and how changes are marked, if requested.]

## Overview of the revision

- We clarified [specific claim] in [location].
- We added [comparison] to examine [question].

## Response to the [editor’s title]

> [Editor’s comment, including all requests]

[Answer each request and identify the relevant change or evidence.]

## Response to Reviewer [ID]

### Comment [number]

> [Original comment with its qualifications]

**Response**

[Direct answer and evidence.]
[Address additional subquestions in their original order.]

**Summary of revision**

We revised [text, table or figure] in [location] to [purpose].
[Give any additional locations, including old and new table numbers.]
```

</details>

## 四、选择证据和补充实验

**先查投稿版，再用已有日志重算。** 缺少关键对照时，先问自己“如果结果反过来，论文哪句话要改？”优先安排会改变结论、且本轮允许补做的实验。若编辑明确要求某项实验，逐项交代完成情况。

### 同一个设计，三个不同的问题

[MACPO 的困惑度筛选案例](https://github.com/youganglyu/paper_rebuttal/blob/main/参考rebuttal/ICLR_MACPO_rebuttal.md?plain=1#L119-L145)中，审稿人要求解释筛选依据，还追问困惑度与回答质量的关系。下面三问需要不同的证据。

| 要判断什么 | 有用的证据 | 能写到哪一步 |
| --- | --- | --- |
| 为什么用困惑度筛选？ | 相关工作和设计动机 | 说明选择的依据。 |
| 筛选能改善下游表现吗？ | 把筛选换成随机抽样，比较各轮学生表现 | 样稿中第三轮平均分从 67.85 降到 64.50，支持筛选在该设置中有效。 |
| 困惑度能衡量单条回答的质量吗？ | 对同一批回答逐条计算困惑度，配对独立质量评价 | 下游消融无法给出这项相关性。没有配对评价时要直接说明。 |

这条证据在总回复里可以写 “We compared perplexity filtering with random sampling to test its effect on downstream performance.” 分稿再写结果，并回答尚未解决的质量问题。

### 根据原问选择证据

| 审稿人追问 | 优先检查 | 展开案例 |
| --- | --- | --- |
| 前人已做过，新增了什么？ | 哪个输入改变了哪项决策 | [创新性与相关工作](#创新性与相关工作) |
| 增益来自方法还是额外预算？ | 资源对齐后只改一个条件 | [实验完整度与对照公平性](#实验完整度与对照公平性) |
| 换种子、任务或领域还成立吗？ | 什么在变、什么固定、按什么单位配对 | [泛化、鲁棒性与统计证据](#泛化鲁棒性与统计证据) |
| 分数能说明答案更好吗？ | 同批样本的独立参照、标签来源 | [指标与数据可信度](#指标与数据可信度) |
| 每题花费多少，怎样复现？ | 计量单位、实际用量与运行配置 | [成本与可复现性](#成本与可复现性) |
| 这个结果能推出原文的结论吗？ | 适用范围、反例和未测条件 | [表述歧义与结论边界](#表述歧义与结论边界) |

### 创新性与相关工作

<details>
<summary>前人也用过这个思路。本文究竟多做了什么？</summary>

先读审稿人点名的工作，找到自己稿件中的贡献原句。用同一项任务说明前人能做到哪里，本文的差别又改变了哪一步决策。

| 审稿人指出 | 应当写清 |
| --- | --- |
| 这个机制已经有了 | 承认已有做法，准确引用。若原文声称首创，同步修改摘要、引言和结论。 |
| 只是组合两个模块 | A 的哪个输出改变了 B 的哪个动作，这个联系对任务有什么用？ |
| 有几项创新看不明白 | 先用一句话说明目标，再按原评顺序说明每一项已有做法和新增能力。 |
| 相邻领域也用了迭代 | 先说共同点，再比较两边每轮得到什么反馈、更新什么、何时停止。 |

**改写示例。** “We introduce a novel retrieval framework.” 没说具体差异。假设两种做法的区别确实是检索时点，可以写成下面两句。

> Prior work retrieves examples once for the entire input. We update the examples after each intermediate prediction so the next step can use evidence specific to that prediction.

如果对方还问“逐步更新是否有效”，就要在相同检索预算下比较更新和不更新的版本。先例只能解释设计动机。

**如何改准研究空白。** [SACD 的回复](https://github.com/youganglyu/paper_rebuttal/blob/main/参考rebuttal/TOIS_major_rebuttal_SACD/main.tex#L92-L99)承认已有多项去偏研究，转而说明单轮改写缺少哪一步检查，本文如何利用剩余偏差决定是否继续。这样即使删去“很少有人研究”，读者也知道为什么要做这项工作。

[按三项先例逐项作答](https://github.com/youganglyu/paper_rebuttal/blob/main/参考rebuttal/案例复盘/SwarmRSI.md?plain=1#L25-L31) · [与相邻领域的迭代方法比较](https://github.com/youganglyu/paper_rebuttal/blob/main/参考rebuttal/TOIS_major_rebuttal_SACD/main.tex#L369-L380)

</details>

### 实验完整度与对照公平性

<details>
<summary>基线是否吃亏？增益究竟来自哪个组件？</summary>

先把对方想看的两行结果写出来，再决定已有表格能不能用。

| 审稿人想比较 | 应当提供的对照 |
| --- | --- |
| 两套系统谁更好 | 在同一批任务和评测协议下直接比较。交代骨干、训练与搜索预算、选模规则、测试时可见的反馈。指出仍未对齐的条件。 |
| 收益来自经验内容还是更长的输入 | 同时报告无记忆、等长随机记忆和检索到的记忆。后两行回答内容选择的作用。 |
| 组件 A 和 B 能否单独生效 | 比较完整系统、只开 A、只开 B 和两者都关。若问交互作用，直接比较开启 B 前后 A 的增益。 |
| 相同预算下还有没有收益 | 按原问指定的资源约束比较，并报告实际用量。相同轮数上限不保证消耗相同的 token。 |

**一个容易混淆的例子。** 两个完整系统用了不同编码器。若另有固定编码器的内部消融，可以这样区分两个结论。

> The two systems used different encoders. Within our system, we held the encoder and candidate set fixed and compared retrieval with and without reranking. This isolates the reranker’s contribution within our system. We have not compared the two systems under a shared encoder.

[SwarmRSI 的三行消融](https://github.com/youganglyu/paper_rebuttal/blob/main/参考rebuttal/案例复盘/SwarmRSI.md?plain=1#L5-L23)来自投稿表 4。固定角色和搜索预算，完整系统达到已发表最佳结果的任务比例为 44.4%，关闭共享记录访问后为 36.7%，另一次关闭重组后为 37.8%。三行可以分别讨论两个组件的贡献。若追问同时移除两者的影响，还缺第四行。

[只覆盖部分任务时怎样答](#从一句质疑写出一条回复) · [等长随机记忆对照](https://github.com/youganglyu/paper_rebuttal/blob/main/参考rebuttal/案例复盘/EMNLP.md) · [成本与可复现性](#成本与可复现性)

</details>

### 泛化、鲁棒性与统计证据

<details>
<summary>换任务、种子或抽样方式后，原结论还成立吗？</summary>

先确认审稿人想改变哪一个条件。下表中不同的变化，需要不同的证据。

| 变化的条件 | 需要的证据 |
| --- | --- |
| 任务或领域 | 给出目标任务的选择依据、数据划分、是否再训练和同条件基线。若问迁移收益，在同一批目标任务上比较使用和不使用源任务经验。 |
| 随机种子 | 说明种子影响采样、训练还是搜索。种子少时列出各次结果，核对每个任务有没有跨过达标阈值。 |
| 样本组成 | 给出逐任务配对差异，检查少数任务是否主导结果。按实际抽样单位重抽样，保留组内相关性。 |
| 候选集合 | 区分从已有排序中删去候选、重新抽取候选后重跑模型。前者能检验删减对计分的影响，后者还能观察排序行为是否变化。 |
| 参数、标签或轮数 | 列出默认值和实测范围。说明噪声加在哪一步、哪些模块看得到。比较相邻轮次时使用同一批任务。 |
| 随机偶合 | 让随机对照有相同的观察单位和机会数。例如问一条搜索轨迹是否至少重用过一次经验，就要考虑轨迹长度。 |

**均值、排名和达标率可能给出不同答案。** 如果已经逐题核实，连续分数有变化而达标状态没变，可以这样写。

> We varied the search seed while keeping the tasks, model and time budget fixed. Individual scores varied across runs, but each task stayed on the same side of the threshold in all three runs.

若一部分任务出现反向结果，报告覆盖范围、差异和不确定性。某个子组的区间跨过零时，只说明该组证据仍不足。要声称不同场景的效果相近，需要直接评估差异及其精度。

[跨任务测试](https://github.com/youganglyu/paper_rebuttal/blob/main/参考rebuttal/ICLR_MACPO_rebuttal.md?plain=1#L98-L110) · [留出任务的迁移对照](https://github.com/youganglyu/paper_rebuttal/blob/main/参考rebuttal/案例复盘/SwarmRSI.md) · [未测偏差类型怎样回应](https://github.com/youganglyu/paper_rebuttal/blob/main/参考rebuttal/TOIS_major_rebuttal_SACD/main.tex#L176-L185)

</details>

### 指标与数据可信度

<details>
<summary>高分意味着答案更好吗？标签、样本和评判结果可信吗？</summary>

把计分步骤、选择指标的理由和独立验证分开写。[MACPO 的审稿人](https://github.com/youganglyu/paper_rebuttal/blob/main/参考rebuttal/ICLR_MACPO_rebuttal.md?plain=1#L123)既问分数怎么算，也问为什么用这个评判器。[作者分两段作答](https://github.com/youganglyu/paper_rebuttal/blob/main/参考rebuttal/ICLR_MACPO_rebuttal.md?plain=1#L155-L159)，前一段解释输入和变换，后一段说明选择依据及和其他评价的整体趋势。若问逐样本一致率，需要同批样本的配对结果。

**先回应反例。** 模型在两种条件下都选了同一个错误答案，偏差分可能很小。这个反例说明要把选择频率的变化、答案是否正确和答案是否改变分开报告。各方法若共用一个对照输出，也要说清哪些差异可以归到各方法上。[偏差分与准确率](https://github.com/youganglyu/paper_rebuttal/blob/main/参考rebuttal/TOIS_major_rebuttal_SACD/main.tex#L389-L405) · [样稿数据限制](https://github.com/youganglyu/paper_rebuttal/blob/main/参考rebuttal/README.md#sacd-数据说明)

| 追问 | 回答时要交代 |
| --- | --- |
| 两个指标差在哪里？ | 给出判据和分母。构造一对只改一个要素的回答，让两个指标给出不同判定。 |
| 标签从哪里来？ | 说清谁生成、谁复核、哪些环节能看到标签，以及何时用于计分。[数据流示例](https://github.com/youganglyu/paper_rebuttal/blob/main/参考rebuttal/TOIS_major_rebuttal_SACD/main.tex#L189-L196) |
| 自动评判可靠吗？ | 报告抽样范围、样本量、独立判定者、分歧处理和统计量。其他论文的人机一致率只解释选用依据。 |
| 训练或调参见过测试数据吗？ | 给出划分、选模信号和测试时点。逐项说明检查了原文重合、近义改写还是实体重合。 |
| 方法能否利用评分漏洞？ | 说明无效提交如何计分，搜索能看到什么反馈，最后如何评分，各基线有没有相同权限。 |
| 合成任务能代表真实使用吗？ | 给出目标人群、来源、纳入与排除条件、生成规则和缺失场景。主张贴近真实分布时，用独立真实样本比较。 |

[RubricReviewer 的例子](https://github.com/youganglyu/paper_rebuttal/blob/main/参考rebuttal/案例复盘/RubricReviewer.md)中，两条回答都认可了数据划分，只有第一条理由指出训练与测试实体互斥。可以用一句对比解释严格判据。

> Both answers give the reference label. Only the first supports it with the required evidence that the training and test entities are disjoint.

[如何解释一个错误类别的计数](https://github.com/youganglyu/paper_rebuttal/blob/main/参考rebuttal/TOIS_major_rebuttal_SACD/main.tex#L351-L360) · [如何区分正确率和一致率](#四个容易漏掉的检查)

</details>

### 成本与可复现性

<details>
<summary>每个任务花费多少？相同资源下能否复现？</summary>

先区分每次调用的价格、每个任务的总开销和给定预算下的效果。问开销是否值得时，把相同任务上的成本与效果放在一起。

| Method | Tokens per task | Cost per task (USD) | Task success (%) |
| --- | ---: | ---: | ---: |
| [Method A] | [tokens] | [cost] | [rate] |
| [Method B] | [tokens] | [cost] | [rate] |

说明覆盖的阶段、失败任务与重试是否计入，以及金额取自账单还是按统一费率估算。若采用统一费率，可以写 “We estimated the cost of both methods using the same input and output token prices.” 如果成本更高、效果也更好，直接交代取舍。

| 追问 | 先核对什么 |
| --- | --- |
| 哪个环节更快？ | 单任务端到端时延、批处理吞吐和设备时长要分开。总耗时除以任务数得到摊销耗时。说明影响比较的硬件和并发。 |
| 同时运行几个智能体？ | 逐任务列出角色、实际实例数及并发上限。程序池容量不能代表并发数。 |
| 基线是否提前停止？ | 对齐时限和计数单位，查停止规则、结束状态与执行时间。调用次数少本身不足以证明被截断。 |
| 如何复现？ | 给数据和代码版本、模型、提示、种子及受影响步骤、预算、停止条件、计分规则。对方问具体参数时直接给实际值。 |

例如，一个任务用两个先后工作的角色，回答并发问题时可以直接写 “Each task uses one planner and one coder. They run in sequence, so only one agent is active at a time within each task.”

[相同轮数上限的案例](https://github.com/youganglyu/paper_rebuttal/blob/main/参考rebuttal/TOIS_major_rebuttal_SACD/main.tex#L447-L490)只适合借鉴比较设置。其部分成本数字是[模拟值](https://github.com/youganglyu/paper_rebuttal/blob/main/参考rebuttal/README.md#sacd-数据说明)。若问题指定相同调用次数，仍须在该约束下比较。

</details>

### 表述歧义与结论边界

<details>
<summary>原文容易让人误解，还是证据确实支持不了这句话？</summary>

先抄下被质疑的原句。给出定义或参数就能消除歧义时，直说操作步骤。若结论超出实测范围，给出可以直接替换原句的新表述。

| 典型质疑 | 怎样回应 |
| --- | --- |
| 究竟是谁在做决定？ | 指明谁读到哪些输入，谁选择答案，谁只负责评价。[角色澄清](https://github.com/youganglyu/paper_rebuttal/blob/main/参考rebuttal/TOIS_major_rebuttal_SACD/main.tex#L103-L110) |
| 两个定义是否矛盾？ | 先写集合划分，再写集合内部怎样筛选。MACPO 用生成来源划分熟悉度，再在集合内按困惑度筛选。[两步定义](https://github.com/youganglyu/paper_rebuttal/blob/main/参考rebuttal/ICLR_MACPO_rebuttal.md?plain=1#L189-L213) |
| 以前没评过，能说已有方法无效吗？ | 查同条件对照。若有的任务改善、有的变差，分别说清方向和范围。[混合结果](https://github.com/youganglyu/paper_rebuttal/blob/main/参考rebuttal/TOIS_major_rebuttal_SACD/main.tex#L147-L172) |
| 只测了目标一致的情形，发生冲突怎么办？ | 说明为何固定该条件、它排除了什么干扰，直接说明有没有测过冲突场景。[取舍与外推](https://github.com/youganglyu/paper_rebuttal/blob/main/参考rebuttal/TOIS_major_rebuttal_SACD/main.tex#L432-L443) |

**示例。** “Existing methods fail on these tasks.” 范围过大。若只有一种方法在三个任务上的结果，按实际方向写 “Compared with [baseline], [method] reduced errors on [A] and [B] but increased them on [C].” 再核对摘要和引言里是否也有同一处过度概括。

若问题涉及理论保证，写清假设、推导和适用条件。实验趋势可以说明观察到了什么，不能代替证明。术语或段落重复时，说明删去哪里、保留哪个定义，以及读者在哪里能找到例子。[修改定位示例](https://github.com/youganglyu/paper_rebuttal/blob/main/参考rebuttal/TOIS_major_rebuttal_SACD/main.tex#L136-L143)

</details>

## 五、核实数字和结论

### 用准确的动词交代证据来源

| 实际状态 | 英文写法 | 落笔前核实 |
| --- | --- | --- |
| 投稿时已有 | “Table [X] reports …” | 投稿版的表号、方法和条件 |
| 本轮从日志重算 | “We reanalyzed the existing runs by [unit].” | 原始记录、筛选规则和分母 |
| 本轮补跑 | “We evaluated [method] under [condition].” | 运行产物、对照和失败处理 |
| 论文已改 | “We revised Section [X] to clarify …” | 最新稿里的原句和位置 |
| 计划修改 | “We will add [analysis] to [location].” | 已商定的修改范围和可行性 |

**结果还没核实，就明确写出哪些问题暂时无法回答。** 不从四舍五入后的均值猜逐次结果，不用模拟数字填表。若重算与投稿版冲突，核对版本和计分脚本，报告原值、更正值、原因及受影响的结论。原因未查明就说仍在核查，暂停引用有争议的数值。

### 四个容易漏掉的检查

1. **分母对吗？** 若单次成功率来自 50 道等权二元任务，每成功一道对应 2 个百分点。三次运行的标准差要用三次真实结果复算，注明用样本标准差还是总体标准差。多次平均和加权指标按各自公式检查。
2. **统计单位对吗？** 同一任务的三项评分共享输入。150 个任务各评三项，不能直接报告 450 个独立样本。注明按任务、用户还是随机种子配对，置信区间对应哪个量。
3. **检验回答了原问吗？** A 组显著、B 组不显著，不能推出两组变化量显著不同。若原问比较降幅，直接估计两组变化量之差及其不确定性。只有分组结果时，就分别报告。
4. **标签是谁核验的？** 区分人工独立判断、模型复核和人工裁决。两位评判者的一致率回答“是否判得一样”。要报正确率，还需说明用什么参照判断对错。

## 六、让英文回复易读

先写出答案，再决定需不需要礼貌开场、表格和加粗。以下是写作示例。

| 初稿 | 改写 | 改了什么 |
| --- | --- | --- |
| We address this concern from three perspectives. | We compared the two methods under the same token budget. | 把实际动作放在首句。 |
| The results are shown in the table below. | With the budget fixed, [A] still outperformed [B] on [task]. | 说出表里哪一项比较回答了问题。 |
| The scores were [x] and [y], respectively. | [A] scored [x], compared with [y] for [B]. | 让数字紧跟对应的方法。 |
| This clearly demonstrates the robustness of our method. | The ranking held across the three seeds we tested. | 给出测试范围，删去空泛评价。 |

- **标题。** 用 *Task selection*、*Effect of the retrieval budget* 等主题短语。用短句分别说明设置、结果和解释。
- **数字。** 一个差异通常给原值或倍数即可。超过四个数且需要交叉比较时优先用表，表头写明指标、单位和方向。表后只解释关键比较。
- **强调。** 每个小节通常最多加粗一句。让只读加粗部分的人也能看懂结论。例如写成 **The ranking held on the full test set.** 比单独加粗一个分数更清楚。
- **语气。** 致谢要具体。少用反复的 “We agree” 和 “It is worth noting that”。优先用常用词和短句，长插入语拆开写。
- **收尾。** 有明确改动就给出内容、位置和时态。纯澄清答完即可停。不要为每一条都许下新的实验承诺。

<details>
<summary>按场景选英文句式</summary>

| 场景 | 可替换的句子 |
| --- | --- |
| 核实后更正 | “We found that [specific issue] affected [scope]. After correcting [step], [result and impact].” |
| 澄清已有设置 | “Section [X] specifies [rule]. In particular, [concrete operation].” |
| 承认取舍并说明缓解措施 | “We chose [design] to [goal]. To reduce [risk], we [verified action]. This still leaves [limitation].” |
| 说明任务边界 | “Our evaluation measures [target] under [condition]. It does not establish [broader claim].” |
| 回应反例 | “In your example, [what the metric would do]. To check [remaining question], we also measured [quantity].” |
| 同意具体修改 | “Following your suggestion, we will add [specific material] to [location] to clarify [point].” |

</details>

## 七、逐句删减并检查常见错误

逐句问下面四个问题。删去后会让读者误判比较条件、数据来源或限制的内容，要保留。

1. 这句话或这个数字回答了原问的哪一部分？
2. 我是否在为审稿人没有质疑、也不影响结论的事情辩护？
3. 同一份回复里有没有更适合放这项证据的地方？重复处能否简短指向 *Response 1(b)*？
4. 这句话是否只复述了标题、上一句或表格？

**删改示例。** 审稿人问按评分门槛筛选商品是否过于频繁。初稿先介绍构造流程，又列一遍所有约束。应先给“最低星级”这一项在全部任务中的比例，再说明是否把其他评分条件算了进来。若对方问的是整个评分类别，就给合并去重后的覆盖率。两个比例的分母即使相同，回答的问题也不同。

| 容易写过头的地方 | 保留哪条关键信息 |
| --- | --- |
| 两个组件分别做过消融，写成同时关闭 | 写清每行只改了什么。[SwarmRSI 的三行对照](https://github.com/youganglyu/paper_rebuttal/blob/main/参考rebuttal/案例复盘/SwarmRSI.md?plain=1#L5-L23) |
| 只举一次成功轨迹，就说方法能迁移 | 区分行为示例和留出任务上的比较。[迁移案例](https://github.com/youganglyu/paper_rebuttal/blob/main/参考rebuttal/案例复盘/EMNLP.md) |
| 引用前人的人机一致率，作为本任务的准确率 | 文献解释选用依据，本任务的验证单独交代。[指标案例](https://github.com/youganglyu/paper_rebuttal/blob/main/参考rebuttal/案例复盘/RubricReviewer.md) |

## 八、请一位读者模拟审稿人

让没有参与起草的同事先只看原评和回复。若投稿规则与保密要求允许，也可用以下提示做独立复核。先检查回复本身能否读懂，再回原文和日志查事实。

```text
请以提出这条意见的审稿人身份，只依据下方原评和当前回复进行判断。
1. 按原顺序列出每个子问，分别判为已解决、部分解决或未解决。
2. 每个判断引用回复里最有用的一句或一行数据，指出还缺的证据。
3. 哪句话可能引起新的质疑？具体说出缺少的条件或推理步骤。
4. 如果只能再问作者一个问题，你会问什么？它会影响哪项判断？
5. 如果你原来的主要疑虑仍然成立，作者还需要提供什么才能改变你的判断？
不要替作者补上回复中没有的实验、动机或承诺。

原评
[粘贴完整意见]

当前回复
[粘贴拟提交的正文和表格]
```

回到第二节的例子。若读者看完仍问“你们是否看过结果才选这批任务”，就回查选题记录，交代选题时点。若无法追溯，写明这一限制，避免声称子集具有代表性。

## 九、核对分稿和提交版本

- [ ] **原问。** 对照底稿逐一勾掉弱点、问题、建议和第二轮追问。检查每个“是否测过”都有明确回答。
- [ ] **数字。** 同一项结果在正文、表格、附录和各份回复中使用相同的数据版本、样本、单位及方向。按原始精度计算差值，再四舍五入。
- [ ] **结论。** 核对反向结果和更正是否改变排名、显著性或适用范围。总回复和论文中的相关表述也要一起核对。
- [ ] **承诺。** 分清已经改好和准备修改的内容。不同分稿可以详略不同，对同一项修改的描述应一致。
- [ ] **引用。** 段落移到另一份回复后，逐个核对文献编号、题名、表号和章节。链接按当轮要求检查匿名性与访问权限。
- [ ] **交付。** 在线提交时检查每个回复框中的实际字符数、表格、公式和截断情况。上传文件时检查最终渲染的回复信和论文。清除内部批注、占位符及草稿标记。

如果以 Markdown 为主稿，改动后立即重新生成需要交付的版本，避免旧版 Word 或 PDF 混入提交。按轮次在私有目录保存原评、证据、采用的版本和关键修改原因。提交后保存系统实际收到的文本或回执，便于下一轮核对。

[回到页首](#rebuttal-写作经验总结) · [查看参考原件与案例复盘](https://github.com/youganglyu/paper_rebuttal/blob/main/参考rebuttal/README.md) · [对照历次改写示例](https://github.com/youganglyu/paper_rebuttal/blob/main/参考rebuttal/案例复盘/历次反馈与改写示例.md)
