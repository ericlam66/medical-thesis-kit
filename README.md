# 医学学位论文写作与模拟盲审

一个中文 Agent Skill，供医学硕士、博士及论文指导者使用。给它真实的稿件、图表或研究提纲，它可以改写摘要、梳理分章逻辑，也可以沿着作者的主结论逐项指出证据缺口。

**0.3.0**　新增[初稿八问与讨论补写](skills/medical-thesis-review/references/draft-review.md)。从每项主要结果追到方法、摘要、讨论和结论，找出漏报、解释不足和需要核实的地方。补充入组年代与随访的区分、关键定义复核、代表图与定量结果核对，以及阴性发现的改写示例。

**0.2.0**　加入 [SCMRF 五维审读表](skills/medical-thesis-review/references/scmrf.md)与[送审核对单](skills/medical-thesis-review/references/submission.md)。17 个子项涵盖选题、领域认知、方法、结果与规范。完整盲审优先呈现影响结论的事项，局部写作按章节调用相应检查。

**先读一个例子。** 研究只在出院当天测了步速和活动能力，却把题目写成“预测长期失能”。工具会给出与横断面资料相符的题目，标明缺少随访结局，并检查摘要是否保留了同样的过度推断。详见[写作手册](skills/medical-thesis-review/references/writing-guide.md)和[原创练习](skills/medical-thesis-review/references/worked-examples.md)。

## 使用

| 使用环境 | 操作 |
|---|---|
| Codex 项目 | 将整个 `skills/medical-thesis-review` 文件夹复制到论文项目的 `.agents/skills/` 下。新开项目会话，输入 `$medical-thesis-review` 并附上任务。 |
| Claude Code 插件 | 解压或克隆仓库，在含 README 的根目录运行 `claude --plugin-dir .`。会话中输入 `/medical-thesis-kit:medical-thesis-review`，再写任务。 |
| 其他支持 Agent Skills 的工具 | 按该工具说明将整个技能目录放入它的技能发现路径，保留 references 子目录。 |
| 普通对话助手 | 将[技能说明](skills/medical-thesis-review/SKILL.md)正文粘入自定义指令或当前对话，附上 references 目录内相关手册。 |

写作与审读指令无需额外依赖。可选的 Word 初筛脚本使用 Python 3.8 及以上版本的标准库。在仓库根目录执行 `python skills/medical-thesis-review/scripts/check_docx.py "稿件.docx"`。脚本在本机读取文件，输出的定位片段可能包含稿件原文。宿主平台决定交给模型的资料如何处理，使用去标识化材料。格式及匿名细则以作者所在院校当年文件为准。

## 可以直接使用的请求

- “请做初稿八项快查。按主要结果找出摘要漏项和讨论空缺，给出能用现有资料补写的段落，需新增分析的内容另列。”
- “附件是我的题目、目录和两张主要结果表。给每章拟一个能由结果回答的问题，再写一段两章之间的过渡。”
- “请润色这段中文摘要并译成英文。保留所有数字和比较方向，列出缺少数据而无法定稿的句子。”
- “你是学位论文评阅人。只审所附摘要和表2。指出最影响结论的三处问题，分别给出原句、证据和可替换表述；问题不足三处就按实际数量。”
- “按五维框架检查全文，先列可直接修订的问题，再列需调取记录或补分析的事项。按结果顺序改写讨论，重点解释阴性发现和临床外推范围。”
- “对照投稿修订稿、补表和学位论文，检查各版模型、图内数字与摘要是否一致。按章节汇总高亮、术语、单位、三线表和匿名送审待办。”

## 来源、发布和贡献

写作手册源于对任惠民教授讲座照片的学习整理。新版另据面向 2027 届毕业研究生的盲审讲座录音转写、课件画面和听课笔记，将 SCMRF 框架转化为审读问题、修改动作和核对方法。项目为独立整理。案例中的个别评语和讲座中的频率数据只反映特定背景，项目尚无盲审通过率的效果数据。

将本目录的内容（含隐藏目录 `.claude-plugin`）放在 GitHub 仓库根目录即可分享。原创仓库文件采用 [MIT 许可证](LICENSE)。录音、转写、现场照片、课件和原始案例未随包分发，第三方材料不在本项目授权范围内。欢迎提交去标识化或虚构的反例，并说明输入、预期行为和实际输出。

格式及插件加载方式参见 [Agent Skills 规范](https://agentskills.io/specification) 与 [Claude Code 插件文档](https://code.claude.com/docs/en/plugins)。
