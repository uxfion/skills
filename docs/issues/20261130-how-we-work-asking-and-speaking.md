# how-we-work：提问和说话不按规矩

- **来源 · 日期**：2026-11-30 的真实使用调研（`20261130-how-we-work-real-use-problems.md`），由 main agent 从调研材料里拆出，一个问题一张。
- **性质**：规则清楚而没照做。
- **规则现在怎么写的**：通用块 *Asking, and showing work*、*Words*。
- **出过的事**：
  - 缺背景就给选项、几件事堆在一条消息里、前一处没定就跳下一处、窄问题绕大圈、自造词（「臂」「完整配方」）、立场来回变。Claude Code 上 25 次以上纠正，持续到 2026-11-30；Codex 上 7 次，含 3 次用对话框提问。
  - 用户途中提问：62 条真提问里 12 条完全不理、接着干原来的活；越到会话后面越多。
  - 编号用汉字：用户 2026-10-31 说过「不要用甲乙丙…用 1、2、3、ABC、小写 abc、罗马数字都可以，但不要用中文」，记进了记忆，后来在清理记忆时丢了，2026-11-30 又犯。
  - 改规则文字给用户看时，终端里看不出加粗：用户要求放回原文里、用看得见的记号标出来。
- **材料在哪**：`20261130-how-we-work-real-use-problems-reference/agy-claude-code/findings.md`（P9）；`20261130-how-we-work-real-use-problems-reference/agy-codex/findings.md`（问题 11、12）；`20261130-how-we-work-real-use-problems-reference/agy-behaviour/findings.md`（第 3 项）。
- **要定的**：不加规则。编号不用汉字这一条要不要进通用块的 *Words*，问用户。
- **状态**：能改的一处已改，已发布（2026-12-01，`rev 2026-12-01.7`）（2026-11-30，D20261130-8）：「标签用数字或拉丁字母，不用甲乙丙」进了通用块 *Words*。其余几类规则已经写着，不加规则；大版本发布两周后用调研时的扫描重数一遍（缺背景就给选项、几件事堆在一条、途中提问不理的比例），看触发改好之后降了多少，那时再决定关不关。

## 调研材料放在哪（2026-11-30 分好）

这张 issue 的材料都在 `20261130-how-we-work-asking-and-speaking-reference/`（不入 git），先看里面的 `sources.md`：它列出每个文件是什么。四份纵向报告整份搬进了各自的 issue；五份横向报告按小节摘了和本张有关的部分（`from-agy-*.md`），原件留在 `20261130-how-we-work-real-use-problems-reference/`。

