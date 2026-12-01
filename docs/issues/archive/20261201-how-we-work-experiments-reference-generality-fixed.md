> 已解决（2026-12-01，已发布）：整份参考不是都有问题，约 58 条规则里 30 条有用户的原话或项目里的事故作来源。删了从别处搬来或换个项目读不懂的三处（*Validating a heuristic* 整节、「The data records its own facts too」、「A check is named for what it checks」），两条读不懂的改成直白的话（D20261201-26）。遗留：按三原则过一遍时看到、没有动的几处（`status` 那条写得过细；「先小跑再全量」和通用块重复一半；*What a result may claim* 十一条平铺；目录和记录的固定名字各项目照做的不多），列在文末；要改时另开一张。这张没有参考资料文件夹。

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
- **状态**：已解决（2026-12-01），见文件开头。

## 查到的事实和提议（2026-12-01 夜，main agent；提议没拍板）

用户：「你继续做」「继续优化」。main agent 把 `how-we-work/references/experiments.md` 和 `maintaining.md` 整份读了，对了三样：每条规则的出处，各项目自己的实验约定，各项目实际的实验目录。

**出处。** 整份约 3,900 词，约 58 条规则。`docs/how-we-work-sources.md` 的 *experiments* 部分有 30 条带来源：24 条有用户的原话，6 条只有项目里的事故。另有两条在当初清点各项目规则的材料里查到来自项目（不覆盖以前的结果；一轮只改一组参数）。按节看：*Looking*（5 条）、*With an expert's reference*（4 条）、*Environment and upstream code*（4 条）每条都有用户的原话；*Validating a heuristic* 一条来源都没有，它的用词（heuristic、known-bad、severity）在当初收的用户原话和各项目规则清点里出现次数是 0，只在本仓库的 `docs/design-principles.md` §3 *Heuristics validated blind* 里有。

**实际用了哪些**（diffusion、ceus、hc_deduction 三个项目共 208 个实验目录，计数来自对目录和 README 的搜索，没有逐个读）：

| 参考里的规定 | 实际 |
|---|---|
| 一条线一个带日期的目录 | 接入之后的都是 |
| 每个实验一份 README | 170 个有；diffusion 11 月的实验照着示例的小节写（当时示例是中文的），hc_deduction 和 ceus 用各自的形式 |
| 实验日志 `docs/experiment-log.md` | 三个项目都在记 |
| `runs/<时间>.json` 运行记录 | 16 个目录里有（共 167 份）；diffusion 和 hc_deduction 在约定文件里写了自己的记录形式 |
| 每个实验自带环境 | 27 个；ceus 在约定文件里写明全项目共用一个环境 |
| `outputs/`、`preview/` | 16 个、6 个；diffusion 用的是 `out` |
| `docs/exploration-tree.md` | 只有 ceus 有 |
| *Validating a heuristic* 里的做法 | hc_deduction 的实验设计里有盲评和冻结，是它自己的研究规则；「混入已知好坏样本」没有项目用过 |

**main agent 的判断。** 整份参考不是都有问题：大多数规则是从用户的话和项目里的事故来的。真有问题的是三类：(1) 从别处搬来、项目里用不上的：*Validating a heuristic* 整节，和 *Run records* 里「The data records its own facts too」（那是本仓库设计原则里「事实在上游记」的推广）；(2) 一次事故留下、换个项目读不懂的：*What a result may claim* 里「A check is named for what it checks」；(3) 有来源但写得读不懂的：「One set of data in several roles is checked role by role」「Candidates are chosen by the user's statement of the task」等。目录和记录的那些固定名字，项目里照做的不多，但参考里本来就写着项目可以用自己的，先不动。

**提议（没拍板）。** 删：*Validating a heuristic* 整节；「The data records its own facts too」；「A check is named for what it checks」。改写成直白的话、意思不变：第 (3) 类，由 main agent 改完报告。别的不动。

## 改了什么，还留着什么（2026-12-01 夜，D20261201-26）

用户：「按照你的推荐来。要符合我们的三原则，有时候你可能会忘记，必要的时候你要去读」。改之前把设计原则 §3、§4，writing-for-agents 和 prompt-audit 重读了一遍。

改了的：删 *Validating a heuristic* 整节、「The data records its own facts too」、「A check is named for what it checks」；两条读不懂的改成直白的话；一句重复去掉；一处补上已有的限定。约 3,900 词变成约 3,600 词。

按三原则过一遍时看到、没有动的（不在用户点头的范围内，改不改以后再说）：

- *Run records* 里 `status` 那一条把四个取值和「续跑算同一次运行」写得很细，属于给判断性的事写死了做法。
- *Before a run* 的「A small run before the full one」和通用块 *Guardrails* 的「Before a full run, run a small one」重复了一半。
- *What a result may claim* 还是十一条平铺，其中几条是模型本来就知道的研究常识；调研的结论是这类规则在不在都不影响出不出事，出事是因为交出去之前没查。
- 目录和记录的固定名字（`runs/`、`outputs/`、`preview/`、每个实验自带环境）各项目照做的不多；参考里已经写了项目可以用自己的形式。

