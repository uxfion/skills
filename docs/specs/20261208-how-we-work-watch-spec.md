# how-we-work：通用的监视器 `scripts/watch.py`

- **状态**：已冻结（2026-12-08 建成、发布，D20261208-3、-4、-8）。和 advisor 两轮：第一轮定了它是「盯和叫回」不是驱动脚本、事件写进文件、开放的 `check`、退出码照仓库的约定；第二轮定了看不见的状态每次挂上都报、每次探查有总时限、事件的身份、`until` 可以是一组。
- **来源**：issue `docs/issues/archive/20261202-how-we-work-agents-kept-alive-around-long-runs-fixed.md`（文末「通用的监视器脚本」一节）；规则 D20261208-2。用户：「脚本要不要写一个通用的」「你跟advisor探讨一下，怎么写这个监视器脚本比较好吧？」「按照我们的设计原则，这个东西应该是要存一个脚本的，因为很多场景会用到。但是要注意一点，就是要足够通用」「然后跟着我们三原则看一下」。
- **参考过的**：diffusion 的 `docs/tools/event_watchdog.py` 和 hc_deduction 移植扩展的那份，以及两边的测试（当作已经踩过的坑的清单）和真实的监视清单。只取事实，不照搬结构。

## 一、它是什么、不是什么

规则（D20261208-2）把长任务分成三样：任务本身和跑完之后不需要判断的活（取回、采样、打分），由项目自己的驱动脚本做，脱离会话；**盯**；**叫回 main agent 的路**。`watch.py` 只做后两样：按一份清单观察，看到事件就记下、打印、退出。它在 main agent 的会话里作为后台命令运行时，它的退出本身就是叫回的路（Claude Code 在后台命令结束时叫回 main agent）；别的 harness 由项目写几行转发（diffusion 在 Codex 上用 `codex queue`）。它不取回、不打分、不判断：看什么、等多久算停滞、项目特有的条件写成什么 `check`、事件来了怎么办，都是 agent 的。

**放在哪**：`how-we-work/scripts/watch.py`，自己是一个入口（`wait`、`items` 两个词），直接调用，不经过 `hww.py`。不单独成 skill：现在用它的只有照 how-we-work 规则干活的 agent，触发它的是通用块那句话，再写一份 skill 描述只是把同一个触发重复一遍；how-we-work 在每台机器上都装着，不用另装。真有别的 skill 要调用它、或不用 how-we-work 的项目要用时，再拆出去。设计原则 §3 *One entry, short words* 为此补了一句（一个 skill 带给别处单独调用的工具，可以作为自己的入口立在旁边），约定检查随之允许一个 skill 有几个入口。怎么用（分工、流程、清单的格式）只写在 `watch.py -h` 一处。

## 二、清单

一个 JSON 文件，放在它所盯的那条实验线的目录里。每一项一个名字，用一个键说明观察什么；`host` 是 SSH 别名，不写就是本机；本机的相对路径相对于清单所在目录。

| 键 | 观察 | 什么时候是事件 |
|---|---|---|
| `appears` | 一个路径或 glob | 每出现一个新的匹配文件（完成标记、失败标记、错误文件、计划里点名要看的快照、worker 的结果文件） |
| `grows`（可带 `after`） | 一个只追加的文件 | 多了新行；默认每一行都算，起跑到第一次挂上之间写的也算，`after: N` 跳过前 N 行（有旧历史的账本） |
| `stalls` + `quiet`（秒，必填） | 一个或几组 glob 的大小和修改时间 | 连续 `quiet` 秒没有任何变化；有变化就重新计时，报过之后也重新计时（一直不动就每满一次再报） |
| `exits` | 一个 pid 或 pid 文件 | 进程没了 |
| `free` + `below`（GiB，必填） | 一个路径所在的盘 | 剩余空间低于 `below` |
| `check` | 一条 shell 命令（在 `host` 上跑） | 退出 0 且输出和上次报的不同（输出就是这次发现的身份：计数到了哪一百、卡上是谁的 pid）；1 表示没事；其他退出码说明这条检查本身坏了，也报 |

任何一项都可以带 `until`：一个路径、glob 或它们的列表，其中任何一个出现，这项就不再报（跑完的任务，日志不动、进程退出都是正常的；一个单元写了 `FAILED`，它的 `exits` 和 `stalls` 也该闭嘴，否则一次失败叫醒三次）。先查进程和文件，后查 `until`：反过来，进程正常退出、标记刚写下的那一刻会被误报成 `exited`。清单顶层可设 `interval`（秒，可以是小数，默认 60）；几份清单一起盯时，按其中最小的那个间隔一轮查完全部。本机的 `check` 在清单所在目录里跑。

**关于任务的事件是「沿」**，同一件事只报一次，什么算同一件事：`appears` 按路径加修改时间（修好之后在同一路径再写一次 `FAILED`，会再报）；`exits` 按 pid 的值；`grows` 按读到的行数；停滞在恢复进展后再停才再报；空间回升后再跌才再报；`check` 变回 1 后再变 0 才再报。**监视器自己看不见的是「状态」**，每次挂上都报，直到恢复：一台主机连续三次查不了（连不上或超时；通用块：外因失败最多试三次）报 `unreachable`；`check` 本身坏了（退出码不是 0 或 1，或超时）报 `broken`。每次 ssh、每条 `check` 都有总时限，超时算一次失败，一轮不会卡住。

每一项每一轮最多一条记录：同一轮里 `appears` 出现了多个新文件，就一条记录带个数和前几个路径（第一次挂上一个已有很多错误文件的目录，不会刷屏）。

**定制怎么接**（D20261208-4）：要判断的事由任务自己的代码写标记，或者在计划里点名一个要看的输出；项目特有的条件由 agent 写成清单旁边的小程序，`check` 调用它：只看一次、打印看到的、退出 0 或 1、不存自己的状态，「报过什么」只由监视器的状态文件记。不做插件接口、不做按项的间隔、不做 JSON 字段过滤：shell 命令和文件就是每个 agent、每个 harness 都会的接口。

## 三、命令

```
watch.py wait SPEC...    等，直到某一轮观察到事件；把这一轮的所有事件记下、打印出来，退出 1
watch.py items SPEC...   只观察一轮：每一项现在的状态各一行；都在回应退出 0，有不回应的退出 1；什么都不写
```

- **几份清单一起盯**：每条线的清单在它自己的目录里，main agent 把还在跑的那几份一起交给一个 `watch`；跑完的那份不再交给它，所以不需要「全部结束就退出」的规则。
- **输出**：stdout 每个事件一行 JSON，`code` 是事件种类（`appeared`、`grew`、`stalled`、`exited`、`low_space`、`fired`、`broken`、`unreachable`），带 `spec`、`name`、`host`、`path`、`at`、相关文件的最后几行（`tail`）和 `hint`。退出码照 `hww.py` 的约定：1 表示有要你处理的事，stderr 以 `{"summary": …}` 结尾；2 表示清单读不了或不合格，stderr 最后一行 `{code, hint}`。
- **`items`** 用在依赖它之前：每一项一行，`code` 为 `ok` 或 `not_answering`（主机连不上、pid 文件不在或进程已死而 `until` 还没出现、`stalls` 一个文件也没匹配到、`check` 本身坏了、`free` 的路径不存在）。`appears` 还没出现不算不回应。
- **状态在文件里**：清单 `X.json` 旁边是 `X.state.json`（已报过的事件、每个 `stalls` 项上次的签名和开始不变的时刻、`grows` 已读到的行数）和 `X.events.jsonl`（每个事件追加一行）。事件在打印之前写进 `events.jsonl`，会话在打印后、读到之前断了也丢不了：恢复时先读它。停滞计时跨重启保留，重新挂上时不会把所有停滞时钟清零。
- **远程**：每台主机每轮一次 ssh（`BatchMode`、连接超时），一段 POSIX sh 把这台主机上的各项一起查完；glob 在远程展开。
- **监视器自己出错**（读不了状态文件、意外的异常）：退出 2，stderr 最后一行 `{code, hint}`，不静默。
- **测试事件**：`-h` 的例子里给出：一份只有一项 `appears: TEST` 的清单挂在后台，`touch TEST`，看到事件送达。

## 四、通用性的检验：把现有的清单改写成新形式

（主机名、路径用占位符；真实的改写放在 git 忽略的 `archive/20261208/20261202-how-we-work-agents-kept-alive-around-long-runs-reference/`里。）

- **diffusion，2026-12-03 的清单**：6 个 pid（4 个在远程）各带完成标记 → `exits` + `until`；6 组进度 → `stalls` + `quiet: 2400` + `until`；23 个完成标记和 16 个失败标记 → `appears`；2 个磁盘下限 → `free`。`notify_milestones` 只把 5 个完成标记设为叫醒、其余只记日志 → 新形式里不叫醒的就不写进清单，它们由驱动脚本的日志记着。全部能改写。
- **hc_deduction，2026-12-04 第 3 轮的清单**：2 个 pid → `exits`；「100 份 status 为 ok 的回执」→ `check: [ "$(grep -l '"status": *"ok"' …/receipts/*.mentor.json | wc -l)" -ge 100 ]`；「出现 status 为 failed 的回执」→ 同样一条 `check`；错误文件 glob → `appears`；停卡账本 → `grows`；进度 → `stalls`；本机盘和远程内存盘 → `free`。全部能改写；按 JSON 字段计数落到 `check`。
- **不是实验的两例**：一个 agy worker 的活（任务书点名结果文件 `README.md`）→ `appears` 结果文件 + `stalls` 它的输出目录（`quiet` 30 分钟）+ `appears` `BLOCKED.md`；一个大的 OCR 批处理或下载 → `stalls` 输出目录或部分文件 + `exits` 它的 pid + `appears` 完成标记。另如一台 vLLM 服务挂了：`check: ! curl -sf http://<host>:<port>/health`。
- **实际跑了一遍**（2026-12-08）：三份改写都用 `watch.py items` 查过，格式都合，远程的项都回应；hc 两份里各有 2 个 pid 已经不在（那几轮早已跑完，原清单没有 `until`），报了不回应，正是该报的。
- **一项在 *Watching* 里点名、文件看不出的事**：卡被别人的任务占了 → `check` 一条对比 `nvidia-smi` 上的进程和自己 pid 的命令。

## 五、规则文字随之改（都还没发布）

- 通用块 *Scripts for the certain*：「Waiting on a long job is one such step: once the job is seen running, a script (`~/.agents/skills/how-we-work/scripts/watch.py`) waits for it, and the main agent is called back only on an event that needs judgement.」（不写成「它叫回 main agent」：在 Codex 上要靠项目的转发才叫得回。）块 `rev 2026-12-08.1`。
- `training-servers` *Watching*：由 `watch.py` 盯（它的 `-h` 有清单和流程）；跑完之后的活是驱动脚本的、脱离会话、每一步留标记；事件的定义；agent 只在事件到了才看。*Fetching back* 由驱动脚本拉回。
- `subagents`：围着长任务，subagent 的完成条件是任务确认跑起来、脱离会话、驱动脚本已起、清单写好且 `watch.py items` 全部回应；交回清单路径，然后结束。
- `unattended` 表里一行：远程任务只有 main agent 会话里的 `watch.py wait` 在它的事件上返回，才会叫回 main agent。

## 六、测试

`how-we-work/tests/test_watch.py`，21 个端到端测试，用一个假的 `ssh`（放在 PATH 前面，把命令在本机 sh 里执行），时钟可控。覆盖两个项目测试里已经踩过的：一直有进展就永不报停滞；完成标记在场时进程退出不报；停着的时候出现的标记重新挂上时立刻报；远程 glob 展开和 pid 文件；一次 ssh 抖动不报、连续三次报；停滞报最新的那个文件的尾巴；`-n` 抓出没匹配到文件和死掉的 pid；`grows` 不报已有的行。加上新设计自己的：重新挂上不清零停滞时钟；事件写进 `events.jsonl`；`check` 的三种退出码。`tests/check_conventions.py` 的帮助和运行时检查覆盖 `watch.py` 这个入口（how-we-work 的 fixture 里两个入口各一组用例）。故意弄坏「重新挂上不清零停滞时钟」和「先查进程后查 until」各一次，对应的测试都报了错。

建成后 advisor 验收时又指出两处，已改并补了测试：`wait` 原先先存状态、后读尾巴和写事件文件，读尾巴时被杀会丢事件，改为先读尾巴、写事件文件，再存状态、再打印；远程程序经 stdin 送进 `sh -s`，一条读 stdin 的 `check` 会吞掉后面的程序，改为每条 `check` 接 `</dev/null`，程序末尾加结束标记，回复里没有它就算一轮失败（这条测试起初没抓到问题：本机的 `sh` 把短程序整段读进了缓冲，把程序加长到超过缓冲后才抓到）。

**真实的叫回路径**（2026-12-08，Claude Code）：在本会话里把 `watch.py wait` 挂成后台命令，`touch TEST` 后会话被叫回；harness 把退出码 1 标成 failed，事件行在命令的输出里，也在 `watch.events.jsonl` 里。`-h` 的流程按这个写了。事件的时间改用北京时间（通用块 *Records*：记录里的日期按用户的钟）。

**盲读检验**（2026-12-08，D20261208-4 之后）：一个新的 subagent 只看 `watch.py -h` 和一段任务描述（gpu1 上的模型调用：完成、每个新失败的回执、每 100 份成功回执、30 分钟没新回执、调度进程死掉、卡被别人占、内存盘余量），自己写清单和检查程序。照事先写好的 11 条预期，11 条都合：每个愿望一项、两个检查程序都只看一次不存状态不循环、计数只打印到了哪一百。它报了 7 处要猜的地方（`until` 在哪台主机上查、新文件算不算停滞的变化、第一次挂上时已有的文件报不报、pid 文件每轮重读否、stderr 算不算输出、主机上的工作目录、任务在主机上时清单放哪），都在 `-h` 里补了一句。预期、它写的文件和结果在`archive/20261208/20261202-how-we-work-agents-kept-alive-around-long-runs-reference/blind-read/`。

**真实主机**（2026-12-08，D20261208-4 之后）：在一台训练服务器上跑了 `items` 和 `wait`：远程 `check` 的两行输出（含制表符）原样带回，事件时间是北京时间；一条读 stdin 的检查之后的项照常回应；diffusion 改写的 35 项都回应。
