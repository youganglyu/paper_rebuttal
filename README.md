# Paper Rebuttal

这个仓库整理了作者在多轮对话中对信息粒度、格式、论证顺序的修改意见。通用指南帮助判断审稿人质疑哪项主张、要给什么证据、哪些事实应当承认。另有面向 ACL Rolling Review 和 ACM TOIS 大修的专用格式、英文模板和四组案例复盘。

**先读[《rebuttal 写作经验总结》](skills/paper-rebuttal/references/rebuttal写作经验总结.md)。** 只想了解作者具体改过什么，可以直接看[历史反馈与改写对照](修改记录/从历史反馈到写作决策.md)。

## 根据手头任务开始

| 任务 | 指南和可复制底稿 |
| --- | --- |
| 处理新意、实验完整度、比较公平性，判断该承认哪些事实以及答到哪里 | [常见审稿质疑如何作答](skills/paper-rebuttal/references/recurring-concerns.md) |
| 写 ARR 总回复或逐位答复 | [ARR 指南](skills/paper-rebuttal/references/arr.md) · [Overall](skills/paper-rebuttal/assets/arr-overall.md) · [Reviewer response](skills/paper-rebuttal/assets/arr-reviewer.md) |
| 收到 TOIS 的 major revision 决定 | [TOIS 指南](skills/paper-rebuttal/references/tois.md) · [给编辑、AE 和审稿人的回复模板](skills/paper-rebuttal/assets/tois-response.md) |
| 整理提问、证据、修订位置 | [原意见与证据底稿](skills/paper-rebuttal/assets/evidence-map.md) |
| 调用写作 skill | [paper-rebuttal/SKILL.md](skills/paper-rebuttal/SKILL.md) |

## 案例怎么用

| 本地来源 | 可复用的判断 | 阅读 |
| --- | --- | --- |
| `swarmrsi_rebuttal` | 把新意写成新增能力，用具体对照回答增益归因，区分搜索角色、并发和统计单位。 | [案例](skills/paper-rebuttal/references/case-swarmrsi.md) |
| `rubric_rebuttal` | 用最小反例区分指标含义；验证证据依赖时，选择能改变答案的干预。 | [案例](skills/paper-rebuttal/references/case-rubric.md) |
| `EMNLP_论文rebuttal分析` | 对读 EvoScientist 和 EvoIdeator 的作者回复、原问和可用的 meta-review，识别答复后仍缺的对照。 | [两个案例](skills/paper-rebuttal/references/case-emnlp.md) |
| `00_TOIS_major_rebuttal` | 从编辑意见定位到修订稿；用实际改动回答重复定义、指标适用性与结论边界。 | [案例](skills/paper-rebuttal/references/case-tois.md) |

案例采用具体问题、可核对的证据和原创示范。投稿原件、原评全文、内部报价备忘和未核实占位保存在各自项目。ICLR MACPO 的参考作用是校准回复结构、列表句式和每段承载的信息；以当轮 ARR 表单或 TOIS 决定信确定交付要求。

## Skill 和项目文件夹

仓库借鉴 [paper_writing](https://github.com/youganglyu/paper_writing) 的“总指南 → 分任务指南 → 参考案例 → 修改记录”组织方式。可独立使用的 `skills/paper-rebuttal/` 包含技能入口、`references/`、`assets/` 与工作区初始化脚本。拷贝整个 `paper-rebuttal` 技能目录到支持 `SKILL.md` 的客户端的技能路径即可使用（Codex 的用户级路径为 `~/.codex/skills/`）；也可以直接打开 Markdown，不需要安装。

在仓库根目录，任选与任务对应的一条命令。脚本只用 Python 标准库，目标目录须为新目录。

```sh
python3 skills/paper-rebuttal/scripts/new_workspace.py arr ../my-arr-response --reviewers 3
python3 skills/paper-rebuttal/scripts/new_workspace.py tois ../my-tois-revision
```

| 生成的目录 | 放什么 |
| --- | --- |
| `inputs/` | 投稿版、原始评审或编辑决定、当轮提交说明 |
| `evidence/` | 原问映射、真实日志和证据状态 |
| `drafts/` | ARR 的 overall 和逐人回复，或 TOIS 的逐条回复信 |
| `revised-manuscript/` | TOIS 本轮修订稿及对应的可定位改动 |
| `submission/` | 复核后的粘贴文本或返修提交件 |

已有稿件可直接选用模板，沿用项目原来的目录和版本管理。开始时说清读者和任务，例如“按原始 weakness 和 questions 的顺序，评审 R2 的答复是否解决了问题”或“对照返修稿，把已落实的改动写进 TOIS 的逐条回复”。
