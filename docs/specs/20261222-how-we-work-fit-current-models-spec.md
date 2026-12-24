# 规则按当前模型优化：只写结果和约束，做法交给 agent

- **状态**：已发布（2026-12-24，D20261224-14）。五步的顺序是用户定的（D20261222-1）。还剩七节「效果」：在项目里用一两周后看。
- **入口**：六节是五步计划，压缩或换会话后先读它，看「进度」一栏。三节是写规则的判据，四节是通用块动手之前的分析（定稿以 `common.md` 为准），五节是各份参考。
- **不用读的**：二节是查到的结构，改某一份之前查它牵连谁时才读。
- **范围**：全局文件、设计原则、how-we-work、其他 skill 的规则文字、本仓库的记忆。`docs/issues/` 里开着的 issue 不进主线。

## 一、问题

用户，2026-12-22：

- 「现在模型已经从我之前常用的 Opus 5.5 换到了 Opus 5.6，所以你现在需要全面优化。」「找出所有限制你自主决策、探索更优方案和发挥创造力的冗余规则，尤其是那些由我提前规定、实际上可以由你自主决定的执行步骤。重点是how-we-work的优化，有必要重构。」
- 「advisor 已经被 deprecated 了，所以我们未来应该会关掉 advisor」
- 「当前已有的 issue 先暂时不管它吧，等到真的碰到这个问题、真要改这个文件了，再顺便看一下这个 issue。因为如果一切都考虑的话，项目整个优化的进程都推进不了」
- 「现在实际上，我们要把 1. ~/.claude/CLAUDE.md做优化 2. 优化我们仓库中顶层设计的那些东西，比如尺子等，设计hww的设计原则 3. 最必要的 common 块优化，并同步我们自己的仓库 4. 再去优化下面的规则/工作流/偏好 5. 最后才是issue」
- 「但有一个问题啊，就是设计原则，它现在其实也是老的，可能要优化」
- 「因为我们的 HWW 是统一包括本仓库及各个仓库的顶层 instruction（或者说我的偏好，如何和我一起工作？），所以我们优先改的是这个。」「你需要整体排查一下，了解其结构，然后整体设计一下修改顺序」

三个原因：

1. **步骤写得太细。** 固定的章节顺序、整页示例、跑完实验之后的步骤，替 agent 做了它能自己判断的事。
2. **参考资料太长，所以没被读。** 2026-12-09 到 12-22，diffusion、hc_deduction、ceus、network 四个项目 65 段会话（按压缩切开），该读的参考 182 次里整份读过 64 次（35%）；65 段里 9 段读全了。分开看：experiments 25/59，subagents 26/52，layout 4/49，literature 4/15，reports 5/7。判断「该读」靠脚本认命令和路径，是粗数。2026-11-30 那次是 18%。
3. **同一条规则有几个家，检查叠了几层。** 交付前再查一遍、advisor 事前探讨和事后验收、文档做完再过一遍，都叠在模型自己的检查上。12-09 以来上面几个项目的 advisor 有耗时记录的 209 次，合计 7.4 小时。

官方指南（`https://claude.dev/blog/getting-the-most-out-of-opus-5-6.md`）和 prompt-audit 的方向一致：给目标和验收办法，不写步骤；写明检查到什么程度；别的 agent 的意见不是命令。**没有的证据**：Opus 5.6 在这些项目里还没有用过，改完要用同一个扫描再量。这些规则 Fable 5.2 和 Codex 也读，正文不写模型名。

## 二、现在的结构

### 四层，上层管下层

| 层 | 在哪 | 谁读、什么时候 |
|---|---|---|
| 设计原则，加上 maintaining | `docs/design-principles.md`（32.5 KB）、`references/maintaining.md`（13.8 KB） | 只有本仓库；改规则时。它们是改规则的尺子和手续 |
| 通用块 | `common.md`（20.0 KB），同步进六个项目的 `AGENTS.md` | 每个项目、每一轮 |
| 参考 | `references/` 十三份（共 175 KB）；项目读的是 `~/.agents/skills/how-we-work/` 里装好的那份 | 做那类活之前 |
| 项目自己的 | 各项目的 `docs/rules.md`、`docs/conventions/<参考名>.md`、`.memory/` | 跟着同名参考读；和通用规则不同时以它为准 |

本仓库的 `how-we-work/` 在推送并重装之前不对任何项目生效。所以可以分步改、分步提交，中间状态不影响在跑的会话。

### 谁指着谁

| 被指的 | 指着它的 | 含义 |
|---|---|---|
| 通用块 | 除 subagents 外的十二份参考，adopting 22 处、maintaining 12 处、reports 10 处 | 通用块先定，参考才知道哪些不用再说 |
| records *Keeping records true* | experiments、layout、literature、reports | 小节名留着，records 先于这四份定 |
| experiments *What a result may claim* | literature、papers、reports | 小节名留着，experiments 先于这三份定 |
| reports *What the page claims*、*One voice*、*Words* | papers | reports 先于 papers |
| layout 的地图 | experiments、literature、reports 的「放哪」 | layout 和 records 一起先定 |
| 通用块 *Who decides what* | network 五处，papers、unattended、with-the-user | 小节名留着 |
| records *To-do* | 五个项目 `docs/todo.md` 的开头 | 小节名留着 |

其他 skill 不指着 how-we-work，改它不牵连它们。

### 脚本和测试锁住的

- **参考的文件名**：`hww.py` 从文件名得出有哪几类约定文件，`NOT_KINDS` 列出不收约定文件的四份。各项目现有 22 份约定文件按这些名字放着。
- **参考开头的 `trigger`**：必须和通用块 *When to read what* 的那一行逐字相同（测试 `Heads`）。
- **参考开头的 `description`**：同步时抄进各项目 `docs/rules.md` 的开头。
- **`rev`**：通用块一改就要换（测试 `Rev`）。装着的版本比项目里的旧时，同步会拒绝，所以**退回旧版也要用新的 `rev` 往前发**。
- **脚本提示里点名的小节**：通用块 *How a rule grows*、project-rules *Which file*。

## 三、设计

一条规则留下，要属于四样之一：要达到的结果；用户的偏好或决定；agent 查不到的事实（连同理由）；安全线或难撤回的事。只说「怎么做、按什么顺序」的，删。

**放哪一层，看漏了会怎样。** 每一轮都用得上，或者漏一次就难补救的，放通用块，写成一句约束。只在一类活里用得上的，放那份参考。11 月的调研里，禁令几乎没被破过，「做到一半记得去做某事」压缩后就丢；所以通用块里不放这种提醒，改写成结果。

**参考短到值得整份读。** 篇幅不是指标，标准是上面四样；长示例和模板移出正文。

**条目模板成为文件。** 决定、待办、issue、spec、实验 README 这些格式放 `how-we-work/templates/`，建记录时复制，参考里只留每种记录收什么、怎么保持现状。

**文件名和被指着的小节名不变。** 2026-12-22 早些时候给用户的清单里写过「把 project-rules 并进 records」，查完牵连后改为不并：脚本、测试、通用块和四份参考都点名它，并掉只省一个文件，不省内容；改成把它写短。

## 四、通用块每一条的去向

下表是第一稿（rev 2026-12-22）的样子；同日精简后每条的去向见 `archive/20261222/how-we-work-fit-current-models/common-block-lean-ledger.md`（D20261222-5）。试用期间参考资料还是旧的，所以表里要移走的内容，先查旧参考里有没有：有的直接去掉，没有的先留在块里，到第 4 步再移。

| 现在的条目 | 去向 |
|---|---|
| 开头、会话开始时的同步 | 留，写短 |
| Efficient and elegant | 留主干；许可证缩成括号里几个字（用户定过，别的项目看不到设计原则） |
| Context over control | 留 |
| Scripts for the certain | 留，写短；等长任务用 `watch.py` 那句留 |
| Look, understand, then trust | 留「先看图再信数字」「问为什么」；「交付前再检查一遍，有 advisor 的和它一起」换成检查量：改了什么查什么，查一次；难撤回的改动、要对外说的结论才多查 |
| When stuck | 留「两次没修好换角度、重述目标」「外部原因最多试三次」；删逐字回答的自问 |
| State lives in files | 留 |
| The user's words are a direction | 留（用户多次纠正过） |
| How far a word reaches | 留 |
| Owner；A plan the user has seen | 并成一条：改变结果、范围或用户定过的事才回去问，实现细节自己定、做完说一句 |
| Before an important decision（advisor） | 删 |
| What is raised at once | 留，写短 |
| Facts are looked up | 留；加一句：别的 agent、评审、旧总结的说法都是待核实的线索，不是命令 |
| What binds | 留一句 |
| The whole first, then one question | 留要求，删长示例 |
| Brief by default；Say how long | 两条：*The user steers by direction*（要看的都在最后一条里，用完整的句子；长文档、方案按方向讲）和 *Before work the user will wait on*（做什么、大概多久）。「换阶段、改计划时说一句」没有写：官方说这类提示语是给直接调用 API 的程序用的 |
| 对比表的写法 | 留一句，细节在 reports |
| The main line | 留，写短 |
| Language by audience | 留；图里文字的细则归 reports（已有） |
| Plain names；用户原话的记录 | 留，写短 |
| Unattended runs | 只留开关的说法和「先读 unattended」 |
| Subagents | 留（两句） |
| Records | 留各类记录放哪；「现状重写、历史追加」留一句，其余 records 已有 |
| When to read what 的开头 | 改成：开始那类活时读，压缩后要用时再读；删「先把会经过的几类都读完」；一次调用读一份留下，因为输出太长会被截断 |
| When to read what 的十一行 | 留；只改了运行 skill 那一行，其余到第 4 步和参考开头一起改 |
| Guardrails 六条 | 都留，写短 |
| Git | 留；「收尾」那条写短 |
| Documents and memory | 「做完再用 writing-for-agents 过一遍」留（用户定的）；*How a rule grows* 写短，细节在 project-rules |

## 五、各份参考

| 参考 | 留 | 去掉 |
|---|---|---|
| with-the-user | 展示设计的顺序、背景从零讲起、「选了又带着担心」怎么接 | 和通用块重复的 |
| subagents | 最多 8 个、brief 要有什么、长任务起训就交回 | 派前派后的固定动作，改写成「它写到外面的由你归位」 |
| unattended | 为什么、唯一的停点、提前做到只差一句话、通知、会话怎么死的 | 目标文档从九部分减到五部分；重复的说法 |
| records | 每种记录收什么、*To-do*、*Keeping records true* | 模板移到文件；和 layout 重复的「放哪」表 |
| layout | 唯一的地图、看过的版本留着、归档、临时文件 | 和 records 重复的部分 |
| project-rules | 两个文件怎么分、哪些两处都不放 | 写法细则 |
| experiments | 一条线一个目录、环境、上游代码、运行记录必须能回答什么、先定判据、专家参照、*What a result may claim*、发现错了怎么办 | 「每轮一组参数」「先试兄弟方向」、跑后固定步骤、两个长示例（README 示例进模板） |
| training-servers | 几乎全部 | 只改写法 |
| reports | 用户的偏好、每页要回答什么、诚实要求、两条工具陷阱 | 小节六步顺序、页面框架表、HTML 整页示例、量出来的数值 |
| papers | 几乎全部 | 只改写法 |
| literature | 先查文献库、宽窄两种问题、「没有」要拿出检索、网站限制、论文分量 | 长示例表、固定的报告开头 |
| adopting | 全部 | 最后跟着改指针 |
| maintaining | 什么值得进规则、对账、发布步骤 | 提案和提交前的几道手续（第 2 步先改） |

## 六、五步计划

改之前的规则在标签 `rules-opus-5.5`；新版持续优化，暂时不打标签。每一步在本仓库里提交一次，写一条决定；规则移动时，用户原话的来源（`docs/how-we-work-sources.md`、`docs/design-principles-sources.md`）跟着移。审查用 `/root/dl/claude-guides/claude-api/shared/prompt-audit.md` ，以及 `/root/dl/claude-guides/` 里的官方指南和 Claude Code 最佳实践。

| 步 | 改什么 | 先给用户看什么 | 做完的标准 | 进度 |
|---|---|---|---|---|
| 1 | 全局文件 `~/.claude/CLAUDE.md`（源文件 `agent-instructions/CLAUDE.md`） | 改哪一句、改成什么 | 源文件和生效的那份一致 | ✅ 2026-12-22（D20261222-2） |
| 2 | 顶层设计：`docs/design-principles.md` 整份，maintaining 里改规则的手续 | 全部改动的预览：原文、改成什么、为什么 | 没有 advisor；对「怎么改规则」只有一种说法 | ✅ 2026-12-22（D20261222-3） |
| 3 | 通用块 `how-we-work/common.md`，只同步本仓库 | 整份新稿 | 测试通过；被指着的小节名都在；本仓库的 `AGENTS.md` 已更新，其他项目不变 | ✅ 2026-12-22（D20261222-4）；同日又按 `CLAUDE.md` 的标准精简了一轮（D20261222-5 到 -8，rev 2026-12-22.8），用户定稿：「可以，定稿，先在本仓库试用」；同时改了设计原则第二轮 14 处和审计 10 处；已推送，未重装 |
| 4 | 下面的规则、工作流、偏好 | 会改变规则意思的地方 | 见下 | ✅ 2026-12-22（D20261222-17 到 -28），提交在本地；第 7 条（推送、重装、在科研项目里试）等用户 |
| 5 | issue | 逐张掂量要不要修 | | how-we-work 的六张已处理，重装后在项目里看到照做再关；其他 skill 的还没动 |

### 第 1 步：全局文件

边界：只放在任何目录都成立的环境事实和工具规定；怎么和用户合作归通用块（用户 2026-11-10 定过，常用偏好不进全局指令）。Python 和 CLI 两节不动。记忆一节改成所有项目直接用 `.memory/`，有旧记忆要搬才问一次。

### 第 2 步：顶层设计

设计原则是上游的尺子：只优化，不因为下游也写了就删；每处改动先给用户看。要改的：

1. 写死的流程：§2 几个角度的评审加 advisor；§4 改一句指令也要逐句走一轮。改成写明什么情况需要第二双眼睛。
2. 默认派 subagent：§1 小判断和阅读、设计一律派出去。改成少量由 main agent 自己做，成批或可独立的大块才派。成批时一件一个、浏览器操作用便宜模型，都不变（用户 10 月定的）。
3. §1 照流程一步步走：改成结果和安全线必须守住，中间怎么走可以变。
4. 落后的说法：advisor 三处；`docs/todo.md` B11 记着的几处。
5. §3 命令行约定不挪：内容没过时，单独成文件只是换个摆法。

maintaining 里改规则的手续跟着它改：改动按整张清单给用户看；动笔时照标准写，提交前通读一次。

### 第 3 步：通用块

按四节写整份新稿。*When to read what* 里「its `SKILL.md`, followed as written」一行，跟着设计原则 §1「运行 skill 看结果」改。同步用本仓库里的脚本，不推送、不重装。装着的那份会比本仓库的块旧，所以试用期间每次开会话，同步会提示 `older_common`，不用照它重装。

### 第 4 步：下面的规则、工作流、偏好

每改一份之前，先按设计原则 *The measure* 通读一遍：那份文档、官方的最佳实践、点名的四篇博客、对应的官方页（D20261222-9）。

顺序由谁引用谁决定（二节）：

1. with-the-user、subagents、unattended：接住通用块移走的内容。unattended 从官方资料里带走这几条（D20261222-10）：
   - 离开前过五个问题：知道什么叫做完吗、能自己检查吗、准许动什么、什么会让它停、结果放哪里谁来点头（*Best practices*，*Let Claude run without you*）。
   - 长任务常见的三种走样：做了一部分就说做完、偏袒自己的结果、几次压缩后偏离目标（*Dynamic workflows*）；任务清单放在文件里，做完一项勾一项。
   - `/goal`：条件写成一个能量出来的终点、怎么证明、不许动什么，可以带「最多多少轮」；后台任务在跑时不判，30 分钟后来查一次；到用量上限会暂停，恢复后接着跑；恢复会话时目标还在（*goal*）。
   - 读书笔记里还有一批候选（权限被拦、机器睡眠、花费上限、汇报前重查等，`/root/dl/claude-guides/notes/2026-12-22/A-long-runs.md`）：只挑没有它夜里就会停住或走错的，其余知道就行（D20261222-13）。
   - 改之前通读 *How we built Claude Code auto mode*。
   - **with-the-user 撤掉了**（2026-12-22，D20261222-20），三处进了通用块，rev 2026-12-22.16。
   - **subagents 已定稿**（2026-12-22，D20261222-21），四条，验收后 rev 2026-12-22.18。
   - **unattended 已定稿**（2026-12-22，D20261222-17）。下面是定稿之前的材料和讨论，以决定和文档本身为准。
   - 结构（用户 2026-12-22：「可以，反正我们现在很多项目都跑过无人值守…你可以自己去调研查看一下实际情况，然后再根据我们的标尺来」；之后按三个项目 12 月十几轮的真实记录和 debate subagent 第二轮改过，材料在 `archive/20261224/20261222-how-we-work-subagent-in-place-of-advisor-reference/`）：为什么跑；什么直接做、什么准备好、什么等用户；离开前（含 `/goal` 那行）；不在时（停的标准、任务能在会话断掉后接着跑、推送）；回来时（先对账再简报）；运行文档。
   - 真实记录里的要点：最惨的几夜是 agent 自己断掉（内存用光、账号失效、机器卡死），排在服务器上的任务照常跑完；停得太早，或者干等一个任务时不做别的；压缩后 26 次里只有 2 次重读这份参考；流水记录盖住了现状；「等用户的」过期；`/goal` 有一次不认「我们要关闭这边的session」。操作被拦没有耽误过一次。
   - 运行文档：状态；现在（最上面，随时重写：什么在哪里跑、到几点，接下来按顺序做什么、各为目标出什么力，断了怎么接，什么等用户）；用户的话和目标（写一次）；记录（只往后加）。
   - 压缩后一定会回来的只有通用块、`/goal` 那行和 hook，所以夜里最要紧的一条放在前两处，不写进运行文档。
   - 用户 2026-12-22 定的取材范围：「不要过度依赖旧的东西，肯定是近一两个月的」；「主要是看 Claude Code 的官方文档、博客和最佳实践」；Codex「稍微了解一下」。
   - 新思路（没拍板）：从「防它停下来」换成「给它结果，让它循环着往前推」：看现状，选对目标最有用的一步，做，看结果，更新「现在」，再选下一步。依据：chaos loop（交代结果和不能破的底线，难撤销的先问）；*The components of agent memory*（一页随时重写的目标、计划和下一步；告诉它记录是干什么用的，规定怎么记反而变差）；千 agent 证明费马大定理（agent 常把难事误判成做不了）；*Evidence from scaling agents*（手续太多会拖垮自己）。
   - 现成功能能接手的（没拍板；Claude Code 文档 2026-12-22 读的）：
     - 后台会话（`/bg`；*agent-view*）：关掉终端照跑，进程意外退出由 supervisor 重启，后台命令和 subagent 跟着过去，Monitor 会停；关机或 WSL 重启仍会停，要有人回一句才接着做。
     - `/loop` 和 `CronCreate`（*scheduled-tasks*）：会话空闲时按时把同一段提示重新发给 agent，压缩后也在；最长 30 天；agent 自己就能建。补 `/goal` 的缺口：有后台任务时 `/goal` 不判断，空闲检查三次就停。
     - `/goal`（2.1.354 起条件最长 8,000 字符）；登录失效会把它清掉。
     - 压缩后用 `SessionStart` hook 放回要紧内容（*hooks-guide*）；额度重置后自动继续，最多三次（*interactive-mode*）。
     - 没核实：`/bg` 之后 `/goal` 还在不在；本机 Codex 0.179.0 能不能开 persistent mode。
   - 三个项目的补读（12 月 2 日到 21 日）：`/goal` 只有约三分之一的会话设过；额度重置后 subagent 不会自己回来，要逐个叫；只写日志、不叫醒会话的监控造成两段空转；服务器上的队列遇到一步失败就停，当夜没人修；没有一次真正到过「唯一的停点」，也没有一次推送是 agent 发的。
   - 第三轮辩论（2026-12-22，旧的 debate subagent 和一个没看过前两轮的新的，各自得出）：
     - 一致：文档缩到四五百词，只留用户定的和这套环境特有的；「怎么让它继续」的规定、唯一的停点那套手续、会话怎么死的表、八部分的运行文档都去掉；`/goal` 降为可选。
     - 一致：通用块那句要讲目标，「接着做下一件」会鼓励瞎忙，要改成「做目标最需要的」。
     - 不一致：定时唤醒，旧的要写成开启时必做，新的只当名词提到；Bark，旧的留，新的要先试推成功才留。main agent 的取舍：唤醒写一句提示，不强制；Bark 留，因为什么时候推是用户定的。
     - 新的补出：`/goal` 若要设，写当晚要交的东西，这样能检验；会话死掉的主因是内存超限，不归这个仓库，记在用户本机专管 OOM 的地方；服务器上的队列要能跨过失败的一步，归 training-servers。
     - 更正前面的依据：chaos loop 每一圈有两个决定由用户点头，不是全程没人管；记忆那篇里小目录和大目录出自两代模型，不能证明是记法的功劳。
     - 「等我那一句话，会不会浪费第二天」是用户原话（`docs/issues/archive/20261110-how-we-work-fixed.md:395`），必须留。
   - 等用户定，一次一个：通用块 *Unattended runs* 最后一句。原句只要求留下能叫醒的东西，挂上监控就算照做。改过两版，用户都说有问题（「你现在描述的是一个很笼统的概念…这东西应该有一个名词去讲它」；「从全局的角度看」）；现在提的是讲目标的一句：「A run moves the project forward while the user is away: when one piece is done or waiting on a job, take up the next; pause only when everything left needs the user.」
   - 不进这份：agent 断掉或卡空着时由外部脚本推送，记进 `watch.py` 的 issue（20261208 那张）。
2. records、layout、project-rules，条目模板成为文件：别的参考都引用「东西放哪」。
3. experiments、training-servers：reports、papers、literature 引用它。
4. reports，然后 papers。
5. literature。
6. adopting、maintaining 其余部分、`SKILL.md`、`hww.py` 的提示文字：它们描述整体，最后写。
7. 推送、重装；先在一个科研项目（建议 ceus）里试实验和无人值守，再同步其余项目，并清掉各项目里被盖过的旧条目和 advisor 的说法。
8. 其他 skill 的规则文字：paper-fetch、paper-read 默认派 subagent 的几处，paper-fetch 里互相矛盾的一处，统一的个数和模型名（`docs/todo.md` B6）；参考文件是不是都从 `SKILL.md` 直接指到，超过 100 行的开头有没有目录（D20261222-10）。

改每一份时先问：没有这句，现在的模型会做错吗，harness 是不是已经管了；读到的要点不逐条往里放（D20261222-13）。要先试或要用户定的：一个 SessionStart hook，会话开始自动同步、压缩后提醒重读（改配置，用户定）。
9. 本仓库的记忆：合并讲同一件事的，删状态文件里的历史段落。

**官方文档对照出来的**（2026-12-22；依据和原文在 `archive/20261222/how-we-work-fit-current-models/official/`，A 规则和 skill 怎么写、B 派 subagent 和无人值守、C 检查和评审、D 博客和平台文档）：

- unattended：
  - 权限弹窗会让整晚的运行停住，现在没写；离开前说明会话在哪种权限模式、哪些操作会被拦。
  - 用量上限到了会自动续，最多三次；重置在 24 小时以后、会话已退出、电脑睡了半小时以上，都不会续。
  - 重启后用 `claude --continue`，后台命令不会回来，要重新开 `watch.py wait`。
  - 后台有命令在跑时 `/goal` 不检查，推进要靠 agent 自己；`/goal` 那行重写后要试一次。
  - 每项结果带上证据。
- subagents：同时干活的各管各的文件，要改同一批才开 worktree（只暂存、没提交的改动带不过去）；Explore 和 Plan 读不到 `AGENTS.md`，规则要写进任务说明；每次派之前先跑 `git status` 这一步去掉。
- adopting：项目留着 `CLAUDE.md` 时，Claude Code 就不读 `AGENTS.md`，要在里面导入 `@AGENTS.md`；`hww.py sync` 加一项检查。
- project-rules：跑检查的命令是该写进规则文件的，现在却列在「不要写」里。
- maintaining：两条规则打架时删一条，或写明谁优先；写清楚了还总被漏的规则，不加重语气，绝对不能破的交给钩子或禁止规则（用户否过一次用钩子提醒读参考，先问）。
- experiments：大花费运行前的评审，由没参与过的 subagent 做。reports：给人看的东西做第二轮。records：设计里写明怎样算完成。
- skill：how-we-work 和 uv-python 的描述；`paper-fetch/SKILL.md` 的 *Rules* 挪到靠前（压缩后只留开头约 5,000 token，现在它在最后）；超过 100 行的 5 份参考加目录；长示例逐个判断，固定输出格式的留短的，整页照抄的去掉。
- 要改设置、等用户定的：弹权限确认时推送到手机；`git push` 每次先问；关掉 Claude Code 自带的提交说明（会少掉开头的 git 状态）。

### 第 5 步：issue

改到某个文件时，顺便看有没有它的 issue；主线做完再逐张处理剩下的。

## 七、验收

- **测试**：改到 how-we-work 就跑它自己的测试一次；推送前跑一次全仓库的约定检查。
- **指针**：脚本查每个小节名的引用都有落点（`archive/20261222/how-we-work-fit-current-models/deps.py`，不入 git）。
- **走查**：推送之前拿三件真事从头走一遍：跑一个实验并写进组会页；做一次文献调研；无人值守一夜后交接。
- **效果**：同步到各项目一两周后重跑扫描（同一目录的 `rescan.py`），和一节的数字比；另看两种旧毛病有没有回来：让讨论却动了手，该自己定的也来问。

## 八、等用户的

1. 第 2 步的预览、第 3 步的整份新稿。
2. 第 4 步推送之前的同意，和先试哪个项目。
