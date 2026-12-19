# Rebuttal 写作经验总结

> **起草和修改 rebuttal 时，信息粒度、格式和写作逻辑都优先参考 [ICLR MACPO](https://github.com/youganglyu/paper_rebuttal/blob/main/参考rebuttal/ICLR_MACPO_rebuttal.md)。** Mind2Web 2 和 DeepResearch Bench 仅作补充。具体格式和篇幅以本轮投稿要求为准。

本指南最初整理自一次会议 rebuttal 的多轮改稿，涵盖 3 位审稿人的 14 个问题。后续补充了逐题修改与跨稿核对的经验。

---

## 一、总体流程(按顺序执行)

1. **备料。** 核对回复框、字数、匿名和补实验要求。把原评拆成认可点和质疑，备好投稿版、逐题日志、数据构造记录和两三份同领域回复。
2. **确定改稿顺序。** 逐位概括审稿人认可什么、最在意什么、哪项证据可能改变判断。优先处理影响主结论或多位审稿人的问题。交稿时仍按原评顺序排列。
3. **逐人逐题修改。** 先看这一位的整份回复，再从开头和 Q1 开始。合并重复的 Weakness 和 Question，保留各自独有的子问。每个子问记下原话、回答、证据和缺口。
4. **逐段讨论。** 初审时并列「审稿原问、当前回复、修改建议」。局部润色时列出「原句、建议改句、修改理由」。与作者逐题确认时，只落实已确定的改动。
5. **逐份复核。** 每改完一位审稿人的回复，用第五节删冗余，再按第七节从审稿人视角通读。原先的顾虑解决了吗？哪句话可能引出新的追问？最后统一题号、标题和引用。
6. **最后写 Overall。** 从已核实的分稿提炼贡献和补充工作。依次检查开头、审稿人认可的优势、回应关切的行动和结尾。
7. **交叉检查。** 按第六节把同一个问题在各分稿、Overall、论文和实验记录中的说法放在一起核对。
8. **格式输出。** 维护一份 Markdown 主稿。改完就重新导出需要的 Word 或 PDF。在线提交前检查实际粘贴后的字数、公式、表格和截断情况。

---

## 二、结构模板

### Overall response（MACPO 式，约 250–300 词）

有独立总回复框时再写，篇幅以本轮要求为准。共用一个框时，一句致谢后按人、按题回复。

```markdown
**Overall response:**

We sincerely thank all reviewers for their insightful comments.

[Why the problem matters.] [What we contribute.] [Main finding.]

**We appreciate the reviewers’ recognition of the following strengths.**

- The [contribution] [specific assessment]. (Reviewers [X] and [Y])
- The [evaluation] [specific assessment]. (Reviewer [Z])

**To address the reviewers’ concerns, we took the following steps.**

- We clarified [setting] to explain [point].
- We reanalyzed [existing results] to check [concern].
- We compared [method] with [control] and found [main result under the tested conditions].

Next, we address each reviewer’s specific concerns in detail.
```

- **贡献写三句。** 问题、做法、发现。基准论文点出能区分哪些能力、还存在哪些困难。
- **认可点逐条署名。** 全体明确肯定同一点才署 *All Reviewers*。没有明确认可点就省略这段。
- **行动写明目的。** 优先写多位审稿人的共同关切。决定主结论的对照要交代结果，其余细节留给分稿。影响主结论的更正写进总回复。
- **区分原发现和新增验证。** 如果原实验发现准确率提高、成本下降，而新增模型只验证了成本下降，跨模型结论就只写成本。准确率提升限定在原实验中。

### 每位审稿人的开头

从原评的 Strengths 中选一两点具体致谢，随后引出逐题回复。没有明确认可点时，直接感谢对方提出的具体问题。需要保留原问时，可按下列格式排版。

```markdown
**Reviewer [ID]**

● **Q1**: [Original question]

● **Q2**: [Original question]

**Response:**

Thank you for recognizing [specific strength]. We respond as follows:
```

### 单个 question 的回复

```markdown
**1\. [Short topic]**

Thank you for the suggestion. To address this concern, we [action taken].

**(a) [First subtopic].** [Direct answer.] [Evidence.]

**(b) [Second subtopic].** [What was held fixed and what changed.]
**[Key result and what it establishes.]**

We will add [specific change] to Section [X] of the revised paper.
```

按原问顺序作答。问设置，一两句即可。问“测过吗”，先答有没有。复合问题才拆成 (a)、(b)。末句只用于已确定的计划。期刊返修写实际改动及位置，如 “We corrected six entries in Table 9 (formerly Table 6).”

---

## 三、战术决策规则

### 1. 什么时候先 acknowledge

**先承认事实的三种情况**

- **确有遗漏。** 原来只测了子集，就交代规模和选法。已补全量时直接报排名是否改变。没补齐时，把比较限定在共同子集。
- **设计有取舍。** 先解释现有设计能验证什么，再说明适用范围。单说 “This is a deliberate trade-off.” 容易引来追问。以网页变化为例，保存的截图和操作记录可供复核历史结果，任务今天能否完成仍需复测。
- **事实成立，推论有待验证。** “评分筛选最常见”可以承认。“生成器总加同一种筛选”要看具体类型占比和完整分布。

**可以直接回答的三种情况**

- **对方误读了设置。** 写清谁在什么阶段看到了什么信息，给出原文位置。
- **已有直接对照。** 对方问统一预算后谁更好，就给相同预算下的两行结果。
- **对方建议扩展任务。** 说明已测范围和未测场景。只承诺已确定的工作。

### 2. 承认的措辞控制

以只测了 30 条查询为例。

- **过宽**　“Our comparison was unfair.”
- **具体**　“We evaluated both systems on the same 30 queries. This comparison does not establish their ranking on all 150 queries.”

若原先用的查询集不同，写清差别。若补测时也换了模型版本，不能把分数变化全归给样本量。

### 3. 让步与篇幅的分配

- 按质疑对结论的影响分配篇幅。决定归因的消融值得一张表，参数值通常只需一句。评分高低不改变事实。
- 区分直接影响主结论的缺口和有价值的扩展。前者要给证据或修正结论，后者说明当前范围和后续计划即可。第二轮只答新增的限定条件。

### 4. 信息控制

- 审稿人问评判器是否可靠，先给同批样本上的独立复核。哪个模型拿了最高分，通常可以删。
- 删除一句会让读者误解公平性、适用范围或错误的影响，就保留。影响主结果的错误要主动更正。
- 同一位审稿人的重复问题可写 “See Response 1(b).” 不同审稿人问到同一结果，各自给出必要数字和结论。

---

## 四、证据与数字纪律

### 1. 诚实底线（不可妥协）

- **绝不编造数字。** 不猜小数位，不填模拟结果。重算冲突时先查版本、分母和计分规则，再报原值、更正值及对结论的影响。
- **检查分母。** 50 道等权、二元计分的任务，单次成功率只能以 2 个百分点为步长。多次平均、加权指标和标准差按原公式复算。
- **写清统计单位。** 同一任务的三个维度共享输入。150 个任务各打三项分，不能当成 450 个独立样本。配对检验写明按任务、用户还是种子配对。
- **分清一致率和准确率。** 两位评判者结论相同，只说明一致。报告准确率需说明正确答案由谁确定。模型复核、人工独立标注和人工裁决要分开写。

### 2. 实验优先级

**先查原表，再从日志重算，最后补关键对照。** 动手前先问自己“如果结果反过来，论文哪句话要改？”

| 审稿人问什么 | 最直接的证据 |
| --- | --- |
| 前人已经做过，新增了什么？ | 对照原文，指出哪个输入改变了哪一步决策。若首创表述有误，补引并改准。 |
| 提升来自检索内容还是输入更长？ | 固定模型和预算，用等长随机内容替换检索结果。只和空输入比，两个因素都变了。 |
| 换种子还稳定吗？ | 说明种子影响哪一步，列出各次结果。若质疑少数任务拉高均值，改看逐任务配对差异。 |
| 自动评判是否可信？ | 给抽样规则、独立参照、分歧处理和同批样本的验证结果。 |
| 多花的计算值得吗？ | 在同一批任务上并列每题开销和效果。相同轮数上限不保证实际 token 用量相同。 |
| 两组降幅是否不同？ | 直接估计两组变化量之差及其区间。仅凭一组显著、另一组不显著，无法判断组间差异。 |
| 加入 A 后得分下降，能否说明 B 的贡献变小？ | 比较 B 在有 A 和无 A 时的两次增益，即得分差 S(A+B) − S(A) 与 S(B) − S(∅)。只比较 S(A+B) 与 S(B)，测到的是加入 A 的影响。 |

### 3. 数字与实体的对应规则

1. 数字紧跟方法名，提及顺序和表格一致。
2. 一个对比通常保留原值或倍数中的一种，用动词说清谁高谁低。
3. 超过四个数字还要交叉比较时，优先列表。表头标单位，表后只解释最关键的差异。
4. 先用未舍入的结果算差值，最后统一精度。区分百分比与百分点。
5. 同一名称沿用同一分母。任务覆盖率、约束条数占比和用户占比不能混用。

---

## 五、写作风格清单(MACPO 对齐)

**把拟稿与 MACPO 中回答同类问题的段落并列，逐项核对。**

- **信息粒度。** 根据审稿人的问题决定详略。[Reviewer 2 的两条回复](https://github.com/youganglyu/paper_rebuttal/blob/main/参考rebuttal/ICLR_MACPO_rebuttal.md?plain=1#L92-L115)中，Q1 交代了新增评测的任务、评分方式和检查点选择标准，并列出对照结果。Q2 只用一句话说明迭代时冻结了哪些模型、为什么冻结。
- **格式。** 参考 [Reviewer 1 的回复](https://github.com/youganglyu/paper_rebuttal/blob/main/参考rebuttal/ICLR_MACPO_rebuttal.md?plain=1#L23-L57)，先列原问，再用加粗的编号小标题逐题对应。同一题涉及多项比较时，用小标题分开，表格紧跟对应的说明。
- **写作逻辑。** 总回复概括审稿人认可的贡献和作者采取的行动。逐题回复时，先找出审稿人质疑的环节，再给出能直接回应质疑的证据。[Reviewer 3 的 Q1](https://github.com/youganglyu/paper_rebuttal/blob/main/参考rebuttal/ICLR_MACPO_rebuttal.md?plain=1#L119-L145) 质疑用困惑度筛选样本的依据。作者先引用相关研究，说明原有实验只提供了间接证据，再用随机采样替代困惑度筛选，直接检验筛选是否有效。

比较篇幅时，按相同范围统计词数。多写的一句解决了什么疑问？少写的一句是否丢掉关键条件？

- [ ] **优先做局部修改。** 比较对象不清，先改表头。结论写得过宽，先改结论句。压缩篇幅先删复述，保留能让审稿人核对关键对照的图表和方法细节。
- [ ] **首句给答案或动作。** 已对齐预算时，把 “We address this concern from three perspectives.” 换成 “We compared both methods under the same token budget.”
- [ ] **小标题点出具体质疑。** 例如把 *Additional experiments* 改为 *Stability across random seeds*。把结论留给正文。
- [ ] **每小节最多加粗一句关键判断。** 加粗“结果＋含义”，别只加粗孤立的分数。只扫加粗部分，也能看懂主要结论。
- [ ] **短句、常用词。** 能写 *randomness* 就少用 *stochasticity*。长插入语拆成两句，少用破折号和 *Notably / Moreover*。
- [ ] **致谢具体。** 同一段只说一次 *We agree*。纯澄清可以直接从事实写起。
- [ ] **时态对应进度。** 投稿已有用 *Table 2 reports*，日志重算用 *we reanalyzed*，本轮补测用 *we evaluated*，拟修改用 *we will add*。
- [ ] **表后说结论。** 用 “With the budget fixed, [A] still outperformed [B] on [task].” 替换 “The results are shown above.”
- [ ] **结尾有落点。** 有改动就写改什么、放在哪一节。答清原问后删去自我评价和空泛承诺。

### 冗余审计（逐句四问）

1. 这句话或这个数字直接回答了哪个子问？
2. 它是否在为审稿人没质疑、也不影响结论的事情辩护？
3. 同一份回复里是否已经有更合适的位置讲过这件事？
4. 它是否只重复了标题、前一句或表格？

删完再读一遍。会让人误判实验条件或结论范围的句子要放回来。

---

## 六、跨文件一致性检查(提交前必做)

**文字润色和数据更正分开处理。** 只润色时保留原数字。发现冲突，单列涉及位置、稿件值、原始记录及对结论的影响。优先核对方向或显著性发生变化的结果。核清前暂缓相关判断，核清后同步更正表格、正文和总结。

- [ ] **数字。** 先比对各稿，再回查实验记录，避免多份回复共用同一张旧表。核对版本、样本、分母和检验单位。差值方向相反时，区间 [a, b] 应对应 [−b, −a]。
- [ ] **实验条件。** 区分单次结果与多次平均、单个方法与多方法平均、全量与子集、用已有输出重算指标与重新运行模型。写 “only” 或 “held fixed” 前，核对输入、提示、评分规则和失败样本处理。
- [ ] **承诺。** 同一项修改在各份回复中的范围、章节和完成状态一致。
- [ ] **措辞。** 同一事实改了一处，检索所有引用位置。各份回复按原问取舍，保留必要条件。
- [ ] **结论。** 新结果若出现持平、反向或排名变化，检查 Overall、摘要、引言、表注和结论是否仍成立。
- [ ] **引用。** 跨稿复用段落后，按目标分稿重新核对文献编号、题名和表号。
- [ ] **交付。** 逐条核对原问，清除占位符和内部批注。检查链接与附件是否符合匿名要求，预览并保存实际提交版。

---

## 七、模拟审稿人检验(强烈推荐)

让没参与起草的人只看“原评＋拟提交的回复”。先判断哪些顾虑仍可能影响评分，再列值得改的原句。已经答清且证据充分的段落，明确标为保留。在投稿规则和保密要求允许时，也可以用下面的提示做独立复核。

```text
请以提出这条意见的审稿人身份，逐个子问给出以下判断。
1. 解决程度。已解决 / 基本解决 / 部分解决 / 未解决。
2. 哪一句或哪行数据最有说服力？为什么？
3. 还有什么疑虑？缺哪项证据？
4. 回复本身是否引入了新问题？指出具体措辞、数字或推理。
5. 如果只能追问一句，你会问什么？
6. 原来影响评分的理由还有哪些成立？什么证据会改变你的判断？

只依据下方材料，不替作者补充实验或解释。
[原评全文]
[回复正文和表格]
```

第四问曾帮我们发现一个问题。用“每个任务评三个维度”回答样本量质疑，会引出“维度之间独立吗？”更直接的做法是按任务报告置信区间。

---

## 八、常用句式模板

| 场景 | 可直接改写的英文 |
| --- | --- |
| 承认并修复 | We initially evaluated [method] on [subset]. We have now evaluated it on [full set] under [protocol]. |
| 澄清误读 | Section [X] specifies that [system] receives [input] only during [stage]. |
| 解释取舍 | We chose [design] to [goal]. To reduce [risk], we [action]. This leaves [limitation]. |
| 限定目标 | Our evaluation measures [capability] under [conditions]. It does not establish [broader claim]. |
| 回应反例 | In your example, [metric A] gives both outputs the same score. [Metric B] distinguishes them because [criterion]. |
| 指定对照尚未做 | We have not tested [condition]. The current comparison supports [narrow finding]. |
| 更正数字 | We used [incorrect denominator] in Table [X]. Using [correct denominator] changes [value] to [new value]. The ranking [changes as follows / remains unchanged]. |
| 接受建议 | Following your suggestion, we will add [material] to Section [X] to clarify [point]. |

---

## 九、本次踩过的坑(反面清单)

1. **险些用均值倒推三次运行的分数。** 同一均值可对应多组结果。查不到原始记录就说明缺失。
2. **拿单次成功率的步长检验标准差。** 每题占 2 个百分点，标准差仍可有小数。用真实的逐次结果复算，注明样本或总体标准差。
3. **把“至少 4.5 星”的占比写成所有评分筛选的占比。** 单一阈值和整个类别分别统计。问覆盖多少任务时，按任务去重。
4. **写“查询不涉及价格”，表里却列着价格约束。** 搜一遍 *all / never / only*，逐句对照自己的数据找反例。
5. **把网站功能当作用户习惯。** 页面支持多项筛选，只说明操作可行。用户是否常把这些条件组合起来，要看真实查询记录。
6. **只报部分得分，漏掉整题成功率。** 两道题各有两项要求。A 每题满足一项，B 第一题满足两项、第二题一项也没满足。两者都满足了 50% 的要求，整题成功率却分别是 0% 和 50%。
7. **写 “3× higher (32.0% vs. 10.7%)”。** 直接写 “A achieved 32.0% task success, compared with 10.7% for B.” 方法、数值和方向一次说清。
8. **Overall 里目的写得太宽。** 补齐评测时，用 “To report results on all 150 queries” 替换 “To ensure a fair comparison”。协议差异另行说明。
9. **同一份回复三次解释人工验证。** 在最直接的原问下写全抽样、判定和结果。其他两处各答自己的子问，再指向第一次说明。
