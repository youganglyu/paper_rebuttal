# 参考 rebuttal

## 完整参考原件

- **计算机会议 · MACPO。** [ICLR_MACPO_rebuttal.md](ICLR_MACPO_rebuttal.md) 是完整回复，包含整体陈述、逐位审稿人答复和后续讨论。比较信息粒度时，可以先读开头的认可点与行动清单，再读 *Time consumption and performance comparison*，看同一个成本问题如何在分稿中展开。
- **计算机期刊 · SACD。** [回复正文](TOIS_major_rebuttal_SACD/main.tex)和[完整 LaTeX 工程](TOIS_major_rebuttal_SACD/)可直接浏览。总述用一条概括新增迭代基线，副编辑回复指出第 5.3 节及两位审稿人的相关意见。逐题回复再按问题决定写多细。Reviewer 1 的 Comment 11 分三问作答后统一说明改稿位置，Comment 13 用一段交代表中哪些值改为 N/A、表注和正文改在哪里。[总述与副编辑回复](TOIS_major_rebuttal_SACD/main.tex#L47-L83) · [复合问题](TOIS_major_rebuttal_SACD/main.tex#L240-L292) · [简短更正](TOIS_major_rebuttal_SACD/main.tex#L343-L347)

### SACD 数据说明

原项目底稿注明，LaTeX 正文已移除模拟标记。阅读下列段落时，可借鉴答复结构，实验结论需回查运行记录。

- Reviewer 1 的 Comments 10–12 涉及迭代轮数、多偏差组合和迭代基线，其中部分新增数据及相应结论是模拟示例。[Reviewer 1 的三条回复](TOIS_major_rebuttal_SACD/main.tex#L209-L339)
- Reviewer 3 的 Comment 1 中，答案切换率为模拟值。Comment 3 中，部分逐轮结果、平均实际轮数、token 用量和时延为模拟值。该对照统一了最大迭代轮数，各方法仍使用各自的停止规则。[指标比较](TOIS_major_rebuttal_SACD/main.tex#L389-L428) · [预算比较](TOIS_major_rebuttal_SACD/main.tex#L447-L490)

## 案例复盘

| 案例 | 重点 |
| --- | --- |
| [SwarmRSI](案例复盘/SwarmRSI.md) | 保留能解释归因的消融，区分固定预算、共享操作和独立运行。 |
| [RubricReviewer](案例复盘/RubricReviewer.md) | 用最小例子解释指标，判断干预或人工抽查可以支持什么。 |
| [两篇 EMNLP 论文](案例复盘/EMNLP.md) | 对读作者回复和综合评议，看什么问题用内部消融仍答不清。 |
| [期刊大修](案例复盘/期刊大修案例.md) | 用可定位的改稿回应表格适用性、重复定义和外推边界。 |
| [历次反馈与改写示例](案例复盘/历次反馈与改写示例.md) | 从修改前后对照，体会总回复、逐题回答和表后结论各自的信息粒度。 |
