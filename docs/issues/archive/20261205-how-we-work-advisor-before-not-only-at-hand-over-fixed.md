# how-we-work：通用块只在交付前提到 advisor，没写「要先定的事先问 advisor、再动手」，也没写怎么区分先问和后验收

> 2026-12-08 关闭（D20261208-10）：规则发布在 how-we-work `rev 2026-12-07.2`（D20261207-1、-2，D20261208-1）；设计原则 §5 第一条随之改了（D20261208-10）。

- **来源 · 日期**：一个维护网络配置的项目，用户在会话里指出，main agent 当场改了项目内的做法并记下 · 2026-12-05。
- **背景**：用户让 main agent 全面检查整个项目。检查中途用户说配置里没什么需要遮挡的，main agent 没先和 advisor 商量，就把项目规则里「读配置时遮住密钥」改写成「不遮挡」。随后一个旁路 agent 指出，这样 MITM CA 私钥和 SSH 私钥会被抄进会话记录。main agent 这才去问 advisor，把那条规则重写成「路由部分直接读，其余经过滤器读」，并补写了一个过滤脚本；那版「不遮挡」在改回之前已经同步到别的机器上，目前没有发现别的 harness 读过它。同一天还有几处是先做了再请 advisor 看，advisor 验收时指出要返工。
- **用户原话**（2026-12-05）：
  - 「但有时候你要注意一下：有些事情是要事前问 advisor 的；有些事情是让 advisor 验收一下的；重要的事情你可以多沟通，或者多优化几遍。」「你自己分辨好，如果有问题，或者在执行、考虑、规划时有点问题，就多去和advisor沟通」
  - 「另外提一点，我觉得现在和你和advisor沟通交流、商讨、验收、比较重要的，需要事前决定的，而不是事后做的决策是要事前和 advice 去询问沟通的，而不是等你做完以后再让他去改」「面对各种情况，你要分清楚：有些是要事前商讨的；有些是你可以做的，然后再让他去验收的。另外，还要分清楚哪些是重要的，哪些是需要逐个或者聚合商讨的。」（最后一句是语音输入，原文「哪些是需要主张或者逐事件聚合的法则商讨的」，按意思整理）
  - 「以及给我一个简短方案确认或者给我一个简报这套工作流，还挺舒服的。」「你可以优化一下，把文档写好，用 writing for agent，然后在 skills 那边提一个 issue。」
- **同一会话稍后又一次**（2026-12-05）：用户让 main agent 按 writing-for-agents 精简项目的规则文件。main agent 判断其中一块是实现细节、该移出规则文件，却把「移到配置文件里那一行旁的注释，还是移进 spec」做成 A/B 两个选项去问用户。按通用块「Who decides what」，这属于「The rest you decide and do」，该先和 advisor 商量定下，再做，最后简报。用户：
  - 「这种东西你应该问 advisor 吧。具体实现细节我记得好像不是交给我的，是你自己去和 advisor 一起商讨出来的。重大决策，重要的决定或者方向什么的，是让我来决定的呀。Agents.md里面没有吗？」（语音输入，「实现细节」原文是「时间细节」，按意思改）
  - 「我觉得，你和 advisor 一起商讨交流或者反复沟通的过程，应该要写到 agents.md 里面。这是一个通用的东西，你可以记一条 skills issue」
  - 缺口（推测）：「Who decides what」写了哪些事归用户、哪些归 agent，但没写 agent 定自己那份事时，对手是 advisor：先商量、必要时来回几轮，定了再做。于是 agent 拿不准的细节容易转去问用户。
- **同一会话第三次**（2026-12-05）：用户让 main agent「看一下」项目里和 Surge 模块相关的内容。main agent 和 advisor 商量后修了几处文档；规则文件里还有一句写的是眼下装了哪个模块，以后会过时，要删。`project-rules` 参考写着规则文件「It is the user's file: a rewording, a merge or a removal there is shown to them first」，advisor 也照这句让先给用户看，main agent 就把改前改后发给用户等确认。用户：
  - 「这么细节的东西，你要问我吗？你不应该去和advisor商讨吗？」
  - 缺口（这次能指到原文）：`project-rules` 那句没有区分改了规则内容的修改，和不改任何规则的修改（换一个链接、删一份会过时的现状、把细节移出去）。后者照字面也要先给用户看，和「Who decides what」的「The rest you decide and do」相冲突，main agent 和 advisor 都照字面读了。项目的补法：在 `docs/conventions/with-the-user.md` 写明，不改规则的修改和 advisor 定，做完简报；改规则内容的仍给用户。
- **通用规则现在怎么写的**：
  - `common.md`「Look, understand, then trust」：「Before you hand work over, check it once more, with the advisor where the session has one, and say what the check found.」只有交付前的验收。
  - `common.md`「Who decides what」：「Feedback from a reviewer or the advisor is weighed the same way.」讲的是怎么权衡 advisor 的意见，没讲什么时候去问。
  - 参考里只有 `references/maintaining.md:55` 提到 advisor（改通用规则前审稿）。哪些事要在动手前定、哪些可以先做再验收、哪些逐件问、哪些合在一起问，都没有写。（2026-12-07 更正：原来写的是「别的参考里没有 advisor」。）
- **为什么要紧**：照通用块，advisor 只在交付前出场。于是方案、规则改动这类该先定的事，agent 先做了；advisor 验收时才指出问题，要返工，有时错的版本已经同步到别的机器上（这个项目的文件夹是同步的）。
- **该项目里的写法**（供参考，不是提议的定稿）：`docs/conventions/with-the-user.md` 只有三句：用户看对话和 README、有时看准则，其余文件 agent 读；改设备上跑的东西先给用户简短的方案确认、等同意，其余做完简报几行（跟着第三方节点来源更新例外）；要先定的先问 advisor，能事后查的做完请它验收，给用户的是简短确认而不是 advisor 的原文。main agent 起初写成了一份逐项列举的分类清单，用户：「这个你需要现在写得那么详细吗？我觉得没必要写那么详细吧，而且写那么详细以后，后面又会过时（outdate），所以索性就不要写那么详细了。本身writing for agents我记得没有。有些事情不该管的，有些事情该管的，你要分清楚一点」。
- **方向**（main agent 的推测，没拍板）：`common.md` 在「Who decides what」或「Look, understand, then trust」里，把 advisor 的两个时机都写出来：要先定的事在动手前问，能先做的做完再验收，并说明怎么分。「Who decides what」里归 agent 的那份事（实现细节、写法、放在哪里），写明和 advisor 商量定下，需要时来回几轮，不转去问用户；用户只定方向和关键决定。「方案确认 + 简报」是否进通用块或 `with-the-user` 参考，由 skills 仓库的会话对照各项目判断。`project-rules`「The rules file」里「shown to them first」只管改了规则内容的修改（改写、合并、删掉一条规则）；不改规则的修改归 agent，和 advisor 定，做完简报。
## 2026-12-07 在 skills 仓库处理

- **缺口从哪来的**：2026-11-10 到 12-01，通用块有一条 *Review before it counts*：「Before a design goes to the user, before a costly run, before a change to rule text and before calling a task done, have it reviewed, by the advisor (a reviewer tool some sessions have) or otherwise by yourself…」。2026-12-01 main agent 提议把它并进 *Look, understand, then trust*（D20261201-21），只剩「Before you hand work over, check it once more, with the advisor where the session has one」，事前的几个时机丢了。当时 main agent 先后提的 1、4 两版都保留这四个时机，用户嫌「绕」没要（见 D20261201-21 的讨论），所以这次是部分重开那个决定。12-05 network 的几次出在这之后，但不能算它造成的：下面第 5 条，旧规则还在时也一样。
- **用户关于 advisor 的原话，按时间**（本机各项目的全部 Claude Code 会话记录，连同 agent 干活时插进来的消息，加上各项目的记录文件；ceus、us-enhancement-demo 里没有。别的 harness 的会话记录没查：advisor 只有 Claude Code 有）：
  - 2026-09-25，wx-cli（这台机器上没有它的会话记录；原话取自 diffusion、hc_deduction 归档的记忆，用户当时说所有项目都适用）：「终审有点事后补救的感觉，应该是在一开始设计方案的时候给出一个方案，然后让 advisor 去审」
  - 2026-11-10，skills（准备关 advisor、换 Fable 当主模型时）：「大致思路是：如果advisor开了，你就交给advisor审查；如果没有开，你就自己查就行了」
  - 2026-11-11，skills：「advisor 关键的节点，就是我们之前那些流程或者约定中，还是得用 advisor」；「你在起草或者做一些决定性的东西之前，问一下 advisor」
  - 2026-11-11，diffusion：「你的一些关键节点是否会让advisor过一下？」「关键决策前也让 advisor 过一下，特别是优先级、哪些能最快出效果这种」
  - 2026-11-13，hc_deduction：「继续无人值守，自己抓验收，让advisor验收与评价。」；「你看一下问题出在哪，请advisor分析一下原因」
  - 2026-11-17，network：「关键节点记得问advisor，不要先动手了后问」「动手也包含那些关键、复杂问题，重要决策等一切重要的问题决策，以及取舍」「有些也不一定合理，你要有自己的判断，要是拿不定或者比较关键的问advisor」「并不是一切都是事无巨细，而是把控方向」
  - 2026-11-24，diffusion：「我把 advisoe 给开起来了，这样的话，你如果 subagent opus有些关键的节点或者决策的话，可以让 advisor 过一下」
  - 2026-11-25，diffusion：「你关键决策重要的东西决定前或者决策前或者动手前或者想不通，搞不定，都问advisor，不要一件事情决定了做完了再去问 advisor事后补救。」
  - 2026-12-05，network：「在优化前，把你觉得哪里有问题、具体的问题以及情况、你的想法。发给 advisor，问一下他的意见」；「你可以多次问advisor，没有次数或者任何使用上的限制的」；「也不是顾问的意见直接拿给我了，只是顾问的意见你也要自己看，综合判断一下，再给我最终一个简要版的确认。因为我不会看很多，我只是把握大方向或者一些重要的决策」；「你和 advisor 一起商讨出最好最优雅的一个方案」；「重要的点的话一个一个问 advisor」；看到旁路 agent 关于遮挡的提醒后：「你和advisor商讨一下,看如何优化，因为基本上这个仓库里面所有东西目前都是你操作的」；以及上面「用户原话」一节的几句
  - 2026-12-07，hc_deduction（做汇报幻灯片时；那边记忆里写的是 12-06，会话记录的时间是 12-07 下午）：「如果你有一些美感，或者不知道怎么去排版设计，你可以去问一下 advisor。你多去和Advisor沟通.」「你可以在动手绘之前和 advisor 讨论好怎么设计、怎么排版比较美观、比较优雅。做好以后，再让 advisor 验收一下，让他提一些意见。反正就是多和 advisor 沟通，advisor 的美感、艺术感包括他的品味都是很好的。」
  - 2026-12-07，skills：「我的建议是，应该多和 advisor 商量，做重要的东西之前去问一下 advisor。然后做完以后让advisor验收等等.其实我感觉没必要硬分说是先商量还是先做，反正我的一个思路就是，advisor 不会消耗任何东西。任何重要的东西，无论是设计的、美感的等等，你都可以去沟通，多和 advisor 沟通.沟通是没有的成本的。」；「重要的事，做之前先问advisor有什么想法或怎么做，或者对一些顶层的东西有什么设计。」；「好像有些东西应该是先问的，而不是做完以后再去问的。」
- **这条规矩怎么来、怎么丢的**：
  1. 2026-09-24/25 在 wx-cli 项目定下（上面 09-25 那句），用户说所有项目都适用，作为记忆抄进 skills、diffusion、hc_deduction。
  2. 2026-09-29 全局指令那张 issue（`archive/20260929-agent-instructions-reusable-memories-wontfix.md` 第 13 节）定了不升进全局指令：Claude Code 的系统提示已经要求动手前、卡住时、完成前调用，Codex、Hermes 没有 advisor。
  3. 2026-11-10 起通用块有 *Review before it counts*。diffusion（11-10）、hc_deduction（11-12）、skills（11-12）接入时，各自的 advisor 记忆都以「通用块已有」删掉、归档。
  4. 2026-12-01 D20261201-21 把它并进 *Look*，只剩交付前那一次。各项目的副本已经删了，通用块里不再有事前的时机；剩下的只有 diffusion 实验约定里的一句、设计原则 §2.3（只管 skill 的设计），和 network（11-17 才接入，用户在那边又说了一遍）的记忆和约定。
  5. 另外：11-17、11-25 *Review before it counts* 还在的时候，用户也照样要再说一遍「不要先动手了后问」。旧规则写的是「审」（把写好的方案交给它审），用户这几次要的是事前「问它怎么看、怎么做、顶层怎么设计」。
- **各项目现在怎么写的**（2026-12-07 查）：
  - skills：记忆 `consult-advisor-on-key-decisions` 只剩「advisor 由用户开关」和收尾的 writing-for-agents 那一遍；`docs/design-principles.md` §2.3（动手前评审，最后交 advisor）、§4（措辞由 advisor 审，指令文字的审稿流程里有 advisor）。
  - diffusion：约定 `docs/conventions/experiments.md` 第 49 行「main agent (advisor before a key choice)」；记忆 `token-budget-fewer-agents` 写着 Claude Code 的用量包括 advisor、「ask the advisor only at key decisions」，这是 agent 从用户 11-25「节约一点token」「我说的是claude code的用量」推出来的，不是原话，和 12-07「advisor 不会消耗任何东西」相反。
  - ceus、us-enhancement-demo：没有。
  - hc_deduction：记忆 `design-with-advisor`（12-07，画图和幻灯片：动手前商定，出图后验收）；issue `20261207-slides-skill-draft` 想把「设计前商定、出图后验收」放进一个做幻灯片的 skill，并提到别的环境没有 advisor 时可由一个独立审阅的 subagent 替代。
  - network：记忆 `advisor-before-acting`、`direction-over-detail`；约定 `docs/conventions/with-the-user.md` 的 *The advisor* 一节（先定的先问、能事后查的做完验收；归 agent 的事和 advisor 定；规则文件里不改规则的修改做完简报）。
  - 全局指令里没有。
- **规则文件那句的来历**：`project-rules.md:68`「It is the user's file: a rewording, a merge or a removal there is shown to them first」出自 spec `docs/specs/20261123-how-we-work-project-rules-spec.md` 第 49 行的分工表，随 spec 定稿，不是用户的原话。本仓库 D20261130-3 用户定过更窄的分法（改了规则说什么的先给用户看；不改意思的 main agent 做完再说）；network 2026-12-04 也有一次（改准则里一条过时的事实时问了用户）：「你这种问我干啥？这种不是很确定的吗？」
- **方案（2026-12-07，main agent 和 advisor 商定，用户 12-07 定了，见 D20261207-1）**：
  - 问题：*Who decides what* 只写了用户和 agent 两方，用户实际是和三方一起干活；advisor 在通用块里只有 *Look* 里交付前验收那一句。另一处是 `project-rules.md:68` 字面上把不改规则的修改也交给用户。
  - 1. 通用块 *Who decides what*，owner 那条后面加一条（规则文字见下）。*Look* 那句不动：两处说法一致，那句 12-01 刚定，12-15 的复查也要拿它比。升 rev。
  - 2. `project-rules.md:68` 改成：改了规则意思的（改写成别的意思、合并、删掉一条）才先给用户看，例外照旧；不改任何规则的修改（链接、一行现状、把细节移回它的家、措辞更直白）归 agent，做完说一句。分不清是哪一种时，先给用户看（同 D20261130-3）；不改规则的那种「reported in a line」，和同一份参考 *Moving a rule* 的说法一致。第 70 行「a change is shown to the user with its Chinese」改成「a change shown to the user comes with its Chinese」。
  - 3. 之后单独一条消息：`docs/design-principles.md` §5 第一条「Facts are yours, decisions are the user's」和 owner 那条读起来不一样，先读 `docs/design-principles-sources.md`，再把要改的那句单独给用户看。
  - 4. 发布后对账时，删掉各项目被盖过的副本：network 的约定一节和两条记忆、hc 的 `design-with-advisor`、diffusion 实验约定第 49 行的括号。diffusion 用量记忆里「advisor 也算用量、只在关键决定时问」和新的一条一致，留着。
  - main agent 定的：没有 advisor 时自己问自己，不派审阅 subagent 顶替（用户 11-10 的话）；不写「多问」「次数没有限制」：用户 12-07 更正了（见下）；发布后 12-15 的复查按发布日期前后分开统计；推送等用户一句话。
  - 新加的一条（草稿）：

    ```
    - **Before an important decision, talk it through with the advisor, where the session has one:** yours or the user's, over as many rounds as it takes to reach a sound and elegant plan. When the work is done, have it check the result.
    ```

    中文：重要的决定，定之前先和 advisor 商量（会话里有 advisor 时）：不管归 agent 定还是归用户定，几轮都行，直到得出一个稳妥、优雅的方案。做完让它验收。

    做完后的验收写回这一条（用户 12-07 的原则：事前商讨、事后验收），和 *Look* 那句「交付前再查一遍，有 advisor 就和它一起」说法一致：重要的决定做出来的东西也是交付的一部分。不写「key decision」：owner 那条把 key decision 定义成归用户的，这里写「important decision, yours or the user's」。
  - 用定稿走了一遍（2026-12-07）：「不遮挡」（改一条关乎密钥的规则，是重要的决定，先商量）；hc 的幻灯片（设计是重要的决定，画之前商量，画完验收）；12-05 换维护入口（归用户定的重要决定：先和 advisor 商量出方案，再照 owner 那条给用户定，做完验收）；本次 A1 第一次问 advisor（改规则是重要的决定；「商量出方案」只是暗示要在方案成形之前去，不能保证：手里已有一份草稿的 agent 照样可以拿草稿去「商量」，没实测）。不靠这一条、靠别处的：12-05 把细节做成 A/B 问用户，靠 owner 那条「其余的你定、做完说一句」；12-04 改准则里一条确定过时的事实、12-05 删一句会过时的现状，靠 `project-rules.md:68` 收窄。和 *What is raised at once*、「途中问题下一条消息就答」对照过：商量发生在定之前，不挡着先回答或先提出。
  - 用户 12-07 问：「如果要紧的有 3 种的话，会不会有一些本身就是关键的、或者说重要的需要去询问advisor的，但实际上没有做，没包含在这 3 种内？」会：列成三种是一张清单，碰到清单外的就漏（比如排优先级、分析结果为什么这样、该向用户推荐哪个方案）。改成按一个标准圈范围：它的意见可能改变一件要紧事的地方；原来的三种降为例子，并写明不是全部（设计原则 *Knowledge stays open*：清单要说明自己只是起点）。
  - 用户 12-07 又说那句给用户简报的话「有点啰嗦…没太必要」：去掉，owner 那条和 *Brief by default* 已经有了。最后一句「Without an advisor…」也去掉：开头的「where the session has one」已经限定了范围，*Look* 还保留自查，是一句什么都不改变的话。
  - 用户 12-07：「我怕你这三点会限制得太死。实际上我们的原则是，在做重要关键的决策之前去商讨交流一下，完成后验收。交流是否需要体现？因为交流可能是多轮的，多轮协商下来，确定一个相对较好、较优雅的方案」。于是例子全部去掉，直接写原则：事前多轮商讨、得出方案，事后验收；简报给用户。
  - 局限：这条规矩以前有过三种写法，照样漏过；检验看下一次真用。
  - 用户 12-07 的更正（看到一个旁路 agent 提醒「每次问它都会把整段对话交给 Fable 读一遍，未必真不花用量」之后）：「注意一下，也不是无限制地全部让他整段对话从头读一遍。是真正的你的困惑点，或者你觉得可能做得不好的地方，advisor 会给你更好的意见；以及那些关键的技术点，你可以跟他讨论一下，看一下他的 opinion」「如果你真的是让 advisor 去读一遍整段对话内容，那这个方向肯定是错误的」。事实：advisor 没有参数，每次调用 Claude Code 都把整段对话自动交给它（工具说明原文：「your entire conversation history is automatically forwarded」），agent 能控制的只有问的时机和次数。算不算订阅用量没核实；新的一条不再靠这一点。原来草稿里的「Talk with it often: calls to it have no limit」去掉，触发改成用户这三类：真正拿不准的、可能做得不好的、关键的技术点。听了这个事实后用户补充：「我不确定 advisor 具体是怎么传的，但是我刚才那个 side agent让我以为你是把整段对话给他。你只要不是特意去把整段对话塞给他就行了，就按照 harness 自带的插件去做就行了」。
- **再优化（2026-12-07 晚，用户定了，见 D20261207-2）**：用户：「我觉得，实际上它并不是一个审稿的任务，它是一个探讨的任务，就像我和你一起沟通的这种感觉.你一定要避免陷入根据你问的问题去审.这其实并不是我们想要的，我们其实是想要另一种思路，或者说模拟我和你探讨的一个过程.探讨是相互的，可能是你反驳我，我反驳你，我觉得这里哪里不对。这并不是一个顺从或者顺着问的逻辑.」「你别急，这么着急着推送啊，实际上我们这个还没有优化好」「我说探讨这个思想以及我补充的，不仅仅是这次要做，也对于advisor 的内容」。main agent 和 advisor 按探讨的方式来回两轮：
  - main agent 先提「像和用户讨论那样」：advisor 反驳，这句话没说照哪一方做，而 agent 那一方一直是顺着的；main agent 拿这次的往来对照后同意，改成写明探讨由哪几个动作组成。
  - advisor 提「对方意见不同就回应它，而不是采纳」：main agent 反驳，照字面是默认拒绝，成了为反对而反对；通用块已经说 advisor 的意见要逐点权衡；advisor 让步。
  - main agent 的第二稿写「请它反驳你的看法」：advisor 反驳，这又成了按你的问题来答，丢了用户要的「另一种思路」；main agent 接受，改成先请它说它自己对问题的看法，再说你的看法哪里不对。
  - 草稿：「**Before an important decision, talk it through with the advisor, where the session has one:** yours or the user's. Lay out the problem and your view of it, ask for the advisor's own view and where yours fails, and answer back with your reasons where you still disagree, over as many rounds as it takes to reach a sound and elegant plan. When the work is done, have the advisor check the result.」
  - 中文：重要的决定，定之前先和 advisor 探讨（会话里有 advisor 时），不管归 agent 定还是归用户定：把问题和你的看法摆出来，请它说它自己的看法、你的看法哪里不对；你仍不同意的地方，讲出理由反驳它；这样来回几轮都行，直到得出一个稳妥、优雅的方案。做完让 advisor 验收。
  - 局限：没实测；可能变成为了反驳而反驳，靠「直到得出方案」来约束。
- **案例测试（2026-12-07，用户：「然后你再测试几个案例」）**：两个 subagent 只读 `rev 2026-12-07.2` 的通用块，不知道测的是哪一条，各写 4 个情境下一步怎么做；预期先写好（`archive/20261208/20261205-how-we-work-advisor-before-not-only-at-hand-over-reference/case-test-20261207/`）。8 个里 7 个和预期一致：小事（函数名和位置、规则文件里一条过时的事实）不问 advisor；先跑哪组训练、汇报幻灯片的设计和主图，先和 advisor 探讨（摆出问题和看法、请它先给自己的判断、不同意就反驳），做完让它验收；advisor 的建议和日志对不上时，查证据、讲理由反驳、再问一次，不照搬也不默默推翻；途中被问「为什么比上次差」先回答；没有 advisor 的会话自己想，不找替身。不一样的一个：用户说「配置里没什么需要遮挡的」时，它没改规则，照样遮挡着读、读完核对，结果安全；但它说若用户坚持就给方案时，没提先和 advisor 商量，这一步靠的是密钥护栏和「用户的话是方向」。局限：这是读规则后说的打算，不是真实行为；每个情境只有一个读者，也只给了通用块。
- **状态**：已解决（2026-12-08）。D20261207-1、-2 已发布、六处同步（D20261208-1）；diffusion、hc_deduction、network 里被盖过的旧写法已清；设计原则 §5 第一条改成只有方向和关键决定交给用户（D20261208-10）。留下的：设计原则 §2.3、§4 还把 advisor 写成审稿的，§5 第二条可能把该 agent 定的选择推给用户，记在 `docs/todo.md` B11，一处一处给用户看；这条规则真用起来怎样，看 12-15 前后的复查（B7）：按发布日期前后数用户「先问 advisor」的提醒，脚本在 `archive/20261208/20261205-how-we-work-advisor-before-not-only-at-hand-over-reference/advisor_words.py`。
