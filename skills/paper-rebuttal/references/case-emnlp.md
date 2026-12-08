# 两个 EMNLP 方向的 ARR 案例：对照与主张边界

本地归档中的 EvoScientist 与 EvoIdeator 是两篇不同的投稿。前者可用来学习如何为同一现象设置有区分力的对照，后者可用来检查哪些质疑在作者作答后仍出现在 meta-review 中。归档中的作者回复记录了作者报告的工作，不能替代实验日志，也不提供写作方式与录用结果之间的因果证据。

## EvoScientist：把“记忆有用”拆成可检验的解释

审稿人的疑问可以拆成三层。若只写“带记忆的系统表现更好”，读者仍然无法判断哪一层得到了支持。

| 读者要区分什么 | 作者在归档中报告的对照 | 可以支持的结论 |
|---|---|---|
| 跨任务积累是否伴随后续表现变化 | 按任务顺序记录分批结果，比较固定预算下的变化 | 描述这一次序下的趋势，仍需考虑不同任务批次的难度 |
| 提升来自相关经验，还是来自更长的输入 | 无记忆、等长随机记忆、检索得到的相关记忆；固定任务顺序、提示、种子和预算 | 同时比较三组，区分额外上下文与内容选择的作用 |
| 经验能否用于其他领域 | 在源领域积累经验，冻结后在留出领域评测，并与无记忆条件比较 | 将结论限定在实际留出的领域和测试条件 |

逐题稿里，先写能区分审稿人所提解释的那一组对照，再给结果与结论。表后说明应点出哪两行之间的差异回答了问题。下面是描述对照目的的原创英文示例，具体实验须经核实后才能改用完成时。

> A length-matched random-memory condition tests whether adding text alone helps. Comparing it with retrieved memory tests whether the selected experience contributes under the same input budget.

## EvoIdeator：内部消融、外部比较与人工验证各有用途

这个案例同时保留了作者回复和 AC 的 meta-review，可以顺着同一问题读两遍。

1. **机制与竞争力。** 作者回复用固定骨干、数据、评判器和预算的变体区分语言反馈与训练信号的作用。这回答了为什么当前系统产生差异。审稿人点名的外部方法回答同类方案谁更有效。AC 在综合意见中仍列出补充外部对照的建议。
2. **设计依据与敏感性。** 解释为何选择某个阈值或迭代深度，有助于理解方法。若审稿人问小幅改动会不会改变结论，需要相应设置下的结果；缺少这类结果时应收窄主张。AC 仍将部分具体设计的消融列为待补。
3. **文献依据与本任务验证。** 其他研究中的人机一致性可以解释为何选择自动评判，无法直接给出本文评判器在科学创意任务上的可靠性。作者也讨论了换用不同评判器后的表现差异。AC 仍建议提供本任务的小规模人工验证。

下面是回应评判器适用范围的原创英文示例。它保留了所用指标的准确解释，也给文献证据恰当的归属。

> Prior human studies motivated our choice of an automated judge. Our scores measure the preferences of the judges used in this study, and the differences across judges limit how broadly we interpret those scores.

**本地案例索引**：`EMNLP_论文rebuttal分析/EvoScientist.md` 中的 General Response、Cross-task learning 和 Memory generalization；`EMNLP_论文rebuttal分析/EvoIdeator.md` 中关于 baselines、human evaluation 和 ablations 的作者回复，以及 Meta Review 中的 Suggested Revisions。归档内容来自特定轮次，发言方式与当轮格式不能直接套用到新一轮提交。
