# how-we-work：subagent 和 worker 的任务书、工作文件放在哪，没有通用规定，项目里各放各的

> 2026-12-24 关闭：`layout` 参考 *A task's working files*：按做的是什么放，不按谁做的放；过程和任务书进 `scratch/`，成品进它的家（D20261222-22）。

- **来源 · 日期**：一个临床 AI 研究项目里写论文的会话；用户在讨论一个文献查新 worker 的任务书该放哪时提出 · 2026-12-08。
- **背景**：
  - 这个项目 2026-11-27 定过一条约定：Codex worker 的任务书放在 `reports/<date>/workers/<name>/`，因为那一轮的 worker 都在给一次组会汇报做分析，成品就是汇报的材料。
  - 2026-12-08 main agent 派一个文献查新 worker 时照搬了这条，任务书放进 `reports/<date>/workers/novelty/`。可这份调研的报告按 literature 参考要写在 `research/<date>-<topic>.md`，进度文件在 `research/scratch/<date>-<topic>/`，于是同一个任务散在三处。
  - 同一天 main agent 自己用 scratch 也不一致：读论文的 subagent 先写进 `research/scratch/…`，读完再挪到正式位置；Codex 的任务书没用 scratch；图的草稿直接在图目录里迭代；预览放在会话临时目录。
  - 用户看出来后，问了几轮才定下：worker 和 subagent 同级，应该一样处理；不按执行者建 `workers/` 目录；每个任务有自己的 scratch，做完把成品挪到该去的地方。用户认为这应该是通用做法。
- **用户原话**（2026-12-08，按先后；「沃克」「walker」「沃克斯」是语音输入的 worker / workers，已按意思改正）：
  - 「其实我有点好奇啊，为什么work是放在report下面的呢？」
  - 「对啊，明明放在 research 下面是更合适的，但是如果单独建一个 work 的文件夹的话，我又觉得好像不太合适你综合考虑一下，和 advisor 商讨一下，看怎么规定这个事情。」
  - 「这样是最优解吗？但我感觉现在有点散乱，没有一个比较完善的归纳」
  - 「但实际上 worker 又是subagent同类别的同一级的，你应该在考虑他的时候，跟subagent一致，subagent会怎么做？」
  - 「对，你可以用好scratch这个文件夹。一般来说，都是在当前某一个任务下有一个 scratch，做完以后，该挪到哪或者该放到哪就放到哪。」「反正用好Scratch吧」
  - 「具体方案你都没拿给我看过啊，因为我现在看到你有时候用 Scratch，有时候不用 Scratch 的」
  - 「图 figures 为什么不走 scratch 啊？如果我用 worker 去画一些 figures 呢？对，我们不能再接 workers 这种目录了，因为是和 subagent 同级的。那 subagent 我让他平常做的时候，应该是用 scratch 的呀。其实这个东西应该是一个比较通用的做法，不仅仅是我们这个项目里面的。你可以先把我们自己项目写进 conventions 或者其他地方，然后给你提一条 issue 吧。因为我感觉 scratch worker 的工作目录，包括一些 task 的文档之类的，应该是 HWW 那边通用的设计。」
- **项目里先怎么做的**（2026-12-08，用户看过方案后）：
  - `docs/conventions/layout.md` 加一条：「Each task keeps its working files in a git-ignored `scratch/` folder in the home of what it produces, and moves what it produced to that home when it is done」。比如文献调研用 `research/scratch/<YYYYMMDD>-<topic>/`，为汇报做的分析用 `reports/<YYYYMMDD>/<task>/scratch/`，论文和它的图用 `manuscript/<paper>/scratch/<YYYYMMDD>-<topic>/`。scratch 里放下一个会话、subagent 或 worker 接着做需要的东西（任务书、笔记、进度、下载、草稿、试渲染）；只有本会话用的，放项目外的会话临时目录。给用户看的图版本带版本号放进图目录，草稿留在 scratch。任务验收后，scratch 里剩下的保留还是清空，在收尾时说明。实验按项目自己的实验约定。
  - `docs/conventions/subagents.md` 的 Task file 一条改为：「A worker is briefed like a subagent: one self-contained `TASK.md` in its task's scratch folder, and no folder is made per executor」，写入范围是这个 scratch 加上成品的家。
  - `.gitignore` 由只忽略 `/research/scratch/` 改为忽略所有 `scratch/`。
  - 查新的任务书挪到了 `research/scratch/<date>-<topic>/TASK.md`；以前的 `reports/<date>/workers/` 作为快照，保持原样。
- **通用规则现在怎么写的**：
  - 通用块（Words）：「A worker is a harness session the main agent starts through Herdr; it stands level with a subagent: what is said of a subagent holds for a worker.」
  - subagents 参考：brief 要给出「the product and the one folder it writes to」，但没说 brief 本身（worker 需要它是一个文件）放在哪里，也没说过程文件放哪里。
  - layout 参考：地图里只有一行「The progress of a long survey | `research/scratch/`」；*Temporary files* 一节列了实验目录、issue 的参考目录、`research/scratch/`，没有「每个任务一个 scratch」的一般说法，也没有任务书的位置。
- **为什么要紧**：没有通用的说法，项目就各自发明按执行者分的目录（`workers/`），任务书和成品分了家，同一个任务散在几处。用户回来时找不全一个任务的东西，会话中断后接手的人也找不到任务书。main agent 自己时用时不用 scratch，用户一眼就能看出来不一致。
- **方向**（main agent 的推测，没拍板）：
  - layout 参考写明「任务的 scratch」：每个任务在成品所在位置下有一个不进 git 的 scratch，存放任务书、进度、草稿、下载和试渲染。做完验收后成品挪到正式位置，剩下的保留还是清空在收尾里说明。它和会话临时目录分工：只有本会话用的放项目外。
  - subagents 参考写明：subagent 和 worker 的任务书（worker 的要写成文件）放在任务的 scratch 里；写入范围是 scratch 加上成品的家；不按执行者建目录。worker 会话的登记表只记会话：任务书在哪、会话号、状态。
  - 图也一样：草稿走 scratch，给用户看的版本带版本号放进图目录。
- **用户认可的讲法**（2026-12-08，main agent 向用户解释，用户：「刚才你说的那些点，我觉得你还是挺清晰的，刚才你回答的内容也进入到了 skills 那个issue中」）：
  - **思想**：按「做的是什么」放，不按「谁做的」放；过程和成品分开放。过程（任务书、进度、笔记、下载、草稿、试渲染）放在这个任务的 scratch 里，不进 git，会话断了，下一个会话或 worker 打开 scratch 就能接着做。成品（报告、调研、稿件、给用户看的图）放在它这一类东西固定的位置，进 git。main agent 自己做、派 subagent、派 Codex 或 AGY 这类 worker，规则都一样，所以没有按执行者分的目录。
  - **一个任务从头到尾**：① 开始时在成品所在的位置下建这个任务的 scratch，派 worker 的话任务书 `TASK.md` 写在里面；② 干活时中间产物全写进 scratch；③ 验收后成品挪到正式位置并提交；④ 收尾时说明 scratch 里剩下的保留还是清掉。只有当前会话自己用、用完就丢的东西（比如看渲染效果的截图），放项目外的会话临时目录。
  - **典型案例**（本项目的路径；实验的布局归项目自己的实验约定）：

    | 案例 | scratch（过程） | 成品去哪 |
    |---|---|---|
    | Codex 做文献查新 | `research/scratch/<日期>-<主题>/`：任务书、进度、下载解析的 PDF、候选清单 | 报告 `research/<日期>-<主题>.md`；论文导入文献库 |
    | subagent 精读几篇论文 | `research/scratch/<日期>-<主题>/`：边读边写的笔记 | 读完挪到 `research/<日期>-<主题>/`，加上合并要点 |
    | worker 改写论文叙述和标题 | `manuscript/<paper>/scratch/<日期>-<主题>/`：任务书、几种讲法的草稿、标题候选 | 选定的那种以修订标记改进稿件 |
    | worker 重画一张图 | `manuscript/<paper>/scratch/<日期>-<主题>/`：任务书、脚本草稿、试渲染 | 给用户看的那一版带版本号放进图目录，连同生成它的脚本 |
    | 为组会汇报做分析 | `reports/<日期>/<任务>/scratch/`：任务书、中间计算 | 同一目录下的 README 和数据文件 |

- **登记表只留没做完的**（用户 2026-12-08：「另外，关于登记表你需要注意一下：任务完成以后，不要一直留在这个 session 的表格中，不然表格会越来越大，而且已经做完的任务就不应该留着。」）：项目的 worker 登记表原先每个 worker 一行、验收后只改状态，已经积到二十多行，其中 18 行是做完的。项目改成：派发时加一行（在跑、中断、返工，带任务书路径和会话号），验收后删掉，历史留在 git 里。通用的 subagents 参考如果写 worker 登记表，可以同样只留没做完的。
- **后续**（同日）：登记表后来并入了项目的 `docs/sessions.md`「会话状态」，main agent 会话和 worker 都记在那里、做完即删；单独开了 issue `20261208-how-we-work-session-state-fixed.md`。
- **状态**：已写进 `layout` 参考 *A task's working files*（D20261222-22），未发布；重装后在一个项目里看到照做，再关。
