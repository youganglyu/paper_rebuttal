---
name: paper-rebuttal
description: 起草或评审 ACL ARR 作者回复和 TOIS 期刊大修回复。用于将原评、实验与修改位置写成 overall、逐位答复或编辑回复信，并核对证据、格式及跨稿一致性。
---

# 论文审稿回复

先确定读者、阶段、稿件版本和本轮任务。用户说“评审、是否对齐”时给诊断，指出具体句子、所据原评和建议改法；说“修改”时编辑指定文件，并用原材料复核。“按原版”要核对被点名的版本，尤其保留其中直接回答问题的表格。

## 选择材料

| 当前任务 | 应读材料 |
| --- | --- |
| 总结作者偏好、审稿或判断证据是否够 | [写作经验总结](references/rebuttal写作经验总结.md) |
| ARR 总回复、单人分稿、字符受限的答复 | [ARR 写法和提交视图](references/arr.md)、[overall 模板](assets/arr-overall.md)、[分稿模板](assets/arr-reviewer.md) |
| TOIS 决定信、major revision、逐条回复 | [TOIS 大修指南](references/tois.md)、[编辑与审稿人回复模板](assets/tois-response.md) |
| 缺点、明确问题、编辑要求互有重叠 | [内部证据对照表](assets/evidence-map.md) |
| 创新性、共享机制消融、成本与效果 | [SwarmRSI 案例](references/case-swarmrsi.md) |
| 指标含义、宽严判据及证据归因 | [RubricReviewer 案例](references/case-rubric.md) |
| 内部消融、外部基线、评审后仍未解决的疑问 | [EMNLP 两个案例](references/case-emnlp.md) |
| 返修稿定位、表格中零值与不适用 | [TOIS 改稿案例](references/case-tois.md) |

## 执行

1. 从原评逐项建立覆盖关系。摘出 strengths、weaknesses、questions、suggestions 和编辑决定中的独立要求。保留审稿人顺序和子问顺序。共用实验可引用同一证据，各分稿仍要直接回答各自所问。
2. 给每个主张确定状态：投稿已有、既有日志再分析、本轮新做、返修稿已落实、未来承诺或待核实。论文里的主表、实际运行、归档作者陈述和模拟占位有不同的证明力。没有产物时给出可支持的较窄结论。
3. 按所选指南起草。Overall 一条认可写一个有来源的判断，一条行动写一个完成的动作和目的。分稿先答后证，给表中差异一句解释。期刊信把答复、真实改稿和位置连起来。
4. 对照用户点名的参考，分别验收信息粒度、格式和写作逻辑。回查所有模型、预算、分母、对照组、时态、引文和跨文件承诺；删除重复结尾与无关辩护。交付用户指定的稿件格式。

新项目可运行随包的 `scripts/new_workspace.py` 复制相应模板。已有项目沿用现有有效目录、稿源与编译入口。有助于澄清设置或排查遗漏时，再打开详细案例。
