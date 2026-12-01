> 已解决（2026-12-01）：通用块 *Who decides what* 九条变七条：*First judge* 并进「The user's words are a direction, not the final plan」；「The user decides」和「You decide the rest」并成以 owner 那句开头的一条（D20261201-18、-19）。遗留：「让讨论却动了手」和「该自己定的也来问」两个数，发布两周后重跑扫描时重数（`docs/todo.md` B7）。 参考资料文件夹移到了 `archive/20261201/20261130-how-we-work-acted-when-asked-to-discuss-reference/`（不入 git）。

# how-we-work：谁定什么的两头：只让讨论却动手了，该自己定的也来问

- **来源 · 日期**：2026-11-30 的真实使用调研（`20261130-how-we-work-real-use-problems-fixed.md`），由 main agent 从调研材料里拆出，一个问题一张。
- **性质**：主要是规则清楚而没照做；规则原文有两处小空当。
- **规则现在怎么写的**：通用块 *Who decides what*：「First judge what the message asks for. Asked to do something (「推送」「开始做」, a pick among options you showed): do it. Asked to look, think, review, research or discuss …: give findings and a proposal in the chat, and leave the thing asked about unchanged until the user decides.」
- **出过的事**：
  - 16 次：本仓库 7，diffusion 4，hc_deduction 4，ceus 1；Claude Code 14，Codex 2。代表：diffusion 11-24 一场四次（「我跟你说了很多遍了，我只是让你列计划」）；hc 11-23 把导师的话改进锚点文档，整场回滚；ceus 11-26 Codex 被问「为什么是放在archive下」就搬了 89 GB；hc 11-27 Codex 做得比同意的多，改了宿主机文件。
  - 10/16 次规则就在眼前。每次压缩后 `AGENTS.md` 会整份重新进上下文，所以不是压缩丢的；本仓库 11-17 是 37 分钟前刚被纠正、刚改过那条记忆又犯。
  - 做对的多得多：从给出的选项里选一个共 42 次，40 次判断对；明确叫停 35 次全没动。
  - 「a pick among options you showed: do it」真成为理由的只有 1 次（还在逐个定方案时用户答了第一问）；一半确认一半讨论的话（「A，第 2 点跟我讨论」）规则没说先后，1 次。
  - 差别最大的是用户那句话里有没有明确的「不要动」。
- **材料在哪**：`archive/20261201/20261130-how-we-work-acted-when-asked-to-discuss-reference/v3-discuss-or-do/findings.md`。
- **要定的**：那半句动不动（它 40/42 是好用的，main agent 倾向不动或只动极小）；其余 14 次是模型没照做，用户 2026-11-30 说过不为这种情况层层打补丁。
- **状态**：已解决（2026-12-01），见文件开头。

## 归到这一张的相关问题（2026-11-30 合并）

用户：「有些问题如果是同一个问题,或者比较类似的，你可以归纳在一起」。下面几个问题和本张是同一件事的不同面，原来各开了一张，现在并进来，各占一小节。

### 反方向：该自己定的也来问，以及来回摆

- **性质**：规则轻重不匀。
- **规则现在怎么写的**：通用块 *Who decides what*：「The user decides」列得很细；「You decide the rest, and say so afterwards」只有一句。
- **出过的事**：
  - 20 次：选机器、升级卡住的工具、论文的常规修改、明显该保留的东西，都拿来问。用户：「机器并不是要紧的事情，这种就不用管」「这种问题你应该就直接升级呀，不需要问我的」「这种都是要你自主做的」。
  - 5 组来回摆：刚因为乱动被纠正就什么都问；刚因为多问被说，60 秒后就不答问题直接大干。
  - 两个项目（本仓库、hc_deduction）已经用「You are the owner and long-term maintainer… its design is up to you」盖过了通用块的「设计归用户」；本仓库随后又补了「重要的变动要和用户一起定」。
- **材料在哪**：`archive/20261201/20261130-how-we-work-acted-when-asked-to-discuss-reference/v3-discuss-or-do/findings.md`（第四节）；`archive/20261201/20261130-how-we-work-real-use-problems-reference/agy-claude-code/findings.md`（P10）；`archive/20261201/20261130-how-we-work-real-use-problems-reference/agy-records/findings.md`（P7）。
- **要定的**：和「讨论被当成开工」是一段规则的两头，要一起看那一段的轻重，不能只往一边加。

## 开始做这一张（2026-12-01 晚，main agent 的梳理，没拍板）

用户在排好的优先级里选了这一张：「先做第一张」。main agent 读了这张 issue 和调研报告 `…-reference/v3-discuss-or-do/findings.md` 的事件总表、「做对与做错的差别」「根因」三部分，其余部分没有读。

**先看规模。** 1,547 条用户消息里，让讨论却动了手 16 次，反过来该自己定的也来问 20 次；做对的是绝大多数（明确叫停 35 次全没动，纯讨论 257 次没动，明确让做 75 次直接做，选项里选一个 42 次对 40 次）。所以这一段规则整体是好用的，不该重写。

**拆成两件互不相干的事。**

1. **这句话是让我做，还是让我说。**（16 次）
   - 10 次是规则就在眼前、模型没照做。用户说过不为这种情况打补丁，不加规则。
   - 规则真有空当的只有一种：一句话里又同意又带疑问（「选 A，第 2 点跟我讨论」；2026-12-01 这场会话里的「改，但是我感觉这句话的限制是什么？」又出现三次）。
   - 做对和做错差别最大的是用户的话里有没有明确的「不要动」。也就是说，现在是靠用户多说一句来兜底。
2. **路上遇到的事，归谁定。**（20 次多问，5 组来回摆）
   - `how-we-work/common.md` *Who decides what* 里「The user decides」列了九项，「You decide the rest」只有一句；被多问的都是小事（选哪台机器、升级卡住的工具）。
   - 两个项目（本仓库、hc_deduction）各自写了「你是这个项目的 owner，设计归你」盖过通用块里「设计先给用户定」那一项。同一条规则被两个项目盖过，说明该改的是通用块那一项。

**main agent 的想法（没拍板）。** 第 1 件在 *First judge what the message asks for* 一句里动两处：把「带疑问的同意」列进「只说不动」的那一类；把结尾「拿不准就问一行」换成「拿不准就按只说不动处理」（多问一行本身就是第 2 件里的毛病，而说错的代价比多等一轮大）。第 2 件另谈，先不提改法。

### 用户对两版改法的反应（2026-12-01 晚，讨论中）

- 第一版（往「只说不动」的清单里加「带疑问的同意」，把「拿不准就问一行」换成「拿不准就按只说不动」）：「但我感觉如果现在这么做的话，我感觉有点绕了，你懂吧？你去读一下Writing for agent以及Prompt audit.」
- 第二版（两张清单换成一个定义加一个默认：「Act on a go-ahead; answer everything else」）：「我感觉本身就好像不是很应该去约束他。你看一下怎么去做才好，就按照刚才说的那样，点中的设计理念」

main agent 的理解：这一句不该是一条管住 agent 的规定（哪些话算做、哪些话算说），而该是让它能自己判断的背景，照 `how-we-work/common.md` 的 *Context over control*：给出全貌和理由，怎么判断归 agent。它缺的背景是：用户常常是边想边说，一句话可能是想法、疑问或问题而不是指令，要看过 agent 的看法才定；早动手的代价是回滚，先回答的代价是多一轮。

### 第 1 件定了（2026-12-01 晚，D20261201-18）

又经过两版：背景那一版的前半句用户满意（「前面这句话我还挺满意的」），后半句讲代价，用户要它直白、正面；改后用户指出这和「我的话是方向」是同一个点：「这个点其实和我之前说的一点一样：我说的话常常是方向，而不是最后的定论。我经常会要求你来和我讨论，然后再确定最终的方案，而不是说我说一句话，你就把它当做一个确定的方案.」于是并进下一条。用户：「我感觉这样好很多」「可以写进去」。

写进 `how-we-work/common.md` *Who decides what* 的是：*First judge what the message asks for* 整条去掉；下一条以「The user's words are a direction, not the final plan. They often think aloud: a message may be a thought, a doubt or a question and not an instruction. Give your view, settle the plan with them, then make the change.」开头。已提交，未发布。

**还剩第 2 件**：路上遇到的事归谁定（多问 20 次；「The user decides」九项对「You decide the rest」一句；两个项目盖过了「设计先给用户定」那一项）。没开始谈。

### 第 2 件也定了（2026-12-01 晚，D20261201-19）

`how-we-work/common.md` *Who decides what* 里「The user decides」和「You decide the rest」两条换成一条，以用户给的话开头：「You are the owner and long-term maintainer of this project, and its taste and design is up to you. The big direction and the key decisions are settled with the user: a key decision changes where the project goes, reshapes what it builds, or cannot be undone. The rest you decide and do, then say in a line what you chose and why. Asked to fix or tidy one thing, change that thing; list what else looks wrong.」经过和用户的原话在 D20261201-19。已提交，未发布。

这张 issue 的两件都改完了。发布后要做的：对账时删掉本仓库和 hc_deduction 各自写的 owner 那句；两周后重跑扫描，看「让讨论却动了手」和「该自己定的也来问」两个数。

## 调研材料放在哪（2026-11-30 分好）

这张 issue 的材料都在 `archive/20261201/20261130-how-we-work-acted-when-asked-to-discuss-reference/`（不入 git），先看里面的 `sources.md`：它列出每个文件是什么。四份纵向报告整份搬进了各自的 issue；五份横向报告按小节摘了和本张有关的部分（`from-agy-*.md`），原件留在 `archive/20261201/20261130-how-we-work-real-use-problems-reference/`。

