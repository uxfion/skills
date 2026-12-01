# how-we-work：实验参考里哪些是通用的、有来源的，哪些是 main agent 自己推广的

- **来源 · 日期**：用户，在 skills 仓库的会话里 · 2026-12-01。
- **背景**：做派活那张 issue（`docs/issues/archive/20261130-how-we-work-other-harness-as-subagent-fixed.md`）时，从 `how-we-work/references/experiments.md` 里先后去掉了四处把运行和提交挂钩的地方（D20261201-5、-7）。改到 *Validating a heuristic* 一节的一句时，用户看不懂，并对整节、整份参考提出怀疑。
- **用户原话**：
  - 「什么叫做代码阈值严重程度的定义？我怎么感觉你之前写的非常的有问题呢？」
  - 选了「开一张 issue，去各项目查实际用过没有，再讨论删哪些、留哪些」之后：「A 我感觉你这段完全是有问题的，而且这个是通用的吗？感觉整整一节或者整个 experiment 好像都有问题」
- **现场**（main agent 2026-12-01 查到的）：
  - *Validating a heuristic* 一节（4 条，约 240 词）讲怎样检验一条自动判断的规则：看留出数据之前先定死规则、留出集看过就作废、盲评加对照、自己看关键的几例。
    - 「severity definitions（严重程度的定义）」这个词来自本仓库的 `docs/design-principles.md` §3 *Heuristics validated blind*，是做论文解析、PDF 版本判断这类规则时的做法；how-we-work 第一版（提交 `f928602`）几乎原样搬进了实验参考，没有解释。
    - `docs/how-we-work-sources.md` 里这一节没有任何条目：没有用户的话，也没有项目里的事故。设计原则那边唯一沾边的是用户 2026-10-12 的一句，讲探索分阶段回顾、最后简报，不是这套流程。
    - 写法是一套按顺序的流程规定。
  - 整份参考约 3,900 词，12 节。按节数的来源（`docs/how-we-work-sources.md` 的 *experiments* 部分）：

    | 节 | 规则条数（粗体开头的） | 来源条目 | 其中带用户原话 | 只有事故 |
    |---|---|---|---|---|
    | What an experiment leaves behind | 3 | 无这一节 | | |
    | One line of work, one directory | 成段写的 | 2 | 1 | 1 |
    | Environment and upstream code | 成段写的 | 4 | 4 | 0 |
    | Run records | 5（现 4） | 3 | 2 | 1 |
    | Before a run | 4 | 2 | 1 | 1 |
    | Looking | 4 | 5 | 5 | 0 |
    | With an expert's reference | 3 | 3 | 3 | 0 |
    | What a result may claim | 12 | 7 | 4 | 3 |
    | Validating a heuristic | 4 | 无这一节 | | |
    | When something turns out wrong | 4 | 2 | 2 | 0 |
    | From one run to the next | 4 | 2 | 2 | 0 |
    | On a training server | 成段写的 | 无这一节（已拆到 `training-servers`） | | |

    这张表只说明「来源文件里记了什么」，不说明规则对不对：有的规则来源没记全，有的节是成段写的数不出条数。
  - 2026-11-30 精简参考资料并按三原则过一遍时（提交 `ebbf959`），这一节没有被改动，`docs/issues/archive/20261126-how-we-work-references-not-read-at-trigger-fixed.md` 和决定记录里也没有对它的判断：那一遍没有看出它的问题。用户：「我知道你之前去优化的时候就没有看到过，不觉得这段有问题吗？」
  - *What a result may claim* 一节（2026-12-01 晚按三原则读过，没动）：开头一句「A conclusion says what was checked, and stops there」是好的；下面十二条平铺成一面条目墙，分不出轻重；有几条读不懂要做什么（「One set of data in several roles is checked role by role」「Candidates are chosen by the user's statement of the task」「A check is named for what it checks」），有几条是一次事故一条；调研里真出事的几种（只报检出率不报误报、没训完的排第一、查一个说全部）没有一条直接说，开头那一句已经管住了它们。
- **为什么要紧**：实验参考是各项目读得最多的一份。里面没有来源、从别处推广来的规定，项目里的 agent 分不出来，会照做，也会让用户读不懂自己的规则。「跑之前提交」就是这样一条：来自一次事故，没人选过，很少有人照做，却引出了一串补丁。
- **方向**（用户选的 A）：先查清事实，再和用户讨论删哪些、留哪些，现在不动文字。要查的：每一节、每一条在各项目里实际用上过没有（照做的痕迹、被项目约定盖过、从没遇到），以及它的来源是用户的话、项目里的事故，还是 main agent 的推广。和 `docs/issues/archive/20261130-how-we-work-experiment-conclusions-overstated-fixed.md` 一起做：两张都在讲结果凭什么可信。
- **状态**：open，还没开始查。用户 2026-12-01：「你不用去查，你留到那边的 issue 就行了。这边管该管的」（「艺术」是语音输入，记作 issue）：先记在这里，手上做的仍是派活那张。
