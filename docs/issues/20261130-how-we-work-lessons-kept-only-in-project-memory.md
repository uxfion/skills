# how-we-work：项目里的规则和记忆：教训只记在一个项目里拦不住，过期的条目没人清

- **来源 · 日期**：2026-11-30 的真实使用调研（`20261130-how-we-work-real-use-problems.md`），由 main agent 从调研材料里拆出，一个问题一张。
- **性质**：规则的做法太慢或有空当。
- **规则现在怎么写的**：通用块 *How a rule grows*：学到的先进 `.memory/`，用过两次、换了 harness 也成立，再升进项目文件。
- **出过的事**：
  - 四份纵向的「纠正之后」一节结论相同：只写进一个项目的记忆或只停在 issue 里的，15 小时到两周内在别的会话或别的项目重演；同一场会话里 37 分钟后、11 小时后也复发过。只有进了通用规则并发布的那一条（提醒 `/goal clear`）之后没再犯。
  - 机器和环境的事实困在各项目里：服务器撤回了别的项目不知道，一个项目知道本机有 Windows 的 Chrome、另一个项目说了 11 次没有浏览器。
  - 反过来，一次性的应急被写成长期规矩（diffusion 把「不许用 nvidia-smi」写进记忆），用户：「有些一次性的东西，只是为了解决某一个问题而做的，没必要作为以后所有的规矩啊」。
  - 记忆在清理时被当成「通用块已经说了」删掉（编号不用汉字那一条）。
- **材料在哪**：`20261130-how-we-work-wrap-up-declared-done-reference/v1-wrap-up/findings.md`、`20261130-how-we-work-acted-when-asked-to-discuss-reference/v3-discuss-or-do/findings.md`、`20261130-how-we-work-experiment-conclusions-overstated-reference/v4-conclusions/findings.md`（各自的「纠正之后」）；`20261130-how-we-work-real-use-problems-reference/agy-claude-code/findings.md`（P7、P10）。
- **要定的**：跨项目都会遇到的教训怎么更快到通用规则；什么不该升。
- **状态**：未处理。怎么改在本仓库的会话里和用户定；改规则文字时把原文和改法给用户看。

## 归到这一张的相关问题（2026-11-30 合并）

用户：「有些问题如果是同一个问题,或者比较类似的，你可以归纳在一起」。下面几个问题和本张是同一件事的不同面，原来各开了一张，现在并进来，各占一小节。

### 各项目里过期或自相矛盾的条目

- **性质**：项目自己的文件，对账时处理。
- **规则现在怎么写的**：通用块：项目的文字和通用规则不一致时以项目的为准，所以过期的项目条目会盖过新的通用规则。
- **出过的事**：
  - ceus `docs/conventions/reports.md` 第 15 行「Package the whole date folder」（2026-11-26 导致 6 GB 的 zip）；`layout.md` 第 10 行仍引用已撤回的日期决定。
  - hc_deduction `docs/conventions/experiments.md` 的旧派发门槛（Dispatch gate）和旧推送级别；`.memory/subagent-dispatch.md`「At most 5 sub-agents」、另一条记忆里的旧路径；接入遗留 issue 开了 18 天。
  - diffusion `docs/conventions/experiments.md` 第 9 条（训完取回并清理）和第 10 条（开发期不删服务器目录）相反；`layout.md` 第 22 行说没有的目录其实有了。
- **材料在哪**：`20261130-how-we-work-real-use-problems-reference/agy-records/findings.md`（表 A，第二轮第 3 点有原句）。
- **要定的**：逐条给用户看了再改（别的项目的文件）；放在这次大版本发布后的对账里。

## 调研材料放在哪（2026-11-30 分好）

这张 issue 的材料都在 `20261130-how-we-work-lessons-kept-only-in-project-memory-reference/`（不入 git），先看里面的 `sources.md`：它列出每个文件是什么。四份纵向报告整份搬进了各自的 issue；五份横向报告按小节摘了和本张有关的部分（`from-agy-*.md`），原件留在 `20261130-how-we-work-real-use-problems-reference/`。

