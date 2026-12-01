> 已解决（2026-12-01）：项目来这边记 issue 的范围删去一个特例（用户某个 skill 的问题，how-we-work 也算在内；D20261201-22）；教训和偏好留在项目里，照旧由这边读各项目来提升。遗留：各项目记忆的一趟完整对账（`docs/todo.md` B8）。 参考资料文件夹移到了 `archive/20261201/20261130-how-we-work-lessons-kept-only-in-project-memory-reference/`（不入 git）。

# how-we-work：项目里的规则和记忆：教训只记在一个项目里拦不住，过期的条目没人清

- **来源 · 日期**：2026-11-30 的真实使用调研（`20261130-how-we-work-real-use-problems-fixed.md`），由 main agent 从调研材料里拆出，一个问题一张。
- **性质**：规则的做法太慢或有空当。
- **规则现在怎么写的**：通用块 *How a rule grows*：学到的先进 `.memory/`，用过两次、换了 harness 也成立，再升进项目文件。
- **出过的事**：
  - 四份纵向的「纠正之后」一节结论相同：只写进一个项目的记忆或只停在 issue 里的，15 小时到两周内在别的会话或别的项目重演；同一场会话里 37 分钟后、11 小时后也复发过。只有进了通用规则并发布的那一条（提醒 `/goal clear`）之后没再犯。
  - 机器和环境的事实困在各项目里：服务器撤回了别的项目不知道，一个项目知道本机有 Windows 的 Chrome、另一个项目说了 11 次没有浏览器。
  - 反过来，一次性的应急被写成长期规矩（diffusion 把「不许用 nvidia-smi」写进记忆），用户：「有些一次性的东西，只是为了解决某一个问题而做的，没必要作为以后所有的规矩啊」。
  - 记忆在清理时被当成「通用块已经说了」删掉（编号不用汉字那一条）。
- **材料在哪**：`archive/20261201/20261130-how-we-work-wrap-up-declared-done-reference/v1-wrap-up/findings.md`、`archive/20261201/20261130-how-we-work-acted-when-asked-to-discuss-reference/v3-discuss-or-do/findings.md`、`archive/20261201/20261130-how-we-work-experiment-conclusions-overstated-reference/v4-conclusions/findings.md`（各自的「纠正之后」）；`archive/20261201/20261130-how-we-work-real-use-problems-reference/agy-claude-code/findings.md`（P7、P10）。
- **要定的**：跨项目都会遇到的教训怎么更快到通用规则；什么不该升。
- **状态**：已解决（2026-12-01），见文件开头。

## 归到这一张的相关问题（2026-11-30 合并）

用户：「有些问题如果是同一个问题,或者比较类似的，你可以归纳在一起」。下面几个问题和本张是同一件事的不同面，原来各开了一张，现在并进来，各占一小节。

### 各项目里过期或自相矛盾的条目

- **性质**：项目自己的文件，对账时处理。
- **规则现在怎么写的**：通用块：项目的文字和通用规则不一致时以项目的为准，所以过期的项目条目会盖过新的通用规则。
- **出过的事**：
  - ceus `docs/conventions/reports.md` 第 15 行「Package the whole date folder」（2026-11-26 导致 6 GB 的 zip）；`layout.md` 第 10 行仍引用已撤回的日期决定。
  - hc_deduction `docs/conventions/experiments.md` 的旧派发门槛（Dispatch gate）和旧推送级别；`.memory/subagent-dispatch.md`「At most 5 sub-agents」、另一条记忆里的旧路径；接入遗留 issue 开了 18 天。
  - diffusion `docs/conventions/experiments.md` 第 9 条（训完取回并清理）和第 10 条（开发期不删服务器目录）相反；`layout.md` 第 22 行说没有的目录其实有了。
- **材料在哪**：`archive/20261201/20261130-how-we-work-real-use-problems-reference/agy-records/findings.md`（表 A，第二轮第 3 点有原句）。
- **要定的**：逐条给用户看了再改（别的项目的文件）；放在这次大版本发布后的对账里。

## 开始做这一张（2026-12-01 夜，讨论中，没拍板）

**经过。** main agent 先提了按范围分四种去处（只管一次的不记；项目的进记忆和项目文件；所有项目的在 skills 仓库记 issue；机器的事实告诉用户），又把它写成以「A lesson lives where its next reader will look」开头的一版。用户：

- 「你看有没有更根本、更符合我们设计原则的思路？」
- 「不对不对……本身记在 memory，它是自动的嘛，然后memory提升到 reference 中，或者从 Conventions 提升到 reference.这个本身就是我们这个仓库要做的事情.还有一点，skills 那个问题本身就是 skills 相关的，你才提 issue。如果是提升相关的，你就留在原处，由我们这边的仓库主动去提升。我感觉你提这个 issue 是不是没有了解我们这个项目啊，还是说我的想法是错误的？你跟我讨论一下」
- main agent 随即改口成「一律由这边提升，不改规则」。用户：「但是我刚才看到你优化的那一段……其实我感觉也挺有道理的。反正我不确定怎么样，你综合看一下怎么去优化它。」
- 「包括像 worker 的事情，实际上应该确实要去提一个 issue 或者怎么样的。你不要我说什么就是什么，你要有自己独立的判断，自己去调研，然后再给我一份比较优雅的方案」（「沃克」是语音输入，记作 worker。）

**main agent 自己查的。**

- 规定：`how-we-work/SKILL.md` *An issue in the skills repository* 和 `how-we-work/common.md` *Guardrails*：项目只为两件事在这边记 issue（通用块或参考资料里把它带错的一句；用户某个 skill 的问题）；项目的规则要不要成为通用规则不归项目提，由这边读各项目（`references/maintaining.md` *Reconciling the projects*：时机是用户说的时候和每次发布之后）。
- 实际：这边约 20 张 how-we-work 的 issue 里，从项目的会话直接记过来的有 8 张（hc_deduction 3 张、`Hub/network` 4 张、ceus 1 张），内容大多是「how-we-work 这里没说到」或「说得不对」，都很快处理了；调研里唯一没再复发的那条教训（提醒 `/goal clear`）就是这样来的。
- 没有被记过来、拖了几周的：两个项目各自写了一套 Codex worker 的规矩；「给人读的留在 Claude Code」只写进了一个项目，第二天另一个项目照旧出事。这两件都不是谁的教训，而是 how-we-work 没有覆盖到的一类工作，项目只好自己写。
- 留在记忆里又在别处复发的那些，是行为上的教训，在一个项目里判断不了它在别处成不成立。

### 定了（2026-12-01 夜，D20261201-22）

main agent 的判断：这里是两类东西。how-we-work 本身的不足（说错了，或者某类工作它没说到，项目只好自己写一套），项目里看得出来，由项目来这边记 issue；项目里攒下的教训和偏好，在别处成不成立里面看不出来，留在原处，由这边读各项目来提升。现在的规定对后一类是对的；对前一类，原文把「带错的一句」单列出来，反而把范围说窄了。

改动只有一处，是删：`how-we-work/common.md` *Guardrails* 和 `how-we-work/SKILL.md` 里，项目来记 issue 的范围写成「for a problem in one of the user's skills, how-we-work included」。已提交，未发布。

其余随发布后的对账处理：各项目里过期、自相矛盾的条目逐条给用户看了再改；记忆里已经站住的教训提上来。

## 调研材料放在哪（2026-11-30 分好）

这张 issue 的材料都在 `archive/20261201/20261130-how-we-work-lessons-kept-only-in-project-memory-reference/`（不入 git），先看里面的 `sources.md`：它列出每个文件是什么。四份纵向报告整份搬进了各自的 issue；五份横向报告按小节摘了和本张有关的部分（`from-agy-*.md`），原件留在 `archive/20261201/20261130-how-we-work-real-use-problems-reference/`。

