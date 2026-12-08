# TOIS 大修的三个匿名案例

三个案例取材于本地 `00_TOIS_major_rebuttal`。下列问题与英文回复均为重新写作的匿名示例。可用返修稿核对的材料包括方法节内的交叉引用、结果表中的适用性标记，以及实验设计与未来工作里的范围说明。原工作目录另含模拟数据和待核实的实验草稿。本文举例只使用上述文字和表注改动。

## 一、表中的零究竟是什么含义

**审稿人关心什么。** 一种方法没有标签分类步骤。结果表却把它的分类错误写为零，让读者以为它做过分类而且从未出错。该意见要求修正表格的语义。

**Response**

The baseline does not assign category labels, so this error category does not apply to it.

**Summary of Revision**

We replaced the affected entries with “N/A” in the error analysis table, defined the notation in its caption, and updated the accompanying discussion.

**为什么这样写。** 先解释该指标何时有定义，再说明表格、表注和正文的三处修改。没有必要重讲方法性能。源材料可核对回复中的表格适用性意见，以及返修稿中对应的表题和表注。

## 二、两个章节重复给出定义

**审稿人关心什么。** 背景节和方法节都解释同一套类别。仅回复“已精简”不能让审稿人判断关键定义去了哪里。

**Response**

The background introduces the categories. The method section explains how we use them to construct the evaluation inputs.

**Summary of Revision**

We removed the repeated definitions from the method section and added a reference to the table containing the definitions and examples.

**为什么这样写。** 第一句交代两个章节各自承担的任务。第二句给出删改内容和读者仍能找到定义的位置。源材料可核对“重复定义”意见与返修稿方法节开头的表格交叉引用。

## 三、审稿人希望把受控试验扩展到更真实的场景

**审稿人关心什么。** 多个干扰因素朝同一方向起作用，结论能否推广到它们彼此冲突或自然出现的输入？

**Response**

We aligned the cues so that a change in the measured outcome has a consistent interpretation. When cues favor competing outcomes, their effects can cancel even if both influence a decision. Our results therefore apply to the controlled setting evaluated here.

**Summary of Revision**

We explained the choice of aligned cues in the evaluation section and added conflicting cues and naturally occurring inputs to the discussion of future work.

**为什么这样写。** 直接回应外部有效性问题，给出可检查的设计理由，再把结论限定在现有证据覆盖的条件内。返修稿关于同向目标的解释与未来工作段均可核对。这个案例展示了有依据的范围澄清，不提供扩展实验的实测结论。

写正式回复时，将示例中的章节名称替换成当轮返修稿的实际位置。见 [TOIS 指南](tois.md)及[英文模板](../assets/tois-response.md)。
