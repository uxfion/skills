# how-we-work：实验参考资料把实验 README 的语言写反了

- **来源 · 日期**：2026-11-30 的真实使用调研（`20261130-how-we-work-real-use-problems.md`），由 main agent 从调研材料里拆出，一个问题一张。
- **性质**：规则原文写错。
- **规则现在怎么写的**：`experiments.md` 第 37 行：「The user reads this file, so it is in Chinese」。通用块 *Language by audience*：给用户读的用中文，只给 agent 读的用英文。
- **出过的事**：
  - hc_deduction 2026-11-27，用户：「注意，实验里的不是我读的，所以按照 language by audience 应该是英语」「主要是你Agent读的」；同时说没跑完的实验先不写结论，已经入库的旧 README 不用动。
  - hc 已记成项目记忆 `experiment-folders-english.md`，等于项目盖过了通用规则。
- **材料在哪**：`20261130-how-we-work-real-use-problems-reference/agy-claude-code/findings.md`（P11）；`20261130-how-we-work-real-use-problems-reference/agy-records/findings.md`（P9、表 A）；main agent 核过原文。
- **要定的**：那一句和后面的示例 README 用什么语言；没跑完的实验 README 写到什么程度。
- **状态**：已改，已发布（2026-12-01，`rev 2026-12-01.7`）（2026-11-30，D20261130-7）：那一句改成 README 是给没在场的 agent 读的、所以用英文，示例整份换成英文。「没跑完的写到什么程度」现有文字已涵盖（开始时写、结束那天补全）。随大版本发布后关闭；那时在对账里删掉 hc_deduction 的记忆 `experiment-folders-english.md`。

## 调研材料放在哪（2026-11-30 分好）

这张 issue 的材料都在 `20261130-how-we-work-experiments-readme-language-reference/`（不入 git），先看里面的 `sources.md`：它列出每个文件是什么。四份纵向报告整份搬进了各自的 issue；五份横向报告按小节摘了和本张有关的部分（`from-agy-*.md`），原件留在 `20261130-how-we-work-real-use-problems-reference/`。

