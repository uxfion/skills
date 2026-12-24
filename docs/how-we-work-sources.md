# how-we-work: where the common rules came from

The common rules (the block, `how-we-work/common.md`, and the references under `how-we-work/references/`) were distilled from what the user said and from what went wrong in the projects. The rule text is what is followed. This file is consulted in three cases: before changing a rule, to see what it was made from; when a rule's reach is in doubt; when a rule may have drifted from what was said.

## Three sets of rules, three sources files

This repository is the place where how-we-work is written, and it is also a project that uses how-we-work. So three sets of rules meet here, each with its own sources file:

| Rules | Where the rules are | Where their sources are |
|---|---|---|
| The common rules, the same in every project | this repository's `how-we-work/common.md` (the text of the block in each project's `AGENTS.md`) and `how-we-work/references/*.md` | this file |
| The design principles for building skills | this repository's `docs/design-principles.md` | this repository's `docs/design-principles-sources.md` |
| One project's own rules | that project's `docs/rules.md` and `docs/conventions/*.md` | that project's `docs/rules-sources.md` |

This repository's own `docs/rules.md` belongs to the third row: sources for it go to this repository's `docs/rules-sources.md`.

## Entries

Grouped by the file a rule stands in, then by its section; an entry moves with its rule.

- **The rule's leading words**, as the rule text has them: search this file for them.
  - The user's words, verbatim, in 「」, with the scene in a few words before them where it is known.
  - `Incident:` what happened in a project, where that is what the rule was made from.
  - A date where a record gives one; the id of a decision or an issue where that already holds the exchange.

Words a rule has the agent recognise or use (the phrases that switch an unattended run, example messages, a placeholder in a template) are part of the rule and stay in it.

When a rule is added or changed on the user's word, their words go here in the same change.

## common block

The block quotes the user only where the words are content of a rule (example messages, the phrases that switch an unattended run). The exchanges it was made from are in `docs/decisions/` and in the archived issue `docs/issues/archive/20261110-how-we-work-fixed.md`.

### The block as a whole

- **The five sections: Ownership, Before you start, Working with the user, Doing the work, Maintaining the project** (D20261222-8)
  - 2026-12-22: 「我觉得整个 section 的结构需要设计一下。要给模型、给 harness 建立一个归属感，让它有这个责任」; of the old first headings: 「你就是要你带入到把这个文件作为各个项目的 agents.md。在项目的 agents.md 里，你不会上来就说"how we work"，然后再说"who decides what"，你肯定要把重要的归属问题放在前面去讲」
  - "You own the outcome" and what it takes: Anthropic's *How the Claude Code team does code review* has "Owning the outcome" (there of the person who ships); the prompt audit asks that an identity line comes with its quality bar.
  - 2026-12-22: 「我们这么在意、这么去打磨 common 块，实际上它和 claude.md 完全是同一级别的。你就把它当做 claude.md 去看待，然后去全面地优化它」, naming *Rethinking Claude Code best practices*, *Unhobbling agent harnesses* and *A practical guide to shipping with Claude Code* as what to hold it against, with the official docs.
- **On the way, give a short update when you start a major new part, change your plan or launch something slow** (D20261222-8)
  - Anthropic's words, *Prompting Claude Opus 5.6*, *Ask for progress updates*.
- **What stands in it** (D20261222-5)
  - 2026-12-22, asked whether the block would meet what the official docs ask of an instructions file: 「我想知道，通用快以后会变成 agents.md，是否符合官方最佳实践或者官方文档里面的要求？或者说，它里面的叙述是否是最优的？」; 「实际上就是和CLADUE.md同级别」; of the lean draft: 「可以，用精简稿换掉，记得对照四原则再过一遍」

### Doing the work (*Principles*, then *How the work is done*, until 2026-12-22)

- **Check in proportion** (D20261222-4)
  - The first three sentences and the second round are from Anthropic's Opus 5.6 guide (`claude.dev/blog/getting-the-most-out-of-opus-5-6`), the evidence with the result from Claude Code's best practices. The user's leaning is under the next entry.

- **Take the simplest approach that meets the task, by the lightest means that settles it** (in *Efficient and elegant*; D20261130-12; until 2026-12-22 "The work is held to the same standard as what it builds", as still in `docs/design-principles.md` §4)
  - 2026-11-30: 「尽量只做必要的检查吧。有一些明显不是必要的，或者直接看 HTML 就能解决的，就没必要全部做。我是担心有些 Agent 会曲解，导致所有的都要渲染一遍，这样的话就很浪费，也没有必要」; 「如果有一些用轻量工具（像 jq、rg 或者 Python 解析器之类的）就能解决的问题，就没必要上重的工具去渲染，能用简单的方法解决的，那肯定用简单的方法解决这应该是一个思路，都是通用的。」

- **A long job is waited on by a script** (in *Scripts for the certain*; until 2026-12-22 "Waiting on a long job is one such step"; D20261208-2)
  - 2026-12-02, in a project where subagents had stayed alive around training runs: 「等待不该让subagent去等，要转换为脚本去查，不然太浪费token了，脚本不是可以检查，然后结束后给你通知这个工作流吗」「把对应的subagent如果处理完了收尾关掉，留脚本监控」
  - 2026-12-03, same project: 「Sub agent不应该是执行一些长时间等待的任务，特别像训练那种。只要耗时变长，就一定要变成脚本监控，然后事件触发。」; the rest of that day's and the next day's words are under training-servers, *Watching*.
  - 2026-12-08, in this repository, on the brief for this change: 「我记得这个我当时讲得很清楚，当时给的指令很清楚，具体怎么做也很清楚。你这个应该能自己和advisor去判断优化，然后做好。去做吧」
  - The script named in the sentence (D20261208-3), 2026-12-08: 「另外，我有一个问题啊，就是脚本要不要写一个通用的」「按照我们的设计原则，这个东西应该是要存一个脚本的，因为很多场景会用到。但是要注意一点，就是要足够通用。」「另外一点仅作通用的部分，不通用的部分让agent自己来」; where it lives: 「我是让你放在 HWW 下的，但是是放在 HWW 的 script 下面，不是用 HWW.py」.
  - How custom monitoring connects (D20261208-4), 2026-12-08: 「如果Agent客制化的话，是否对接得比较完善优雅？有很多时候还是挺客制化的一些东西」; then 「一开始我在其他项目中也经常说的脚本监控、事件触发。确定的事情就用脚本做，不确定的事情让 Agent 或者让 Agent 自己写对接的程序。」

- **Check a conclusion against its evidence before it goes out** (in *Check in proportion*; until 2026-12-22 "Before you hand work over, check it once more", in *Look, understand, then trust*; D20261201-21, D20261222-4; the survey is in the issue `docs/issues/archive/20261130-how-we-work-experiment-conclusions-overstated-fixed.md`)
  - Incident: across the projects, nineteen conclusions were reported stronger than their evidence; none had been checked again before it went out, and in one session a single review caught seven such places in seven minutes.
  - 2026-12-01, of a rewrite of *Review before it counts* that opened with its reason: 「其实有一点像修修补补的感觉了」「你说的话不直接，绕弯」; of a second, with the four moments in a row: 「Review before it counts 这个也有问题，我感觉还是在绕。你看一看有没有更直接、能解决更根本问题的方法」
  - *Review before it counts* stood as a principle of its own until 2026-12-01; so did three sentences at the end of *Look, understand, then trust* (the user checking a result themselves, a faulty shared step, a negative from one method), the last two of which the experiments reference has.

### When to read what

- **Before work of a kind below starts, work you hand over included, read its reference whole** (until 2026-12-22 "Work of a kind listed below is done with that kind's reference read"; D20261130-14; the issue `docs/issues/archive/20261126-how-we-work-references-not-read-at-trigger-fixed.md` has the survey and the earlier drafts)
  - 2026-11-26, in one project: 「我总感觉 reference 里面的东西根本就不会去读一样，不知道是约束不力还是有什么问题，总感觉没上一个版本触发得那么好用。」
  - 2026-11-30, on what may be used: 「因为我不是很想把这个东西做得很重，你懂吧？要符合我们的设计理念。我不想用工具或者用什么去约束它，因为现在约束了，换个模型还不一样的。」
  - 2026-11-30, after three drafts that each added a mechanism: 「你看一下怎样优化触发才是比较高效且优雅的方案」「根据三个原则重新考虑思考一遍」; then, shown the audit of the section's own text: 「你自己判断评估优化吧，交给你了，我相信你的能力和品味，迭代优化吧，记得要用三原则」

### Ownership: what is asked first (2026-12-22 *Guardrails*)

- **You are encouraged to take local, reversible actions …** (D20261222-7)
  - 2026-12-22: 「你按照官方的去优化吧，官方的说法、官方的表述，而不是我们现在这样处处设防。」「实际上现在 harness 包括模型本身做得就比较好了，我觉得没必要过度去拦截。」「你还是要根据官方最佳实践或者官方的博客、一些文档来的。因为我比较赞同官方的说法」
  - Anthropic's words: "You are encouraged to take local, reversible actions like editing files or running tests, but for actions that are hard to reverse, affect shared systems, or could be destructive, ask the user before proceeding" (*Prompting best practices*, *Balancing autonomy and safety*, written for Claude Opus 4.6); "report minor side effects instead of stopping" and "If the user knows and still says to go ahead, do it" (*Prompting Claude Opus 5.6*). The actions are named one by one because the prompt audit asks that of an approval rule.
  - Wide uninstalls and configuration changes wait, a small tool does not: the user's words of November on unattended runs, 「如果这些东西能撤销，或者说不那么重要，只是安装一个小工具，那倒是可以的；但如果大面积地删除、卸载那些，更改很多配置，那确实不行」. They now hold for every session, in place of the preview before each install (2026-10-09).
- **To gauge the spend before a large batch** (D20261222-7)
  - Anthropic's words: "To gauge the spend before committing to a large task, run the workflow on a small slice first" (*Workflows*, *Cost*).

### Git

- **Commit at milestones on your own (a settled spec, a piece of work finished and checked); between milestones, changes wait staged** (D20261208-12, -14)
  - 2026-11-01, in the skills repository, after 12 commits for one feature: 「我记得我之前说的是 commit at milestone。如果你实在怕会丢什么内容的话，你就用 add 的命令嘛，一批批或者一部分一部分地 add 就行了」; 「还有一种方式我记得是 git stash…没必要稍微修改一点点东西就提交」; of how many: 「也不是一定要按照我说的两个提交，你反正根据实际情况来吧。就是尽量少一点，但是要保持 At milestone」
  - 2026-11-30, in the skills repository, after 62 commits in one day, most of them one note each: 「我感觉git commit有点爆炸了，你看有哪些是可以合并的，你就合并起来。今天就直接产生了六十几个，有点恐怖」
  - 2026-12-05, in another project, after 37 commits in one day: 「在 AI 开发的过程中，commit 次数要稍微减少一点。因为我感觉你时不时就会提交一下，导致 commit 数直接爆炸。有些内容也不应该作为一个独立的提交，你懂我意思吧？建议在达到里程碑（commit at milestone）时再提交。如果在开发过程中（比如在一个 session 内），不要频繁去 commit，要善用 git add 把一些东西先存起来，而不是直接提交。」; 「因为我在其他项目中也经常遇到有一堆 commit，实际上是可以合并压缩的。只不过在开发的过程中，就习惯性地那样操作了，但实际上我也说过，应该是 commit milestone。」 That project wrote 「一件事做完、检查过，才提交一次」 and 「一次提交只收一件事」 into its rules the same day. (The 37 and the 62 are counts from the sessions; both days were merged on the user's word, so `git log` no longer shows them.)
  - Until 2026-12-08 the sentence read "(a settled spec, finished and checked work); small edits ride with the next milestone": it named no place for the changes between milestones, and every finished step read as a milestone.
  - The same day, before release, the sentence also said "one piece to a commit … go into the commit of the piece they belong to" (added by the main agent, not the user's). Walked through with the new to-do rule it made shared record files and each small item want a commit of their own; shown the walk-through, the user: 「可以的」, and the clause went (D20261208-14).

- **"Wrapped up" is said after it was checked** (D20261130-15; the survey is in the issue `docs/issues/archive/20261130-how-we-work-wrap-up-declared-done-fixed.md`)
  - Incident: in one project, 2026-11-27, `git status` piped through a filter hid 46 untracked experiment directories, and the user was twice told the tree was clean. The user: 「我刚才去git status看了一下，为什么工作空间有那么多未提交的？」「我记得我在compact之前问你有没有收尾干净，你说已经收尾完毕了」
  - Incident: in another, 2026-11-26, a session ended with 1,304 paths uncommitted and 89 GB left on a training server. The user: 「训练服务器上的产物都取回了吗」「完全不按照我们的规则和hww来」
  - Until 2026-11-30 the list stood only in one cell of the unattended reference's table.
  - What still runs, and whether the session can be closed (D20261224-5): in the month before 2026-12-24 the user had to ask it themselves in four projects and all three harnesses. 2026-12-24, in this repository: 「你记录好了吗？我是否可以换一个session继续工作？」

### Ownership (until 2026-12-22 *Who decides what*)

- **The user often thinks aloud** (until 2026-12-22 "The user's words are a direction, not the final plan"; D20261201-18; the survey is in the issue `docs/issues/archive/20261130-how-we-work-acted-when-asked-to-discuss-fixed.md`)
  - 2026-12-01, after the main agent had changed rule text on a reply that carried a doubt: 「我发表一句话以后，如果有一些疑问什么的，我都是要求你先跟我讨论，然后我确定后再改的。你为什么是先改然后再跟我讨论？顺序错掉了。」
  - 2026-12-01, of a draft that added a case to the rule's lists: 「我感觉有点绕了，你懂吧？你去读一下Writing for agent以及Prompt audit.」; of a draft that defined a go-ahead: 「我感觉本身就好像不是很应该去约束他。你看一下怎么去做才好，就按照刚才说的那样，点中的设计理念」
  - 2026-12-01, of "The user often thinks aloud. A message may be a thought, a doubt or a question and not an instruction": 「前面这句话我还挺满意的。但是后面我感觉又有点绕了，你说你需要说的直白一点，然后为什么是去说代价，而不是直观的说正面的事」
  - 2026-12-01: 「这个点其实和我之前说的一点一样：我说的话常常是方向，而不是最后的定论。我经常会要求你来和我讨论，然后再确定最终的方案，而不是说我说一句话，你就把它当做一个确定的方案.」
  - "First judge what the message asks for", with its two lists of example messages and "Unsure which: ask in one line", stood as a rule of its own until 2026-12-01.

- **What a tool can do is read from its docs before it is tried** (in *Facts are looked up, not asked*; D20261123-7)
  - 「你应该去查相关文档，而不是硬试错」
  - Dropped by oversight in the rewrite of 2026-12-22 and put back the same day, after a fresh subagent's review.

- **You are the owner and long-term maintainer of this project … Make routine judgment calls yourself** (D20261201-19)
  - Incident: across the projects, things that were the agent's to decide were put to the user about twenty times (which machine, a tool that needed an upgrade, routine edits to a paper). The user then: 「机器并不是要紧的事情，这种就不用管」; 「这种问题你应该就直接升级呀，不需要问我的」; 「这种都是要你自主做的」
  - Earlier, of a literature survey: 「反正大方向是我决定的，在合理的时间点停下来和我讨论，小方向你自己决定。」
  - 2026-11-30, in the skills repository: 「这是你自己的项目，你要对自己的项目负责，我只是一个过客，重要的事你要自己权衡利弊，然后让我知道即可，关键决策和我探讨一下」
  - 2026-12-01, asked whether "big direction and key decisions with the user, the rest decided by the agent and reported" was the right reading: 「对的，是这样子。」; of a first draft with four groups in a list: 「我觉得还是不是很舒服，你可能要用 writing for agent 和 prompt audit 重新再优化一遍，但是目前方向是对的。」
  - 2026-12-01: 「另外，其实我还想加一点，就是把项目的归属感交给你；"You are the owner and long-term maintainer of this project, and its taste and design is up to you."就是这句话.你看一下怎么安排比较合适」
  - 2026-12-01, of the two closing sentences the rule had carried ("A scope granted for a task covers its later steps. Tidying touches what the latest instruction named; what else looks wrong is listed."): 「这句我没太理解，你想表达什么？」 The first went; the second was said plainly.
  - "The user decides" (nine items) and "You decide the rest, and say so afterwards" stood as two rules until 2026-12-01.

- **Tell the user what you changed and why** (D20261222-6)
  - Anthropic's words: "tell the user what you changed and why", "don't quietly narrow, widen, or swap it" (the `claude-api` skill, `shared/model-migration.md`). *Prompting Claude Fable 5.2*, *Say who owns the code*, has the ownership sentence nearly as the user gave it ("of this codebase, and its design is up to you") and what it does in their testing: duplicated code merged in about 75 percent of runs against under 10, changes nobody asked for, many of them tests and documentation, 70 to 80 percent more output tokens, now and then a change in how an existing feature behaves, and a closing summary that "often left out small changes, so review the reported diff". Each of the three rules answers these: tests and documents only where needed; a change in behaviour said before; the rest taken from the diff.
  - 2026-12-22, of the ownership sentence, which stays word for word: 「实际上我是做了一定的优化的」「我觉得是固定住了」; 「针对我们担心的点或者官方的一些代价，如何全面地组织一下」; only that sentence is fixed: 「我只是让你固定第一点的前半句，后面都是我们慢慢不断优化上去的」
  - 2026-12-22, why it opens the block: 「我觉得这个东西要提到最顶上去说。因为我还是希望模型包括 harness 都是有一定的自主性的，而不是任何一处细微的东西都让我过、都让我决定。我说的都仅仅是方向。」 Two sentences there are Anthropic's: "Give context and direction, then trust Claude to figure out the details" (*How Claude Code works*, *Delegate, don't dictate*) and "Make routine judgment calls yourself, and check in only when different readings of the request would lead to materially different work" (*Prompting Claude Opus 5*).
  - 2026-12-22: 「其实我觉得还是要偏向你是项目的主人，但你自己去分析一下吧。我并不是偏向只让你改，实际上只是想让你在改之前或者改之后跟我同步一声就行了，懂吧？我根源担心的点不在于让你改」
  - It took the place of "Asked to fix or tidy one thing, do that … list it at the end and leave it alone", which was the main agent's sentence, not the user's, last worded as in Anthropic's Opus 5.6 guide.
  - Incident: the same day, asked only to change the global instructions and sync them, the main agent went on to the design principles unannounced: 「为什么你刚才突然间就开始弄设计原则了？」

- **Gone since 2026-12-22: "Before an important decision, talk it through with the advisor"** (the user: 「advisor 已经被 deprecated 了，所以我们未来应该会关掉 advisor」; D20261222-3, -4. The rule's own: D20261207-1, -2; the issue `docs/issues/archive/20261205-how-we-work-advisor-before-not-only-at-hand-over-fixed.md` has every quote found in the projects, by date)
  - 2026-09-25, in another project, the rule's first form: 「终审有点事后补救的感觉，应该是在一开始设计方案的时候给出一个方案，然后让 advisor 去审」
  - 2026-11-17, network: 「关键节点记得问advisor，不要先动手了后问」; 2026-11-25, diffusion: 「不要一件事情决定了做完了再去问 advisor事后补救」
  - 2026-12-05, network: 「你和 advisor 一起商讨出最好最优雅的一个方案」; 「具体实现细节……是你自己去和 advisor 一起商讨出来的。重大决策，重要的决定或者方向什么的，是让我来决定的呀」; 「你和 advisor 一起商讨交流或者反复沟通的过程，应该要写到 agents.md 里面」
  - 2026-12-07, here, after a side agent noted that every call hands the advisor the whole conversation: 「也不是无限制地全部让他整段对话从头读一遍。是真正的你的困惑点，或者你觉得可能做得不好的地方，advisor 会给你更好的意见；以及那些关键的技术点，你可以跟他讨论一下，看一下他的 opinion」
  - 2026-12-07, of a draft that listed three kinds of point: 「我怕你这三点会限制得太死。实际上我们的原则是，在做重要关键的决策之前去商讨交流一下，完成后验收。交流是否需要体现？因为交流可能是多轮的，多轮协商下来，确定一个相对较好、较优雅的方案」; of a sentence on briefing the user: 「有点啰嗦啊？有没有必要？」
  - 2026-12-07, after the main agent had brought the advisor finished drafts and asked whether they were right (D20261207-2): 「我觉得，实际上它并不是一个审稿的任务，它是一个探讨的任务，就像我和你一起沟通的这种感觉.你一定要避免陷入根据你问的问题去审.这其实并不是我们想要的，我们其实是想要另一种思路，或者说模拟我和你探讨的一个过程.探讨是相互的，可能是你反驳我，我反驳你，我觉得这里哪里不对。这并不是一个顺从或者顺着问的逻辑.」; then: 「我说探讨这个思想以及我补充的，不仅仅是这次要做，也对于advisor 的内容」
  - Incident: in network, 2026-12-05, a rule on masking secrets was rewritten before any consultation and reached another machine; the advisor, asked afterwards, had it redone.
  - From 2026-11-10 to 2026-12-01 *Review before it counts* named the moments before which work was reviewed (a design going to the user, a costly run, a change to rule text, calling a task done); it was folded into *Look, understand, then trust* (D20261201-21), which kept only the check before hand-over.

### Subagents

- **Subagents pay off for … A worker is a harness session started through Herdr, used when the user names one** (D20261201-3, D20261222-4)
  - The first sentence is Claude Code's (`best-practices`, *Know what subagents cost*). 2026-12-22, of a draft that sent less to subagents and one that ruled on every case: 「有一些东西就应该交给 sub agent 去做，让 sub agent 反馈你一个结果，不要污染你的上下文，比如那种过程很吵、查日志之类的东西」; 「如果默认情况下，你就正常去派 sub agent 行了。如果我提示说用量比较紧张，那你就自己干。我不希望太过于干预」; 「你觉得有必要像这样 1、2、3、4 这么分清楚分得那么细吗？」
  - Of skills that send every item to a subagent, which the main agent wanted to level to the general rule: 「这个 skills 中派 sub agent 应该是他们自己去做的，你觉得有必要去统一吗？因为我觉得他们那边规定，把活一律派给 sub agent 也是有道理的」
  - 2026-12-01, of a table of defaults per harness: 「默认还是和 harness 同一套，用 harness 自带的那个 sub agent。因为他这样是原生的工作最衔接的时候，一般都是用这个。然后除非我指定说subagent用 codex/agy worker 来做。」
  - 2026-12-01: 「我不是很希望会阻塞任务的进行，有时候如果我没有回的话，就是做的默认一套」
  - What a subagent is for, and "its report is a lead", stood here until 2026-12-01 (D20261201-6): 「sub agent 这个概念harness本身就理解，你去说明它有什么用，要不要去掉？」; then 「删」.

### Working with the user: words (until 2026-12-22 *Words*)

- **A label is a digit or a Latin letter** (D20261130-8, D20261222-4)
  - 2026-12-22, of the words "never 甲乙丙" in the rule: 「甲乙丙这个是不是没必要提到了？」
  - 2026-10-29, of options named 路一/路二: 「之后别再用这种路x的表达了，很奇怪，要么就123 ABC 方案x」
  - 2026-10-31: 「不要用甲乙丙，我讨厌这种选项。用 1、2、3、ABC、小写 abc、罗马数字都可以，但不要用中文」
  - 2026-11-30, after a list grouped 甲 to 戊: 「你成功踩到了雷点，我之前说过，不要用中文的序号.全部改掉」
  - 2026-11-30, on the draft of the rule: 「还有小写的字母也可以用。正式的中文文档倒是无所谓，可以用一二三，但是甲乙丙一般都不会用，还有一点，本身它模板里自带了一些中文的序号表达，你就沿用它模板里的」
- **Say main agent, subagent (worker) and user** (D20261201-3, -6)
  - 2026-12-01, of a design that mixed the two: 「我们还可能要区分一下，到底什么时候用 subagent，什么时候用 worker。你懂吧，就是用一个专有名词指代一件事情或者一个东西。不然的话，整一个都混在一起了」
  - 2026-12-01: 「经由herdr去操作的都是worker」; 「然后worker一切都是指通过herdr出去的。」
  - 2026-12-01, of the draft that wrote "a subagent or a worker" each time: 「我觉得在一开始就要讲清楚，subagent 和 worker 就是同级的。我现在感觉你可以把它分开了，导致你的文本利用率不高. 直接subagent (worker)这样不就行了吗？他们本来就是同级的呀.」
  - 2026-12-01, of 「派个 agent」 read as a subagent: 「可以，我觉得这样是合理的。主对话这边一般都是 main agent、main thread、主对话或者对话框。」; of the Chinese phrases the draft carried as examples: 「这种我感觉就用英文就好了，不然的话加个中文很奇怪，而且也不是特殊的中文触发词。」
  - Harness names in full, the short form only as the command (D20261201-4): 「要么都用简称（比方说 claude code, agy, codex 都是小写的），要么就是全称 Claude Code, Antigravity, Codex.」; of the full names: 「按照你的方案」
  - 2026-11-30, of the Chinese word the sentence carried until then: 「你不觉得突然出现一个中文的用户很奇怪吗？不应该改成user吗？」

### Records

- **An issue is logged when the problem comes up, from what is already in hand** (D20261222-4)
  - 2026-12-22, after the main agent had scanned six projects for the background of an issue it was only to note: 「这种东西，你只要记下我说的方向就行了」; 「有时候你可能只给一个方向记在 issue 中就行了，不需要去大费周章把所有的上下文都帮他找出来，那整个污染了我们自己的任务」

- **A correction that a rule here already covers needs no note** (D20261224-15; the main agent's, from reading all the projects' memories)
  - In two projects 27 memory files each restated the common rules or contradicted their newer text, since each correction had been written down beside the rule it repeated.
- **`docs/servers.md` is rewritten, not appended to** (D20261224-15; the main agent's): in three projects it had become a dated log, 65K characters in the longest.

### From the projects' sessions, read 2026-12-24 (D20261224-4)

- Every message says what it is about in words the user knows; a question opens with its scene: some twenty times they did not follow. 2026-12-16, diffusion, of a status line with the work's own labels: 「感觉像你造了某种词一样，你需要优化一下表达」; 2026-11-20, network, of a choice put without its scene: 「我没看懂，你这个问题在问什么东西？」.
- Their words give a direction: 2026-12-05, network, 「你别我说什么，你就全部导向一个极端……我说的话仅仅是一个 direction（方向），而不是具体的做法」; 2026-12-24, twice here. A practice they reject is taken out whole: the development set (under maintaining).
- What the goal or a settled direction covers is not asked: 2026-12-18, diffusion, 「这点你不是能和advisor讨论出来的吗？为什么还要我决定？而且我们方向都定了呀」.
- A run on a free card is not asked for: 「空下来就跑呀，为什么还要等我确认？」.
- Only the words that settled, required or corrected something are recorded: 2026-12-21, diffusion, 「有些不重要的原话没必要记录」.

## experiments

### One line of work, one directory

- **A smaller copy made to save cost**
  - Incident: in one project a request to save cost was read as "open smaller copies" and produced many directories; by that project's notes, the user had asked to let the running units finish and hold the rest back until cost allowed, all in the same experiment.
- **The README gives an agent that was not there the whole of the experiment … in English**
  - In one project, 2026-11-27, of experiment folders written in Chinese: 「注意，实验里的不是我读的，所以按照 language by audience 应该是英语」「主要是你Agent读的」
  - 2026-11-30, in the skills repository, choosing English for every project: 「因为具体到 experiment 下面，我其实基本不会去翻实验的 readme，因为我大部分时候是直接和你对话，我会让你跟我复述一下或者简报一下。所以实验这一块我确实没有读的，那确实应该用英语。我记得当初设计 实验README，就是为了让你(agent)更快地掌握这个实验到底做了什么，结果是什么，结论是什么等来设计的。让你对实验有一个大致的全貌。」 (D20261130-7)
  - The same day, on its reach and on what it holds: 「注意是实验的 README，项目的 README 我有时候还会看的。还有一点，怎么跑、怎么运行之类的，都应该需要将清楚，就是和实验相关的，任何有助于快速让 Agent 上手了解这个实验的内容等等」 (「将清楚」 is voice input for 讲清楚.)
  - Until 2026-11-30 the reference said the user reads the file, gave the example in Chinese, and the example had no heading for how the experiment is run.

### Environment and upstream code

- **Each experiment owns its environment**
  - 「你新建一个环境代价也不大啊，你只要确定了 pyproject.toml 就行了，其他都非常快」
- **`repos/<repo>/` is the reference copy … It is not pinned**
  - 「Repos也不一定一定要去锁吧，为什么一定要锁定呢？它更新了，你也可以pull下来嘛」
- **Upstream code has two copies with two jobs**
  - 「repo 中留一份，experiment 留一份，experiment 那份可以自己改」
  - 「不要去动上游的东西」
- **Weights stay with the code that uses them**
  - 「本身权重就是在 repos 里面或者在 experiment 里面，为什么你会单独把所有的权重放在一个位置呢？」

### Run records

- **Every run writes `runs/<YYYYMMDD-HHMM>.json`**
  - Incident: one project had to write an early run's model down as "presumed, no written evidence".
  - "Commit before a run whose result will be reported or compared" stood here until 2026-12-01 (D20261201-5): 「我感觉提交这个东西就直接是交给 commit at milestone，而不是说你一个小任务跑之前都要提交一次，那 commit 不就爆炸了吗？」; 「为什么跑实验或者运行这一次，一定要把跟提交 commit 提交号相关的内容都弄上？不相关也没关系啊，只要咱们在验证里面做好整理就行了。」
  - The same day, of the three places the reference still tied to a commit (the record's `repo_commit` and `repo_dirty`, "Committed before the run" under *What will count is written before the result exists*, "committed first" under *Frozen before any held-out result is seen*), which the main agent had kept and asked about again: 「我不知道为什么你要死扣着这个结果前的提交，或者说，某一个实验就要提交一次，我们不太理解。我们之前好像讨论过呀，我说我没给你答复吗？」 All three went (D20261201-7).
- **Whatever can change under a comparison is recorded per run**
  - Incident: one harness updated itself in the middle of a campaign, and the change could be dated only from file times.
- **Training is resumable**
  - After a run was lost: 「你要记住，以后这种训练的都需要有断点续训」

### Before a run

- **The base first**
  - After a large batch of model runs on a base that then came into doubt: 「应该把这两个问题全部解决以后，我们再去做下一步。不然的话，前面做的再多工作也是徒劳，后面也会被推翻。」
  - Of their own order: 「我当时没有想清楚，就直接让你去跑了」
  - 「在训练前一定要把数据基础做好，你要是数据集做得很烂，再怎么训练也是差的」
- **The review before a costly run**
  - Incident: before one such run the review found several defects, among them a run record that named the wrong prompt hash and a metric computed only over the cases that had a label.

### Looking

- **Looking is for understanding**
  - The user, stopping a line of parameter tuning: 「你要看图、理解图、反思问题，之前为什么画错，之前定义了什么，这样下次不会再犯这类问题」
  - 「调参根本就解决不了根本上的问题，下次换一个病例，或者换一个视频你还是会犯，根本上的问题是你对这个问题的理解、认知，以及背后潜在的那些规则，还有包括医学知识」
- **Look at the intermediates before a batch**
  - 「注意在处理图片的时候要先预览看一下效果确定没问题再处理，而不是一味的执行，注意观察处理的中间状态，视觉评估」
- **The diagnosis is yours**
  - 「你自己看图就好了，你能看图的啊」
- **Failures are grouped before they are fixed**
  - 「数量比较少，你可以针对特定的视频使用agent视觉定位然后特调」
- **Process products go where the user can see them**
  - 「我希望看到你过程中的产物，这样我好把控方向。如果有问题的话，我会及时出来纠正你」

### With an expert's reference

- **An expert's statement outranks your own reading**
  - Incident: in one project an expert's remark was recorded as "does not hold on this data"; methods were then built and validated against the agent's own definition for months, until the expert's drawings showed the definition had been wrong from the start.
  - 「老师是经验非常丰富的超声影像科医生，他的勾画应该是准确的」
- **When expert input surprises you**
  - 「你要去查证一下，是不是我们在转化过程中或者在标注过程中的问题，还是说它本身就是对的」
  - 「符合医学常识吗？」
- **The expert's time is the scarcest resource**
  - 「实在不确定，最后最后一步，你就找出这三四例，我发给他，让他确认」
  - After a second annotation request was drafted: 「为什么又要请求勾画一次？老师，他没有那么多时间」

### What a result may claim

- **"This ingredient helps" rests on a control**
  - Incident: in one project the first model's "the extra input helps" was levelled by a control with the same loss and without that input.
- **Two close scores from one run each are told as close**
  - Incident: in one project the verdicts whose interval had excluded zero all came from the single most favourable run. Three per arm was one project's practice; the number is not the user's.
- **A baseline is a method we ran**
  - 「我们考虑 baseline 肯定是要有代码可以复训的」
- **The task the user stated decides between candidates**
  - Incident: in one project a stand-in task had become the selection metric, and the user had to recall the task twice.
  - 「注意我们最初始的任务是图像增强」
- **The same data in two roles is a leak until checked**
  - Asked by the user unprompted: 「还有之前有提到说训练集和实际勾画的提取的信号是同一批，会不会有问题」
- **A negative says what it negates**
  - Incident: in one project a single blanket "fail" buried several real findings until the verdict was reopened.
- **A method found in a survey is tried on our data**
  - 「你肯定要实测新找到的比较好的方法」

### When something turns out wrong

- **A defect found later is first measured**
  - Several data defects in a row cost one project no experiment this way: 「这样之前跑的实验结果也不用废弃了」
- **A flaw in a shared step reopens the verdicts that passed through it**
  - After one display bug was repaired: 「之前探索出来的其他信号呢，是不是有些一样遇到这个问题，导致渲染的不好，然后被排除。你自己全部检查一遍，再渲染，防止漏了。」
  - Incident: a family of signals rejected long before turned out to be among the best.

### What runs (D20261222-23, written anew D20261224-2)

- **Routes run side by side, so that the user only has to pick; a doubt is noted and the run starts**
  - 2026-12-24, of a draft that let a run start only when its result would change something: 「很多时候我需要你提前做好很多实验，第二天我只要挑选就好了。因为我怕你因为一点点担忧就什么都不跑，那肯定是最忌讳的。」
- **An idea that matters is run in full before it is judged**
  - 2026-12-24, of a draft that parked a route after one cheap trial: 「那些重要的东西、真的有创新的东西，肯定是真的要去跑过才知道的……实际上它试跑表现可能不是很好，但真正跑起来还是有用的，你懂吗？不要被试跑给直接都打回去了。」
- **What goes into the method is your judgement, from the images and the numbers together**
  - 2026-12-24: 「有时候指标并不准确，可能还是要自己去视觉评估」. A rule to repair the measure first came out the same day: 「怀疑指标，这个我感觉有必要写吗？」
- **Other seeds, and cases that played no part in the choice, only where a conclusion rests on them** (*What a result may claim*)
  - 2026-12-24: 「多个种子是什么情况？有必要这么强调吗？我怎么感觉你现在说种子说得很绝对，还有一个没参与过选择的病例来证明这个，也有点绝对。」
- **While the method still changes, our own ideas come first and repeats last**
  - 2026-12, in another project: 「重复实验不要排那么高的优先级，排低一点。最主要是把我们自己的创新点那几个实验做好，而不是这么快去做重复实验。因为我们的创新点或者整个论文方法可能都还会变动，现在做重复实验是没有用的。」
- **A card goes from one run to the next, and the cards are watched too** (training-servers, *Watching*)
  - 2026-12-08, in another project, of a card that stood idle: 「这种为什么你没有监控到？你看要不要优化一下」「而且万一他卡在那一晚上，你就一晚上不动吗？」「当显存占用低于多少、显卡利用率低于多少时，你需要自己去处理。因为这是个事件，你需要看一下 watch 脚本里面，要不要优化一下」; 2026-12-14 「监控那几张卡的利用率低于多少，或者显存低于多少，就会有一个事件提醒，最多 3 次。这样你才不会漏掉呀」. Built into `watch.py` as the `gpus` item (D20261224-9); low memory by itself is reported only where a spec asks for it, since in two weeks of real use nearly every such reminder ended in an exemption.

### From one run to the next (inside *What runs*)

- **A run that ends is half the work**
  - 「你不能运行完就结束了，要评估，要分析，总结反思再改进，有问题再查文献搜索，改进点迭代」
- **When part works and part fails**
  - 「失败的可以暂缓，先把成功的案例血管3d重建出来」

### From the projects' sessions, read 2026-12-24 (D20261224-4)

- The user picks, the agent runs ahead: 2026-12-08 「这不应该你自己就能确定直接能跑的吗？空下来就跑呀，为什么还要等我确认？」 (two runs were ready and waited for a yes); 2026-11-25 「你需要真正等实验跑出来或者跑一段时间看一下效果才去看……你不应该为了你的担忧而不去做什么事情」; 2026-12-15 「卡空着就是浪费啊」.
- Order by worth: 2026-12-14, in two projects, 「肯定是重要的实验、创新点的实验，或者说特别有意义的实验排在前面」. What settles the method before ablations (D20261224-6): 2026-12-08, diffusion, after four ablations had taken four cards, 「主要是方法，基座，以及我们的模型要定下来，表现要好」, 「消融你可以先停，倒不是那么重要吧」, 「对比实验你也可以排后面去一点」.
- The queue in one place, and new ideas: 2026-12-18 「哪些实验没做、哪些实验要做，整个排队都很清楚。另外，我的那种想法之类的，进来以后，你立马就能整理安排」, then 「也不是盲目地就直接去安排。你肯定是一开始先去调研好、整理好」.
- Stop and think after a batch: 2026-12-21, in two projects, 「现在是不是要停下来，彻底整理反思一下了，而不是一味的往前推进……我总感觉我们在做无用功」, and 「有一些xhigh必须跑的实验可以跑完它，不然停下来反思没有实验支撑的」.
- What tests the method: 2026-12-13 「不要刻意被开发集所影响了，只要没有进入到我们的训练/prompt中，都不用刻意去区分开发集。只有进入到训练集或者prompt中的才会被排除测试」. Said in hc_deduction, of whether outcomes of its development set may be used to audit a signal: that project's rule. 2026-12-24, of the shared rules themselves: 「本身开发的过程中，也没必要觉得开发过、看过就不能进入测试集或者训练集了。就是你不要过度」; 「我之前就一直觉得，你说开发的时候看过一些，就把它剥离出来了，完全没必要开发的。只要训练的时候，训练集和测试集分开就好了呀」; 「我觉得你之前开发期那种做法完全是不对的，那整个都要撤掉」; 「实际上就是很简单呀，测试集和训练集嘛然后有必要的话，有一个验证集。都不知道你开发集从哪里冒出来了」. Everything that set cases aside for having been looked at was taken out.
- Contributions: 2026-12-16 「一方面，全面学习借鉴新的主流范式；另一方面，结合本身任务的痛点和难点」; 2026-12-16 「不要被我们之前的一些决定约束住，可以推翻之前的决策」.
- The README: 「只凭文件看懂」 read as too extreme, 2026-12-24 「有时候你不要太过于极端，迟早是要有均衡一点的」; 2026-11-25 「任务的话，我也不会去看你跑实验里面的那些文字之类的」.

## training-servers

- **Choosing where to run**
  - The user's example of a job long enough to move, an example and not a threshold: 「比方说3个小时以上」
- **Connect by the SSH alias and nothing else**
  - 「servers.md，我觉得不应该记用户名，因为可能会变，但是我的ssh别名不会变」
- **A failed check of a host or a service is not yet a fact about it**
  - Incident: one short timeout was reported as "the host is offline".
  - 「为什么你说连不上网，我可以用啊」
- **Use the caches that are there; create none**
  - 「直接用默认的uv缓存路径就好了，而且会快一点，有缓存」
  - 「我用共享的服务器都是放在某个路径的.tmp下的，我希望对我这台机器上的所有的项目都共享」
- **Keep the tools' defaults**
  - 「保持默认的不可以吗，如果要有特殊，单独设置不就好了」
- **Nothing on a shared server carries the user's identity**
  - 「记得不要出现我的信息」
- **Installing**
  - 「需要用curl -LsSf https://astral.sh/uv/install.sh | sh」
  - 「你可以告诉我命令，我来帮你，我这边自己终端登录的是root」
- **GPUs**
  - 「就直接用两张卡吧，竞争」
  - Later: 「卡1空出来了，只用卡1，腾出卡0，不要竞争了」
  - 2026-12-24, of someone's job landing on the card we use, the user chose moving to a free card or else staying, over always giving way (D20261224-3).
  - What the project's own earlier sessions left running is stopped without asking (D20261224-7): 2026-12-13, hc_deduction, 「旧项目遗留下的 OCR 你应该关掉……这也是属于你的职责」, and of the same question put to the user again, 「这种不需要问我，答案是肯定的」.
- **Launching**
  - Incident: a session restart once deleted the driver of a running campaign.
  - 2026-12-08, in another project, of two runs that used 19% and 27% of their cards: 「显卡显存，利用率等要提上去，包括训练的效率等等，你自己要优化的」
- **Watching**
  - 「监控不要放在前台，放在后台好了，前台我们有主线的研究开发任务。」
  - 「你后台每个小时检查一次好了。如果有问题的话，向我汇报。」
  - Later, in two projects, replacing the hourly look (D20261208-2): 2026-12-03, diffusion: 「不要做空轮询，这样不符合我们的监控理念，空轮询也很耗token，虽然我们这边花不完没有token限制，但是也不能空轮询定时唤醒等这种低效率的监控方式」「40分钟兜底不是还好吗，是40分钟无任何进度，才会兜底，就是有实验反馈就一直触发不到40分钟吧……如果有进度，40分钟兜底永远不会触发，而不是死板的40分钟定时，不是每40分钟必须唤醒你」; 2026-12-03, hc_deduction, at an unattended switch: 「无人值守，但你要注意监控的事情，参考<diffusion 项目>中关于脚本监控事件触发」; 2026-12-04, hc_deduction: 「事件触发，我没让你一直去循环读日志啊」「这种机械的无意义的查询工作不应该交给脚本去做吗？」
  - Incident: 2026-12-02, in one project, subagents launched training runs and stayed alive around them for hours, looking in every few minutes and evaluating early snapshots; the main agent kept several timed looks of its own (issue `docs/issues/archive/20261202-how-we-work-agents-kept-alive-around-long-runs-fixed.md`). A look tied to an output of the run, not to a clock, was added in the discussion with the advisor: a run that drifts while it advances fires no end, failure or stall.
- **Fetch**
  - 「所有在外部服务器上训练的，训练完毕后都要及时取回本机，代码、权重等包括所有内容，因为训练服务器不是我一个人在用，而且硬盘上的文件会被定期清除」
  - 「因为我们主项目都是在这边，就不要有太多的衍生物或者分叉版本，这样的话管起来非常糟糕。训练完毕后，全部内容就取回我们这个项目目录，然后整理归档记录好」
  - Later, 2026-12-16, diffusion, narrowing "everything" and "nowhere else" (D20261224-7): 「按照我们的规范取回数据服务器或本机」; 「缓存就没必要取回吧，我指的是重要的要保存的内容，那些可重新下载的完全没必要」; 「有用的需要保存的之后可能会用到复查或者重新训练的任何有用的信息才取回，像uv Python环境 hf那些直接下载或重建的没必要取回。」
- **Clean**
  - 「确定所有内容都保存在本地且能推理后，再清除训练服务器上的内容」
  - A project still in development may keep things on the server: 「我们这个项目由于还在开发阶段，后面还有逐渐改动，新增…只需要及时取回本机就可以了。记住。」

- **A job that stopped is restarted once its stop is understood … killed a second time, they need the card** (GPUs; D20261130-13)
  - Incident: in one project, 2026-11-27, another user killed our service with sudo and a worker of ours brought it back two minutes later.
  - The user then: 「要是别人主动kill我们的任务，就说明他的急需使用卡，我们就要主动让出来给他」「如果遇到kill了你都要记录一下」
  - 2026-11-30, on the draft: 「但是你要注意点，有时候是训练自己出问题停掉了，这时候你要调查，别一刀切，不然就白浪费训练资源了。你需要分清楚、调查清楚。一般的话，如果被杀两次了，那确实是明显的意图，有些是误杀。要不定个两次是否合适？」
- **Where several agents of the project start jobs, the main agent assigns the cards** (GPUs; D20261130-13)
  - Incident: in one project, 2026-11-25, several agents of the same project took the same card twice in one night.

### From the projects' sessions, read 2026-12-24 (D20261224-4)

- A borrowed server: 2026-12-08 「一旦有用卡的意图了，你就尽量小心一点，该及时弹出就及时弹出，因为是借来的」; 「也不是说按照卡去盯人，而是只盯人，看到他有登录或shell动向了，就警觉，然后随时让出」; the same day 「也不用立刻还，先分析，通知我」.
- All cards the round may use are watched: 2026-12-14 「我们这次无人值守划到了哪几张卡，监控那几张卡的利用率低于多少，或者显存低于多少，就会有一个事件提醒」. One queue for all: 2026-12-15 「完全可以利用起来。没有用起来就是浪费计算资源」 (an old script had tied its runs to one card, and the second stood empty).

## reports

### Opening

- **Every page that shows the work is held to one standard**
  - The standard was drawn from the three pages the user named as satisfying on 2026-11-14 (a group-meeting page from each of two projects and a technical report for a hospital) and from the corrections that led to them. It replaced the split into an internal report and an outward document of 2026-11-10.
  - 2026-11-14: 「都是呈现。目标是把事情/问题讲清楚梳理清楚展示好」
  - 2026-11-14: 「不要去刻意把报告或者组会或者对外演讲给分开来」

### The page answers its reader's questions

- **Before writing, design the structure and the line of argument**
  - 「你要自己整理一下，设计一下结构，如何合理表述，然后再动手写」
  - For a group meeting: 「我们的汇报要有针对性，针对某个问题去讨论，而不是泛泛而谈」
  - Where nobody asked: 「按照问题或者我们的干的事情主题来」
- **An earlier report is a source of facts, never the outline**
  - Incident: the user pointed at an earlier report and the agent copied its shape: 「也不是一定要一样，你现在这个报告条理太不清晰了」
  - Incident: once, before a report was written, its outline was put in the chat in a few lines, and the user corrected its starting point there, before a page existed.
- **A page stands alone**
  - 「全新的一次汇报，历史的那些东西我不会去看，只看我们现在做的这一份报告。所以，你要讲得全面一点」
  - Of a page that opened on results: 「一开始那个视频也要展现进去，因为我现在不清楚任务的输入是什么」
- **Before a group meeting the results are settled first**
  - How both satisfying meeting pages were made: 「开组会前实验结果基本定型了，然后就集中注意力去优化报告」
  - Of what is not finished by then: 「有些实验没做完，但是有方向性的效果或优化也可以展示，并不是一定要全部跑完才可以汇报。方案和思路也可以汇报，但最好是有主图辅助」

### The first screen shows the whole

- **Before the first section the reader sees what the work is and where it stands**
  - Incident: minutes before a group meeting the chosen result sat far down a report: 「既然能选出来，你就在报告里展现出来，而且要放在前面。」

### Each section is carried by its main figure

- **Each question, or each topic, has one main figure**
  - 「他其实每个问题，或者每个主题都是有一张主图的。非常清晰。」
- **Under it, how to read it … and what it shows**
  - Of a figure without them: 「有图，但是我不知道那个图是什么意思啊。你要跟我讲清楚」
- **A main figure carries its conclusion as its title**
  - 「二、三、四都要有效果图支撑，不能就说一个结论，那肯定不行」
  - Of a method or a route drawn as a main figure: 「流程图看得不是很直观，应该要把它弄成类似主图的形式」

### What the page claims

- **A claim is worded no more strongly than its evidence, and its boundary is said once**
  - Of a boundary repeated through a page: 「你这不是自己否定自己吗？」
  - 「就感觉你在拆自己的台一样」
- **What was tried is shown as far as it answers the reader's questions**
  - At a meeting: 「把核心问题（需要考虑的点）列出来，还有方案，而不是就把决策直接按点列出来。这是组会报告」
  - In a document sent to be read alone: 「要是一份比较完善的报告，是一个整体，一份技术报告，而不是堆积的实验和尝试，是对外部展示的一份整体技术报告。」
- **Results are shown generously, with good examples**
  - 「结果展现要丰富一点，图多一点没事，就是要被人看到效果」
  - 「例子挑选比较好的」

### One voice

- **The page presents the work as the user's**
  - 「技术报告中不该出现我和你分离的这种情况，展现人都是我」
  - 「这三方都是要统一成一个整体去叙述的」
  - Incident: a section that told how the agent had reviewed frames by eye drew 「看图审查只是我在让你实现的过程中讲到的东西，这不应该呈现在技术报告中吧」; the figure stayed, and the section was retold as the method's quality control.

### Words

- **Plain words, and every term of the project's field explained where it first appears**
  - 「另外qc是什么，我都不清楚，解释这个名词，全程」
  - 「所有的报告都要求白底，学术导向，说人话」
- **How much text follows the page's use**
  - Of a page spoken over at a meeting: 「汇报要抓重点，不能长篇大论的，用简洁，清晰的话表达出意思，因为汇报的时候不太会看大段的文字」
  - 2026-11-04, of a technical report for a hospital: 「文字部分，我感觉可以稍微丰富一点，论述得全面一点。特别是那些技术关键点，要讲清楚、理清楚，让人一读就很容易读懂」
  - Of a page of bullet fragments: 「我看到很多bullet point和标号，感觉让人不是很舒服，很像AI产出的，必要时可以加，没必要的话，稍微避免一点，在论述的时候。」
- **Length follows the content**
  - 「不要太长篇大论，也不要太简略，围绕着关键点，收放得当」
  - Of a page count mentioned on the way: 「17页就17页吧，页数没要求」

### Results are seen at a glance

- **Ours and the newest are marked … What was not run keeps its row, column or panel** (D20261130-10)
  - In three projects on three days running, of comparison figures and tables: 「哪个是我们目前最新模型，你要标出来的」「那如果没跑的，你就加上，数据可以空着」

- **Where an effect is shown, it is seen at a glance**
  - 「需要展现效果时，展现方式要更直观，让人一眼就能看出来，而不是放在不同的块上很难比较」
- **One case, or one comparison group, fits one screen**
  - 「而且一个案例尽量在一个HTML报告的滑动窗口里面。」
  - Of thumbnails: 「缩略图我不可能再点进去的。」
- **The reference is shown, once per group**
  - 「另外展示的视频也要有一列是分割的标签叠加图，这样才有GT的参考」
  - Of a reference drawn over every image: 「也不是所有图都要上mask，你不觉得这样影响数据吗，增加分割图就可以，而不是叠加在所有图上」
- **The cases shown cover every category**
  - 「还需要在最后加入大量案例图，每种类型都要有。」
- **A video is shown as mp4**
  - 「将其也一样转成mp4方便我查看」

### Figures

- **Every figure is looked at before its caption is written**
  - 「都要抽样几个做视觉评估的，不然都不知道对不对」
- **Text inside a figure is English by default**
  - The user named Chinese for schematics at two meetings running, 2026-11-12 and 2026-11-13: 「另外示意图都用用中文」
- **A figure is drawn at its final size and print resolution by the script that draws it**
  - Of enlarging or resampling it later in the document tool: 「你这些图绘制的时候不就应该是输出600dpi的png了吗？为什么在操作word这边。」
  - Incident: when every figure of one Word report was drawn at 600 dpi the file grew very large: 「也不是说完全无损，只要看上去比较清晰就可以了」
  - For that report: 「就留300dpi的就行了」
- **Raster figures on a page or in a Word file are saved as PNG**
  - 「另外，我们存图的时候都用PNG吧，因为JPG是被压缩过的」
- **A flow chart runs left to right**
  - 「流程图尽量不要竖着放，竖着放我一页不可能放得下，而且要滑页，根本就看不全，要横着放」
  - The user's test for any schematic or flow chart: 「看到图就能知道背后的逻辑和原理」

### Comparison tables

- **On a page, a table is drawn as in a paper**
  - 「表格，要按照论文里的风格来」
  - Of a page where ours did not stand apart: 「哪些是我们的方法，哪些是对比方法，我看不太出来」

### Text by hand, scripts for what is redone

- **An HTML page itself is never the output of a script**
  - 「直接写html而不是用代码生成html，图表等你可以用代码运行得到。」
  - The user's reason: 「因为是你的分析归纳总结，不可重复」

### Making the page

- **Tailwind and Mermaid from a CDN**
  - 「报告使用 CDN 上的 Tailwind 进行布局和样式设置，并使用 CDN 上的 Mermaid 来绘制图表，尤其适用于能够可靠地展现结构图/流程图/序列图的情况。」
- **Set no font family of your own**
  - Incident: a named font that was missing on the user's machine fell back to one that is hard to read: 「也不用刻意设置，就是它默认是什么字体」

### The look

- **The look is described here in words**
  - 「不是把样式提取出来，而是口述出来，用人类的语言描述出来。」
  - Until 2026-12-24 an example page stood beside the words (in the reference, then in `assets/`). Its table style contradicted the text, two projects copied it and were sent back (2026-11-30); it was mended then, and taken out on 2026-12-24 (D20261224-6).
  - The background is white, always: 「一定是白色的，我就不喜欢黑色背景。」

### What the tools were seen to do

- **A semantic class that carries a Tailwind utility's name breaks the page**
  - Incident (seen 2026-09-24; seen again 2026-11-10): the CDN compiler drops the whole style block and every image stacks vertically at full size, which the user met as 「现在报告完全不可读」

### By medium

- **A page shown in a talk**
  - 「因为HTML会放到汇报演讲的时候去讲。」
- **Word and PowerPoint files**
  - Incident: installing another office suite to look at a Word file was refused: 「windows上本来就有word啊」
- **Questions for people outside**
  - 「医生数据方面的问题最好做成一个HTML这样既可以展现问题，又有图像」

### The folder holds everything the page needs

- **The folder can be handed to someone as it is**
  - 「我希望html是可以单独拎出来的」
- **A version derived from a page**
  - The user turned down a separate folder for one: 「我觉得是不是也没必要新建一个文件夹，你就直接放在原来那个」

### Checking and handing over

- **Check the page with the lightest thing that can show the fault … Rendering is for what only the eye can judge** (D20261130-11)
  - 2026-11-30, after the main agent rendered the reference's own example page to check three changed style lines: 「有一个问题啊，chrome去渲染有必要吗？」「尽量只做必要的检查吧。有一些明显不是必要的，或者直接看 HTML 就能解决的，就没必要全部做。我是担心有些 Agent 会曲解，导致所有的都要渲染一遍，这样的话就很浪费，也没有必要」
  - On the first redraft: 「有一些问题，你直接用工具或者用 HTML 相关的解析就能分析出来有没有问题，而不是一切都需要上渲染。上渲染是比较重的活，你还要去读图片之类的。……然后渲染的问题，在最后一轮交付给用户之前做一次就好了吧。甚至有些都不需要渲染的」「不是自己傻乎乎去读超长的一个HTML你自己可以过滤啊」
  - On a checking script proposed for the skill: 「但是你要注意它是通用的吗？如果不是通用的话，就用自然语言去要求它检查就可以了」

- **Install nothing for this, whatever the installer**
  - 「卸载掉，没让你装。我自己会检查。」
  - Incident: the user was the first to see a broken page (every image stacked, a fallback font, a diagram's syntax error); and, before this was settled, the user objected when a browser tool was brought in and its system libraries installed to look at one: 「你为什么要用playwright？」

### After hand-over

- **A page the user has seen is a snapshot**
  - Of a reworked version: 「你可以新建一份，原来的就不动了」
  - Of a page the user is still presenting from: 「现有报告现在就不要修改了，我觉得挺好的。有新的东西出来，你就追加进去」
- **Each report gets a row in `reports/README.md`**
  - 「你在index的时候也要放一两张典型的图，然后有个链接跳转过去。不然我怎么知道你具体哪个文件夹干了什么？」

### From the projects' sessions, read 2026-12-24 (D20261224-4)

- A page of text: 2026-12-15 「这个一点都不直观，我看到的是成片的文字，都没有主图或者什么」 (hc_deduction; each conclusion had carried its limits in the text); 2026-11-27, there too, 「汇报html还要继续优化，不直观」; 2026-12-16, in diffusion, 「报告我感觉还不是很直观」.
- An address to open: 2026-12-15, in diffusion, naming the form a page of hc_deduction had come in, 「给我浏览器打开的地址……类似这个」.
- Answering on the page (diffusion only; not in the rules yet, `docs/issues/20261224-how-we-work-decision-page.md`): 2026-12-15 「有一些要我做的决策，你可以直接嵌入到 HTML 里面，这样的话让我选择点就行了。到时候有一个导出的按钮，就可以全部导出我做的一些决策」; 「导出以后，就变成一个文本或者其他你能读的形式，我可以复制给你」; 「如果我不太确定，就留下我自己的看法，回头我们再讨论」.

## literature

### What the literature is for

- **The user builds on what others have done and wants to know it before building**
  - 「只有了解到整个行业、整个任务别人已经做了什么以后，我们才可以继续自己的工作，吸取他们的经验，把一些想法应用起来，而不是闭门造车。」
  - Of work that turns out to be already done or out of date: 「我不希望我的项目做完后发现是已过时的方法」
  - Of drowning: 「你需要自己有重点。不要被爆炸的信息所淹没了。」
- **A paper is read for what the project can use, and what it says is weighed, not taken**
  - 「他们说的并不一定就是正确的，客观的，但是思路上可以借鉴，但是也要持保留意见，你要有自己的判断。」

### One home for each thing

- **The first three rows are the user's decision**
  - 「我现在都是确定放在 Zotero 笔记里面，而不是用一个专有的项目去管所有这些东西」

### The paper skills, and what they leave to this document

- **The library first**
  - Incident: asked which datasets the project's reference papers had used, an agent started an online search.
  - 「论文相关的 PDF，包括结构化出来的文档还有 Markdown 都有啊，你直接去zotero文献库里找就好了。你怎么去网上去找了？」

### How wide to look

- **Each direction is searched at the survey level as well as at the level of the exact task**
  - 「你记得综合一下关键字，统一去查。我觉得肯定是有人做过相关的工作的，应该做得比较好」
- **The fields next to ours are listed before the search starts**
  - 「不是超声模态的也可以考虑，比方说它是在 MRI 上的，我们也可以借鉴。」
- **The last five years**
  - 「文献需要在近5年内」
- **The project's own choices do not narrow it**
  - 「你在调研文献的时候，不应该被我的这个决定给局限住，你的调研还是一样查文献的。」
- **A question about named things keeps their size**
  - Incident: the same question about datasets, where the agent, once in the library, treated every paper in it alike and delivered a library-wide survey where a table of the few named papers was wanted.
  - 「你要分得清主次嘛.重要的，和我们比较相关的，那就主要看；其他的，大致过一下就好」
- **A paper the user sends as an example of a direction is both kinds**
  - 「也不仅仅是指我发给你这篇，你也可以去 papers cool 上或者其他地方去查一些相关的内容」
- **"Nothing exists" has to show its search**
  - 「我觉得你文献综述查的现状还是太少了。」
  - 「不可能一篇都没有的呀，不可能一个开源的权重都没有呀」
  - Incident: they were right. The first survey had searched only the exact task, and the second, across the neighbouring fields, found several sets of downloadable weights.
- **A survey sent to a subagent**
  - Incident: the breadth rule was written in the document the main agent had read, the survey was done by a subagent, and it came back narrow.
- **One agent on a site at a time**
  - 「你这种循环千万要注意小心，会被直接拉黑」
- **What no route reaches is listed with the routes tried and settled with the user afterwards**
  - 「实在找不到的就不要卡在那里一直循环浪费时间了，事后报告并记录即可，之后在一条一条由用户确认」
- **Reading shifts the direction without anyone deciding it**
  - 「你在查文献的过程中，读得越多，方向可能也会慢慢偏移。反正大方向是我决定的，在合理的时间点停下来和我讨论，小方向你自己决定。」
- **A survey beside a main line** (the rule was removed on 2026-12-01, D20261201-11: 「用量这种东西不应该写到 reference 中的，因为这仅仅是某一次对话、某一次 session 的临时状况啊」; the words below are kept)
  - Incident: literature agents running beside the main line used up the shared limit.
  - 「你的文献任务暂缓一下，用了太多token导致限额了，影响了主任务。」

### What goes into the library

- **Screen first**
  - The user's test for what stays out: 「那些没有用的、过时的或者一点意义都没有的文章就不用入库了」
- **What a survey found useful goes in**
  - 「你调研过的有用的文献是需要保存下来的。」
- **A paper needs no code to go in**
  - 「我们考虑 baseline 肯定是要有代码可以复训的，但是你相关的文献没有这个限制条件可以入库zotero」

### Reading

- **Full text is the evidence**
  - 「对于那些重要的文献你需要看全文」
- **Reason from the paper, not from a summary of it**
  - 「你应该去读原文markdown，而不是总结出来的research」

### An important paper with public code is read against its code

- **This applies when the project will build on the paper**
  - 「特别重要的，然后也有GitHub仓库的，对照着看，同时做好research的笔记。」
  - The reason: 「因为后面我们肯定要改 baseline 或者优化我们的 baseline，然后逐渐形成方法。」
- **Clone the repository into `repos/` first**
  - 「你如果调研的话，肯定是把这个仓库git clone克隆下来,然后再慢慢看是最方便的」

### How much a paper weighs

- **Strong venues carry a decision; a weak paper never carries one alone**
  - 「注意顶会顶刊对于计划的决策占比更大，比较小的论文不可作为单独的决策依据。」
  - The user's two tiers: 「应该分高质量论文：顶刊顶会一区部分二区部分高质量arxiv也算 和 低质量论文：其他小期刊会议（没有影响因子或不是主流）的论文，不能作为主导决策的依据，需要鉴别真假。」
- **A decision that leans on the literature names its support**
  - 「决策方向要有顶会顶刊论文支持或者数据支持。决策需要有记录。」

### A survey report

- **A survey is asked for so that the user can decide something**
  - 「你可以派一个subagent去调研，然后给出调研报告，回头我再决定。」
- **its structure follows the question it answers, not an earlier report**
  - 「不要保持一致，根据你自己的情况和实际任务的导向来」

### From the projects' sessions, read 2026-12-24 (D20261224-4)

- Into the library without asking (hc_deduction): 2026-12-18, asked whether a closely related paper should go in, 「肯定要入库的呀，你这还用问我吗？这种强相关的论文」; 2026-12-11 「我们入库的标准是重要的、真正对我们有用的，或者说影响力很高的」, 「不是所有的杂七杂八的论文、很垃圾的论文、低水平论文都入库」. Until 2026-12-24 a search of the agent's own ended with papers proposed for import.
- Read through only what matters most (hc_deduction): 2026-12-11 「重要的，特别特别重要，影响力高的的才会精读」, 「我看题目和摘要一眼就能排除掉的」.
- Sift first, and how recent: 2026-12-11 「不是所有的论文都要看的，你要看一下摘要啊」; 「你为什么要去看那种很老的2023年的？那时候没有提出Agent/RSI吧？」.

## papers

### One whole, in a manuscript

- **One whole** (the section's opening sentence is the user's)
  - 「论文的正文中应该展示一个整体，而不是一次次实验或者revised的中间流水。」
- **A claim that recurs reads the same everywhere**
  - After a new table went in, and more places were then found: 「文中其他地方也同步改了吗？」
- **It is a way of reading the paper, not a step to tick off**
  - When an agent turned it into "check every decision against the full text": 「也不是说"每条决定都要放回全文核对"，就是要把这篇论文看成一个整体」
- **Sentences are plain and literal**
  - 「要说人话，一切前提要有高水准的学术写作水平和讲好故事的能力。」

### Not defensive

- **Not defensive** (the section's opening sentence is the user's)
  - 「你不觉得这样描述很像防御性的写作吗？就是为了怕审稿人会问什么而防御性地提前说，但是实际上在展现的时候，是不是没有必要？」
  - The user's reason: 「避免防御性写作，这是ai写作的很明显特征」
- **Where a reader stumbled, or the user expects one to, the text says what was done, once**
  - Incident: a co-reader could not make two counts add up, and the user had met the same as a reviewer of someone else's paper, so a table of the data was added.
  - 「这样是否能避免出现数据不清楚，算出来不对的问题，因为我给其他人审稿出现过一次情况。」

### Presenting the method

- **The evaluation is objective, and within that the paper presents the method at its best**
  - Settled by the user on 2026-11-10.
- **Never**
  - 「不伪造，这是现实因素」
  - Of a change to the way of evaluating: 「注意，这不是为了我们的模型好而去调整，而是更客观地去评价。」

### Facts

- **Every number, table and figure in the paper can be traced**
  - 「我希望论文里的某一个指标，能快速在对应的文档中或者在对应的机器上找到权重和代码，并进行推理。」
- **Facts about people, money, ethics and where data came from are the user's**
  - Incident: in one manuscript the order of the grants turned out to carry meaning.
- **Numbers agree**
  - 「就只要数据前后对得上就行了」

### Red until read

- **Marked sparingly**
  - 2026-12-24: 「标红那个，你其实稍微收敛一点，因为有时候我感觉你大片都是红色，就根本没意义」 (one manuscript had 77 marked passages in a draft the user had not read)

- **Every change to the manuscript shows as a change until the user has read it**
  - The user has had to ask for this repeatedly: 「这些修改需要标红。方便我审阅。」
- **The red comes off only when the user says they have read those changes properly**
  - Incident: an agent heard 「我记得大致过了一遍。」, recorded the batch as reviewed and proposed removing the red; the answer was 「不要，我只是说大致看了一遍，没有具体看，所以还是先提交。」
- **A copy for someone else**
  - 「然后把标红的标注先取消掉，编译一版，我需要发给别人相对完整的。」

### From the projects' sessions, read 2026-12-24 (D20261224-4)

- The measure, in hc_deduction and diffusion: 2026-12-14 「参考同系列同级别论文来」, 「有差距你就补齐，同级别创新、叙述、工作量」; 2026-12-02 「先把相关的创新点，我们的优势，解决临床什么痛点，临床问题想清楚」.
- A draft for the finished work: 2026-12-02, diffusion, 「要把我们项目作为一个整体去论述论文的，而不是我们这周做的实验」; 2026-12-08, hc_deduction, 「论文不是按照我们实验的进度、中间的某一个过程或当前的情况去写的，而是根据我们的目标、未来会达成的成果，或者说整个项目的目标来写的」. That no number is put in before it was obtained is the main agent's addition.
- Running before writing: 2026-12-08, diffusion, 「你现在论文应该不用那么早去写吧，先把实验做完」; 2026-12-14, hc_deduction, 「先把实验都先完成，文章可以不用那么快写」; 2026-12-21, there too, 「现在论文主张什么这么要紧吗？我觉得是不是得先把实验或者创新点候选全部做好」.

## layout

### What the layout is for

- **One home per kind of thing**
  - 「现在各种根目录下的 MD 文件都很散落，我觉得应该是放在 docs 下面的」
  - 「为什么在项目根目录下会有 local API 这些东西啊？乱放啊？」

### The default map

- **An existing project keeps the directories and the names it has**
  - In one project, of its experiment folders: 「已经有的就不用改了，未来新的，从新在开始就执行这个命名方式」

### Names

- **A name tells what the thing is and when it was made, without opening it**
  - The user asked for dated, topic-named experiment folders: 「尽量保持{日期}_{实验主题}的命名格式」
  - When a listing no longer showed them: 「最新进度和主题（做了什么）」

### A new directory or kind of file

- **A folder tells what it holds**
  - 「不然我怎么知道你具体哪个文件夹干了什么？」

### Changing the map

- **Moving a kind of thing, renaming a top-level directory or bringing an older project onto the default map is a design**
  - 「你先理清，然后给个大致的版本，不用太详细，给我预览一下，特别是文件结构这一块，什么东西？应该放在哪？」

### Replacing and deleting

- **A version the user has seen stays beside the new one**
  - Said in three projects: 「之前的版本记得保存在figures对应的目录下，这样要是不满意可以恢复」
  - 「可以。之前跑的不能直接被覆盖。」
  - 「之前探索的实验也不要删掉，可以保留，后面可以回顾反思，这非常重要。」
- **What git cannot bring back goes to `archive/<YYYYMMDD>/`**
  - The archive as the user defined it: 「不能取消archive，这是存档备份的地方，要按照日期归档，这样误删的可以随时找回，需要迁移或者删除或者重构等找不回旧版本的东西都可以放在archive，按日期存档，不入库，旧的，不需要的，没有用的材料也可以放进去，就是备份和删除的仓库。」

### A task's working files

- **Filed by what is made, not by who makes it** (D20261222-22; the whole exchange is in `docs/issues/archive/20261208-how-we-work-task-scratch-and-worker-briefs-fixed.md`)
  - 2026-12-08, in another project: 「对，你可以用好scratch这个文件夹。一般来说，都是在当前某一个任务下有一个 scratch，做完以后，该挪到哪或者该放到哪就放到哪。」; 「对，我们不能再接 workers 这种目录了，因为是和 subagent 同级的……我感觉 scratch worker 的工作目录，包括一些 task 的文档之类的，应该是 HWW 那边通用的设计。」

### Temporary files

- **A resumed session, the user or a later reader will: the project**
  - 「可能会因为5h token 的使用量限制而暂停，所以你需要 scratch 保存中间文件和进度。这样断点后也能快速恢复。这点你在记忆中记一下，我提过好多遍了。」
- **Outside the project: only when the user names that place for that task**
  - 2026-10-26, of scratch files: 「临时文件夹也不要用windows上的」
  - 2026-11-03, of material put in the desktop's download folder for review: 「审阅材料放download这个不是我的偏好。如果我特地指出放 Windows+downloads，那就可以做，但是默认你不要这么做」
  - 2026-11-04, of a file put on the synced drive: 「就我强调你放 Synology，你才放。一般的话，你就放在 archive 中或者报告中啊」

### From the projects' sessions, read 2026-12-24 (D20261224-4)

- Renames and moves: 2026-12-05 「也不是说所有的改名、挪动之类的一定要给我看，你又过头了。新增一种类型，是一个比较抽象、高层的东西，你确实需要让我知道一下；但是如果是普通的改名或者移动之类的，你就不应该所有的东西都让我看」.
- Someone else's data: 2026-12-16, of two colleagues' folders, 「注意别人的数据只读，你要用的话复制到我们项目下或者数据服务器docker对应下」; 「原目录不要动，你要用的话复制整理到我们项目下」.
- Old material goes to the archive: 2026-12-15 「旧的没用的东西不应该进archive么」.

## records

### What the records are for

- **Rebuild the scene**
  - When issues were first kept: 「对了，在记问题的时候需要记清楚，上下文（背景）也要记一下」
- **See how things stand now**
  - Of a list of what was sent or finished: 「你把它保存下来没有意义啊」

### What holds for every record

- **A decision is written in the turn it settles**
  - 「注意，不要忘记你的主线程任务。我提到的这些点，你要快速记录」
- **The formats below are where a new header comes from; they are shown in Chinese** (D20261208-11; the table of the records no longer gives a language)
  - 2026-12-05, in another project, where the user reads only the chat and the README and had asked for the files they do not read to be in English: 「所以我感觉有一些东西我基本上不看的或者完全不会看的，你就写成你方便的英文，就是根据 language by audience」; then, of a plan that kept decisions and rule sources in Chinese because the references fixed it: 「出处固定用中文这个是不是有点问题啊？为什么是固定用中文而不是 language by audience 呢？这个你要在 skills 那个仓库记个 issue。」
  - Until 2026-12-08 the table fixed Chinese for eight records and English for the rules files, and the project-rules reference kept the sources file in Chinese. No word of the user's set this: the 2026-11-10 spec (§7) set only the skill's own files by reader.

### Direction: `docs/goal.md`

- **It holds direction only**
  - 「goal不应该去表达的是整个项目的目标方向，或者说实现的最终目标吗？」
  - Incident: an agent once kept a "current position" section here and updated it unasked: 「为什么会把记录项目的方向当前进展记入 goal？当前进展是记入 goal 的吗？不太合适吧」
  - The whole project's only (D20261224-8): 2026-12-21, diffusion, of the file of quotes beside the goal, 「这种需要记录到goal-user-words吗？这不是纯噪声吗」; 2026-12-24, 「我说的有时候并不是项目的方向，只是一个实验的方向，你自己要判断好」, 「各种乱七八糟的东西，甚至包括“无人值守”里面的内容，这些不应该是项目的目标或方向，你却都记进去了」.

### Decisions: `docs/decisions/<YYYYMM>.md`

- **The entry keeps the options and the thinking, not only the outcome**
  - 「我们尽量能记录之前的选项来源内容，还有我们的想法」
  - Of an option that was turned down: 「B 只写“没采用”是不够的，拒绝的原因一样需要写清楚，以便下次复盘的时候，也能清楚当初为什么没有采用。也能查清当初拒绝的原因，如果发现不对的话，也能更好地纠正」
- **Work a decision hands on lands in its 落在哪里** (D20261208-18)
  - 2026-12-08, after the to-do cleanup of six projects (D20261208-16): network rows whose work a decision had handed on (one entry ends 「→ 待办 B19」) could not be deleted, since the history rule let an old entry gain only a pointer, and the to-do rule had named a decision as a work's own record. The user, asked to settle the three gaps the cleanup found: 「这三处你能自己和 advisor 确定下来吗？因为我们有 3 原则」.
  - Until 2026-12-08 the 落在哪里 line read 「写进了哪个文件、哪一节。」 only.
- **Id: `D<YYYYMMDD>-<n>`**
  - Incident: the first decision record used one running number: 「如果你用同一个编号，后面会增长得很快。你觉得是不是应该按照日期或者其他方式去编号？」

### To-do: `docs/todo.md`

- **A row says what is left to do and where the work lives** (D20261208-13; the issue `docs/issues/archive/20261208-how-we-work-todo-fills-with-done-and-trivial-fixed.md` has the measurements and the walk-through)
  - 2026-12-08, of this repository's list: 「我们现在如果把已经完成的、一些无关紧要的小事都记在 to do 里面，是不是会非常爆炸？我感觉现在所有事情都会记到 to do 里面，有点问题。」
  - The measure: 「我是在乎整个上下文的效率，也就是整个 harness 的效率。」
  - Of what is done: 「你一定要注意，一个 todo 做完后还要删掉，并明确具体去哪里、应该归档到哪里，也就是这件事自己的记录里面。这个过程一定要做好一点，以及包括验收或者这个 TODO 的去向，一定要讲清楚，确定清楚去向以后，记录妥当以后，你再删。」
  - Of work half done: 「我觉得做了一半的也应该是要到todo的，但是，这是我的一个感觉，不一定正确」; shown one row per item holding only the step in hand: 「可以」. Shown the whole after a simulated walk: 「todo基本上确定了，就是按照你推荐的那个方案来。」
  - Incident: rows of every status had become the work's running log (hc_deduction's longest row 3.5 KB of later words and dated progress); diffusion's list was 71 KB, read at every session start.
  - Until 2026-12-08 the section said "A finished row keeps one line on how it ended and where the result is", with a ✅ example, and "An item of the user's carries their words".
  - 2026-12-08, the three gaps the cleanup found (D20261208-18): pointers elsewhere to a deleted row (diffusion's README cited rows by id), the words a row started with, and acceptance with no place to go (network). The user: 「这三处你能自己和 advisor 确定下来吗？因为我们有 3 原则」. The second gap needed no rule (rows written under the rule hold only the step in hand; a preference is recorded when said); the first and third got the sentences on a decision's 落在哪里, the commit of a small change, and a file that still names the row.

- **It is the agent's to keep**
  - 「觉得 todo 应该不是我去维护的，应该是你去维护的，因为做事情的是你」
- **The user hears of an item when they need to**
  - 「有时候有些 todo 也不用每一个都列给我，你自己判断就行了，有一些需要我知道的，那你可以跟我讲一下」

### What others said: `docs/meetings.md`

- **It is recorded however it arrives**
  - Incident: a rule that said "group-meeting notes" left a supervisor's relayed sentence unrecorded until the user asked: 「这些东西你要都要记入到meeting里面,这也相当于一次沟通了」
- **一、原始记录**
  - The user later supplying more of the same exchange: 「是因为老师说的没讲完全，我现在补充，以下是他的原话，做好会议记录」

### Issues: `docs/issues/<YYYYMMDD>-<topic>.md`

- **The directory holds open issues only**
  - 「现在把 fix 的 issue 也放在同一个目录下，我很容易会被干扰，而且看得不是很清楚」
- **A question still being talked through is not an issue yet**
  - 「你这个乱七八糟的，还没确定下来就已经在记issue了，删了」
- **A problem in one of the user's skills goes to the skills repository**
  - 「你不需要实际测试，你只需要提issue就好了」
- **Its design is discussed with everything else read-only**
  - 「就是针对其他内容是只读的，issue 是随时记录的嘛」
- **It is weighed before it is fixed or ranked**
  - 「你修之前确定一下这个 issue 值不值得修。有时候我记得有些 issue 是不值得修的」
- **Resolved means it no longer bites**
  - 「我感觉可以变成 fixed，因为已经配置好了，暂时还不会遇到问题」
  - An issue 「不应该是一直未完成的状态」
- **Its reference folder leaves with it**
  - 「过时的东西完全没必要。因为他们或多或少已经写进代码或者什么地方了，我只是怕会有遗漏，所以才给你规定这个流程。」

### Specs: `docs/specs/<YYYYMMDD>-<topic>-spec.md`

- **A draft is put here too and reaches the user as a brief in the chat**
  - 「我不会看的。我只会让你简述给我，你应该放在spec下的」

### Keeping records true

- **Never held: the false statement is taken out, and the correct one stands in its place**
  - When a later session had built on a false record: 「不要留下任何错误信息的记录，避免越走越远」
- **A report the user has seen or presented is the exception: its sentence stays, marked**
  - Settled by the user, 2026-11-10.
- **How far the removal reaches**
  - 「会话记录不要动」
  - Of git history, for that one time: 「仅这次可以修改git提交」

### What goes in

- **The user's words that something rests on** (D20261222-22)
  - 2026-12-22, of their words in other projects' records: 「还有一个超重要的，就是“我的原话”这个功能实际上本身有点问题。我之前在其他项目中用的时候发现，它会把我所有的话都记下来，包括一些乱七八糟的，或者我问的一些不是决策的、不重要的原话都记下来了。这些实际上是要区分开来的。」

### A session stopped half way

- **`docs/sessions.md`** (D20261222-22; the whole exchange is in `docs/issues/archive/20261208-how-we-work-session-state-fixed.md`)
  - 2026-12-08, in another project: 「这个文件存在的意义，就是为了保存一些我可能做了一半关掉、转手做其他的，或者先关掉的状态，记录已经做了什么、没做什么之类的」; 「一个项目的 session 状态，我觉得也应该是 HW 通用的东西」; of finished entries: 「任务完成以后，不要一直留在这个 session 的表格中」

### From the projects' sessions, read 2026-12-24 (D20261224-4)

- A frozen spec: 2026-12-05 「SPEC 冻结了也不是死板的、绝对不能动的，要根据实际情况来」.

## with-the-user (a reference until 2026-12-22; D20261222-20)

- **Why it went** — 「那你有没有感觉，With user 有必要做一份 reference 吗？」; 「平常遵守的可能就只有 Agent.md，就是 common ，所以我感觉是没必要放这个东西」; and on what may take its place: 「这里面真正有用、真正符合我们的标尺（或者说 prompt audit）的内容，才会放进 common 框，不要所有的东西一下子塞进 common 框」. Three clauses went into the block: what the agent decided is told, whom the closing message is written for, how far a correction goes. The user's words behind the rest stay here.

### The rewrite of 2026-12-22 (D20261222-18, -19)

- **It follows from the ownership of the project, not from old incidents** — 「你再结合我们通用块中提到的整个项目的归属问题.这还是问题吗？」; 「你不要只凭借过去的一些做法，过去的做法说不定是旧模型或者其他的问题。……实际上你还是要按照我们整套 HWW 的东西去思考」 (2026-12-22). The words below were said to older models; they are a hint, not the ground.
- **What they decide, and what they are told** — 「归属问题背后实际上还有一点，就是你需要让用户知道一些信息，而不是什么都不说，你懂吗？在做特别重大的决策时，是要让用户去做决策；但是对于普通、稍微重要一点的事情，你是要告知用户的。」; earlier the same day: 「你是这个项目主任，并不意味着你就不管不顾，不跟我同步信息」
- **The block's two sentences on asking follow *Ownership*** — 「反正我觉得你归属那篇讲得挺好的了，你看怎么同步一下」 (rev 2026-12-22.15)
- **Is it theirs to decide** — 「你这种小的决策不用问我的，你自己决定」 (12-02); of a question whose answer they had just given: 「问题是你这种愚蠢的问题，你该问我吗？你自己思考一下不就行了吗？」 (12-04)
- **Asked whole, from what they last saw** — 「你没有按照问问题的流程来，我根本不知道背景，你让我怎么判断？」 (11-27); 「你让我决定的，按照问问题流程，一个一个问我」 (12-13)
- **On a page, each decision beside its evidence** — 「你给我看的时候，不应该把一个个决策或者问题集中放在一起，而是应该把决策和问题放在一起。这样的话，我怎么知道上下文的环境呢？就完全按照问问题的流程来。只不过换了个形式」 (12-15, of a page made for going through decisions together)
- **How a design is shown** — 「现在是怎么做的？思想是什么，另外你列举几个典型的案例给我看一下」 (12-08)
- **They do not follow: something is missing, not length** — 「用最简单的话跟我讲」, and a minute later 「你现在一般又太简单了，说了跟没说一样」 (11-20)
- **A correction has a reason** — 「你别我说什么，你就全部导向一个极端。……你不要像个墙头草一样，一开始走一条线，我说了什么，你完全导向另一条线。你要有自己的判断，我说的话仅仅是一个 direction（方向），而不是具体的做法。」 (12-05, after every comment in a file had been deleted)
- **While a question waits** — 「我不是很希望会阻塞任务的进行，有时候如果我没有回的话，就是做的默认一套」 (12-01); and of what is under discussion: 「我都是要求你先跟我讨论，然后我确定后再改的。你为什么是先改然后再跟我讨论？」 (12-01)

### Taking the answer

- **After a compaction in the middle of a discussion**
  - 「你把我们原来的对话找到，阅读一下上下文，再跟我说」

## subagents

- **A debate subagent argues a key decision** (D20261222-21; the whole of what was said is in the issue `docs/issues/archive/20261222-how-we-work-subagent-in-place-of-advisor-fixed.md`)
  - 「如果是一些重大的决策、重要的决定等一切重要的事项，你就直接起个debate subagent，然后让他给出一些不同的观点，甚至他也可以主动和你交流沟通。你也可以和他去沟通，来回讨论辩论几下。」
  - Not only the major ones (D20261225-2): 2026-12-25, 「就是那种小问题，不是特别重大到让我去做决定的那些问题，自己多和debate subagent多讨论多探讨几次就好了，是能商量探讨出来的，因为他是从不同角度、从根本上去考虑问题」; 「如果是重要的，那就多来回几轮」; of "more rounds the more it matters": 「也不是说越重要来回越多嘛，就是我们中间那一档是重要的，就是和 debate 讨论」, then, of the wording that began "What matters but is not theirs to decide": 「我感觉还是上一版好」. Until then the block sent only what "would take long to undo" to it.
  - Opinion only: 「别让他直接改文件了。你要让他给一个意见返回给你」
  - The time limit, and that it is the debate subagent's alone: 「比方说超10分钟，你就要提醒他一下」; 「本身默认的 sub agent 是没有时间限制的，只有 debate sub agent 才有时间限制」. 15 minutes since 2026-12-24: 「我觉得讨论限时要不放宽到15分钟?」
  - A fresh one: 「为什么你是用旧的那个 sub agent 而不是新开？」
  - It also checks finished work: 「有时候验收或者做完一个重要的东西，也可能会让他去检查一下。我想知道他现在返回的意见是怎样排列的，有没有一个优先级？」 (2026-12-22)
  - Ranked, not filtered: 「就是要抓最大的问题」; when that had been written as leaving small things out: 「我让你排优先级，而不是说把一些东西直接屏蔽掉。屏蔽也不应该是由 debate sub agent 来屏蔽，而是由 main agent 根据实际情况自己来选择的。」 (2026-12-22)
  - The problem may lie outside the question, and every subagent reports what it meets: 「也有可能是其他地方，就是他们自己在检查或者在工作的时候发现的一些问题」 (2026-12-22)

- **The brief gives the goal, the reasons behind it and the completion criteria** (in the block's *Context over control* until D20261222-5)
  - Anthropic's words (`claude.dev/blog/unhobbling-agent-harnesses`, *Overall guidance*). 2026-12-22, asking for the rules to be fitted to the current model: 「找出所有限制你自主决策、探索更优方案和发挥创造力的冗余规则，尤其是那些由我提前规定、实际上可以由你自主决定的执行步骤。」

- **How many, on which model**
  - 2026-12-01 (D20261201-8), of "A subagent runs on the session's model" and the cap of 8: 「改，但是我感觉这句话的限制是什么？因为前面那句话好像不是很有用，后面那句话本身最多 8 个都是作为subagent（worker）一起是生效的」 (「生子」 as dictated, read as 生效). The first sentence went; the cap counts both.
  - 2026-12-01 (D20261201-9), of the reason the main agent had written after the cap ("since they share the usage quota and the machine") and of the higher cap for small checks: 「因为他们共用用量，和这台机器是什么东西啊？你觉得放进去合适吗？还有小模型也都限制掉吧，都限制默认8个，不然又有一堆条件。」 (「提词器」 as dictated, read as 机器); of the one sentence that was left: 「对啊，这样不就清爽很多了吗？」
  - 2026-12-01 (D20261201-10), of "The main line comes first on quota: parallel work is split into what must be produced now and what runs if quota is left": 「我觉得你后面主线优先用量，然后并行，这种有必要吗？如果有特殊的需求，我会跟你说。如果没有跟你说，那就是默认的。」 It went. Of the sentence before it, which the main agent had proposed to cut in half: 「浏览器操作和小检查用便宜模型；看效果、评估效果的活保持默认。这个我没让你去掉呀，这样不是还行吗？我只是觉得后面那几句……很不舒服」
  - Of looking at a result or judging how well something works: 「那种看效果或者评估效果就不能用 Sonnet 了」
- **Around a long job, a subagent's work ends at the launch** (D20261208-2)
  - 2026-12-03, in a project where a subagent had waited for its training run to end: 「之前就很蠢地派了一个subagent 去死等，在subagent中等训练跑完，这样效率更低，我们一定要避免。就是Sub agent 写完代码并部署训练以后，它反而在 subagent 中等待，这种情况我们也要避免，一定要转到mainagent……像这种长时间耗时的等待，你就写成监控脚本，然后反馈到 main agent 中就行了。」
- **What it is for** (removed from the reference and the block on 2026-12-01, D20261201-6; the words are kept)
  - 「这些占用你大量上下文的就派给个subagent」
  - Of a check the main agent would only wait for: 「其实你可以不用给agent，你自己过一遍都行」

### From the projects' sessions, read 2026-12-24 (D20261224-4)

- No subagent waits, and what one leaves behind: some ten times between 2026-12-02 and 2026-12-21, last 「我记得我在 HWW 中很明确地规定了，等待是用脚本监控事件触发，然后挂在 main agent 下面的，而不是挂在 sub agent 下」. Two causes seen in the sessions: a waiting loop that matched its own command line and never ended (the main agent answered twice from the agent list that nothing was waiting), and briefs that did not carry the rule.
- What counts as a long job (D20261224-15): in diffusion, subagents went on waiting for checks and downloads, which the rule's "long job" did not plainly cover.
- What does not go to the user: 2026-12-17 「一些决策我不想细致看，你和advisor一起多讨论决定」; 2026-12-18 「这点你不是能和advisor讨论出来的吗？为什么还要我决定？而且我们方向都定了呀」; 2026-12-21 「这个问题你为什么不和advisor讨论呢？」. The advisor is now the debate subagent. 2026-12-24, of the choices along the way in experiments, which the draft had left to the main agent alone: 「平常取舍的话，就是和debate sub agent去讨论。你要让他从不同角度/思路去考虑」. When that had been written as a list of angles, with a way of another kind required: 「也不要约束得太死，因为每个问题还不一样。反正你让他从不同角度考虑一下这个问题，有什么更优解或者更根本的解法之类的。我说的只是一个方向，不是绝对啊」.

## unattended

### What a run is for

- **The user's time at the keyboard is the scarce thing**
  - 「在我不在线的这一段时间里，你要尽可能向前推进，因为等我回来后，我希望看到结果。而不是被某个问题卡住。」
  - They come back to decide, not to start work: 「不要等我做了决定以后，你再去做一堆东西。你要把你能做的以及未来可能需要做的都做好了，等我在的时候，你再集中问我……甚至有些路已经走通了，只是让我确定一下就行了。」
  - Of an agent that finishes the named task and waits: 「不然的话，无人值守的意义在哪里呢？」
- **The user's brakes are not about doing too much**
  - Of pushing on without rethinking: 「如果方向错误的话，你走的再多都没有用」

### The run's document

- **Gone since 2026-12-22: the row 照哪些约定做** (the block's *When to read what* has it read again after a compaction; D20261222-4)
  - The user has had to remind agents of a skill at the start of a run: 「我是怕你忘记」

### 记录

- **The record is for the agent that resumes**
  - 「你合理规划记录好，我不会看，是 agent 看」

### The rewrite of 2026-12-22 (D20261222-17)

- **What a run is measured by:** 「注意，你的目标不是缩短无人值守文档，而是让它运行得更高效、更有用，更能推进项目」
- **What waits** (2026-11-10, `docs/issues/archive/20261110-how-we-work-fixed.md`): 「等我那一句话，会不会浪费第二天」
- **The run's goal is the project's goal** (lost in the first draft of the rewrite, found by walking a real night through it): 「我要的项目的推进，而不是某一个具体的实验或者小任务的完成」; 「所有的实验一切的探索，不管是广度还是深度，都要做啊」; 2026-12-22, confirming it: 「对，是整个项目的目标，而不是某一个实验或者无人值守的目标，是要整个项目的goal」
- **Giant progress, breadth and depth** (2026-12-22: 「你说的广度和深度都要做，giant progress 这些是否都有放在“无人值守”里面？因为我应该经常提到这些点」). Said in the projects: 「既要保证广度，也要保证深度」 (11-25); 「如果一个技术方案不行的话，该换就得换，不要吊死在一棵树上。既要有深度，也要有广度」 (12-10); 「我明天早上需要看到giant progress」 (11-26); 「自己去推进，我需要giant progress」, 「我的目标是要整个项目向前推进，甚至能交付，能直接放到实际场景中用起来」 (12-16)
- **From runs in the projects:** 「你有推进吗？怎么这么快就结束了？」; 「这不应该你自己就能确定直接能跑的吗？空下来就跑呀，为什么还要等我确认？」; 「不能什么不重要的实验都往前排」; 「如果就"能跑通、能复现"有什么用，我们整体项目的任务目标没有达成」; 「关键节点你需要停下来思考，不要着急一味的去解决，去修修补补，从不同角度看待问题，当前方案是否是最优的？有没有更好更聪明的解法。是否存在技术路线或者更根本的设计上的问题。」; 「我不是很想看那么多决定」
- **No timed wake-up for now:** 「定时唤醒，我觉得还是保留一点吧，先不要用」
- **`/goal` and `/loop`:** 「go 和 loop 现在也慢慢地融合进模型或者 harness 都内置了，不需要显式去设置」
- **The block's sentence** went through four versions: 「你现在描述的是一个很笼统的概念…这东西应该有一个名词去讲它，而不是描述什么什么」; 「你看一下到底是什么问题，从全局的角度看」; 「你看一下这句话是不是在绕？」; 「可以，换上这句」

### The lighter form (D20261224-15, D20261225-1)

- **「你自己推进」「我会不在一段时间」**
  - 2026-12-24, in the skills repository: 「我会不在一段时间，你自己推进，回头向我汇报。其实，这种时候也是类似无人值守的情况，但没有那么严格，就是我让你自己主动地向前推进。其实也适用于我们这种无人值守的，你看怎么设计一下比较合适？」
  - 2026-12-25, of the first wording, which covered only "the work in hand and what follows from it": 「我希望你有更高的自主性，而不是说手头事务忙完就好了，还是有点像无人值守一样，把能做的都做好，然后等我到，让我给你简报你做了什么就好了，或者让我做重要的选择或者判断，或者给什么方向之类的」
  - 2026-12-25, how the two differ: 「无人值守，那确实是跑一整晚的，所以要稍微严格一点。一般都是我组会前几天，我让你无人值守开始跑起来，特别是前一天……现在这种轻量版本的无人值守，实际上就是比较随意，让你自己往前推进。目标实际上还是整个项目的目标，就是负担不会那么重而已」
  - Said before in the projects, with no name for it: 「我会不在一段时间，你自己能先做的先做起来」 (11-05); 「我1h后回来」 (11-10); 「你自己推进项目，并优化」 (12-02); 「因为马上我就不在了，你整体自己盯好」 (12-08).

### Before the user leaves

- **A guard outside the session tells the user when the run stands still** (D20261224-10): the user, 2026-12-24, of the nights an agent died unseen, chose one push to the phone per standstill, and no added retries: 「也不是用刻意去，出错了就重试，因为本身 Claude Code 都有这些机制的」
- **`watch.py wait` is the same in Claude Code and Codex, and nothing piles up behind a long turn** (D20261224-11, -12): 2026-12-24 「我是希望两者是统一的」; 2026-12-24 「监控脚本好像对 Codex 不太支持，它就连续一直发各种通知，干扰了主进程的工作」; 2026-12-09, diffusion, under some sixty queued events: 「关掉监视器，这种通知现在没意义了，不要让它打扰到你工作」
- **What you say back has the four parts**
  - Incident: the one time the say-back was done well, the user widened the scope within two minutes.

### From the projects' sessions, read 2026-12-24 (D20261224-4)

- Is the run on: 2026-12-08 「现在无人值守的状态应该是开启的吧？」; 2026-12-11 「是不是最近有无人值守计划还在进行？」; 2026-12-24, when a run still marked as on made the agent hurry past the user, who was going through the work with it: 「我还以为无人值守已经结束了，所以你会自己那么着急去推进」, 「我现在是有人在的地方，我要验收一下你做的东西的」.
- A usage limit near: 2026-12-18, in two projects, 「现在正在跑的，你就让他跑完吧。跑完就不要再派新的了。要确保GPU空下来后后续训练能正常切换上去」; 2026-12-11 「这是逐步收尾的一个提示，而不是说立刻就停掉」.
- Only the weekly limit winds a run down (D20261224-8): 2026-12-13, diffusion, 「注意用量可能不太够了，当然我指的是 5 小时限制。有一些不那么重要的任务可以用 opus subagent……5h限制是可以自己恢复的」.
- Which cards: 2026-12-13, hc_deduction, 「我在一开始无人值守的时候不是讲过了吗？你能用哪些显卡，很明确的呀」. Where they named none, the project's cards are free to use.
- What they send while the run is on does not stop it: 2026-12-11, hc_deduction, 「你别被我打断了，你继续你的主任务」; 2026-12-13 「我怎么感觉你现在是停下来在等我了」. So nothing is asked when they are back; the run follows their pace over the results and ends on their word.
- Not every word of theirs: 2026-12-22, in this repository, 「它会把我所有的话都记下来，包括一些乱七八糟的，或者我问的一些不是决策的、不重要的原话都记下来了」.

## maintaining

### What earns a line

- **A rule enters the common rules when it states a principle**
  - 「并不是所有的决定或者很细的内容都要加进这个 howwework 里面，里面加入的内容一般都是比较常用、经常提起的。像一些针对项目或者很细节的内容，我觉得没有必要」
- **How often the user has said something is evidence, not the test**
  - 「也不是说我第二次提到你就马上记，你也是根据它背后的原则规则来的」
- **Rules come from what went well as much as from corrections**
  - 「有些用得好的，我觉得还不错的，挺满意的，能提高效率的，你可以记」
- **Length is no measure, in either direction**
  - 「篇幅不是问题啊……只要能把原则、规则讲清楚就好了」

### Reconciling the projects

- **Changes in a project are made from here**
  - 2026-11-14, of what git cannot bring back: 「如果有一些要删的或者比较大的改动的，没有git跟踪的，你进项目那边的archive」
  - 2026-12-08, of projects with a session running (until then they waited for the next pass): 「你现在可以同步的吧？因为我感觉你同步过去，包括通用快同步过去，好像不太影响现在正在工作的项目，应该不会同时去写同一份文件的吧」; then 「我觉得有一些你这边同步的操作，不仅仅是通用快，还有一些 conventions，以及记忆的整理，所有的内容都可以做，所有同步任务也都可以做把。正在进行的项目为啥不能做？只要不是同时修改同一个文件就行吧。」 The same day diffusion's session swept an uncommitted edit made from here into its own commit: hence commit at once (D20261208-16).

### Committing and releasing a change

- **Before a change is committed** (one pass since 2026-12-22, D20261222-3)
  - 「你反正提交前最后一遍要在自己做对话这边，用设计原则全部过一下，还有Writing for agent.」
  - 2026-11-23, of the third measure: 「现在最后的检查，包括你所有的设计原则思路都是整体对着设计原则和 writing-for-agents 再加上 doctor prompt-audit」
- **The public repository is scanned before a push**
  - The user's bar for what a quoted sentence may show: 「只要不是那种直接能定位到学校的，或者说一些凭证信息，应该是无所谓的吧」

### How a rule is proposed

- **They steer by its direction: tell it in brief … keep the line-by-line comparison in a file** (D20261222-3; until 2026-12-22 one place per message, with the original, the proposal and the Chinese of each, and the draft reviewed by the advisor)
  - 2026-12-22, after seventeen changes shown with the original and the proposal of each: 「你跟我讲一下现在变动的大体思路，因为我不会细致到去看每一句话，我只是要把握大致方向。给我一份简要但包含一些重要信息的内容」
- **A change the user has not asked for is told to them first** (D20261208-5, -6, -7; before, every change was)
  - 2026-12-08, on a brief of five places for the agents-kept-alive issue, whose rule the user had stated in two projects: 「我记得这个我当时讲得很清楚，当时给的指令很清楚，具体怎么做也很清楚。你这个应该能自己和advisor去判断优化，然后做好。去做吧」
  - Shown the conflict with "lands only on their yes" and the proposal (what they said is carried out and reported, what they have not said is shown first): 「可以改」
  - The guard (D20261208-6), the same day: 「只由我讲的话，现在是不是已经变成我讲的话再加你和 advisor 商讨出来的那个方案？」; shown that the report would mark their words and the additions apart, and an added requirement go to them first: 「可以」
  - The wording (D20261208-7): shown a version with three branches, 「你看一下，这样是不是有点绕，还是说这样是比较最优的方案？和Advisor讨论过了吗？」; shown a fourth, 「我还是不满意，你按照我们的设计原则过一遍」. The pass found that who decides what already stands in the block (*Who decides what*), and that the paragraph had given it a second home; the change came down to the scope words.

### From going through the rewritten files with the user, 2026-12-24 (D20261224-4)

- Adopting, an overtaken rule is dropped whole: in hc_deduction the user's word on test cases had been added beside the old rule, whose tags three experiments went on using. What the user sees of an adoption is a brief: 2026-12-05, network, 「因为我不会看很多，我只是把握大方向或者一些重要的决策」.

- Start from what happened: 「因为我真实的使用场景才是有用的，对你整个提升有用的，而不是说仅仅根据标尺来，要根据实际情况来」.
- A direction, not a list: 「也不要约束得太死，因为每个问题还不一样……我说的只是一个方向，不是绝对啊」.
- One project's matter stays there: 「你要知道 HWW 是整一套系统，它适配于各个项目，而不是某一个项目。你不要把某一个项目独有的东西给加进来」.
- A rejected practice goes everywhere: 「为什么每次都会冒出来，每次都这么做？我觉得我已经讲过很多遍了，开发集没必要」. It stood in the first version of the rules, in a template's example, in the design principles and in two projects' own files.
- What they are shown: 「改动点个头，你给我看一下改动是什么样。你什么都不给我看，标的信息都不给我，我怎么点头啊？」; 「你主要没讲清背景，我根本就不知道你在讲什么」.
- What is left out: 「有些 reference 是没必要的，不要过多地写了」; 「其他的也一样。我不知道我们之前过的那些是否会存在一样的毛病」. The adopting reference went into maintaining, and lines said twice or without a source went from eight others.
- The main line: 「我们主干的东西不要落下，不要被零零散散的东西给打碎了进度」; 「有一些翻新过程中本身就涉及到的 issue，你可以顺带解决」.

## project-rules (a reference until 2026-12-22; its rules now stand in the head the script writes into `docs/rules.md`, D20261222-22)

### Sources: `docs/rules-sources.md`

- **The one home of where the project's rules came from** (D20261208-11): until 2026-12-08 it went on "kept in Chinese"; the user's words are under records, *What holds for every record*.

### The rules file

- **A change to what a rule there says is shown to the user first; an edit that leaves every rule saying what it said is yours** (D20261207-1)
  - 2026-12-04, network, of a stale fact in the rules file put to the user: 「你这种问我干啥？这种不是很确定的吗？」
  - 2026-12-05, network, of the removal of a line on how things stand: 「这么细节的东西，你要问我吗？你不应该去和advisor商讨吗？」
  - This repository settled the same split for its own rule text on 2026-11-30 (D20261130-3). Until 2026-12-07 the sentence read "It is the user's file: a rewording, a merge or a removal there is shown to them first", from the role table of `docs/specs/20261123-how-we-work-project-rules-spec.md`.
