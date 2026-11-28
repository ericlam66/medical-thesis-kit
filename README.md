# 医学学位论文写作与模拟盲审

一个中文 Agent Skill，供医学硕士、博士及论文指导者使用。给它真实的稿件、图表或研究提纲，它可以改写摘要、梳理分章逻辑，也可以沿着作者的主结论逐项指出证据缺口。

**先读一个例子。** 研究只在出院当天测了步速和活动能力，却把题目写成“预测长期失能”。工具会给出与横断面资料相符的题目，标明缺少随访结局，并检查摘要是否保留了同样的过度推断。详见[写作手册](skills/medical-thesis-review/references/writing-guide.md)和[原创练习](skills/medical-thesis-review/references/worked-examples.md)。

## 使用

| 使用环境 | 操作 |
|---|---|
| Codex 项目 | 将整个 `skills/medical-thesis-review` 文件夹复制到论文项目的 `.agents/skills/` 下。新开项目会话，输入 `$medical-thesis-review` 并附上任务。 |
| Claude Code 插件 | 解压或克隆仓库，在含 README 的根目录运行 `claude --plugin-dir .`。会话中输入 `/medical-thesis-kit:medical-thesis-review`，再写任务。 |
| 其他支持 Agent Skills 的工具 | 按该工具说明将整个技能目录放入它的技能发现路径，保留 references 子目录。 |
| 普通对话助手 | 将[技能说明](skills/medical-thesis-review/SKILL.md)正文粘入自定义指令或当前对话，同时附上写作手册。这种用法由对话上下文承载。 |

技能本身只含文本，无需 API 密钥。宿主平台决定稿件如何处理，使用去标识化材料。格式及匿名细则以作者所在院校当年文件为准。

## 可以直接使用的请求

- “附件是我的题目、目录和两张主要结果表。给每章拟一个能由结果回答的问题，再写一段两章之间的过渡。”
- “请润色这段中文摘要并译成英文。保留所有数字和比较方向，列出缺少数据而无法定稿的句子。”
- “你是学位论文评阅人。只审所附摘要和表2。指出最影响结论的三处问题，分别给出原句、证据和可替换表述；问题不足三处就按实际数量。”

## 来源、发布和贡献

写作手册源于对任惠民教授讲座现场照片的独立学习整理。评阅方法、提示词和练习由本项目重新编写。项目为非官方整理，讲者未被列为软件作者。案例中的个别评语不代表各校统一标准；项目尚无盲审通过率的效果数据。

将本目录的内容（含隐藏目录 `.claude-plugin`）放在 GitHub 仓库根目录即可分享。原创仓库文件采用 [MIT 许可证](LICENSE)。现场照片、课件和原始案例未随包分发，第三方材料不在本项目授权范围内。欢迎提交去标识化或虚构的反例，并说明输入、预期行为和实际输出。

格式及插件加载方式参见 [Agent Skills 规范](https://agentskills.io/specification) 与 [Claude Code 插件文档](https://code.claude.com/docs/en/plugins)。
