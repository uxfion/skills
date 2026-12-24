# how-we-work：会话做到一半关掉或转手时，状态写在哪，没有通用的地方

> 2026-12-24 关闭：做到一半的会话有了固定的地方：`docs/sessions.md`（模板 `how-we-work/assets/sessions.md`，`records` 参考 *How to take work up again*），会话开头的同步会列出它们，做完即删（D20261222-22）。

- **来源 · 日期**：一个临床 AI 研究项目，两个 main agent 会话并行（一个写论文，一个做实验），外加几个 Codex worker · 2026-12-08。
- **背景**：
  - 写论文的会话收尾时，main agent 自己另起了一个交接文件 `manuscript/<paper>/HANDOFF.md`，用户觉得「还是有点问题的」。
  - 同时项目里有一张 `docs/codex-sessions.md`，每个 Codex worker 一行，验收后只改状态，积到二十多行，其中 18 行是做完的。
  - 实验会话的状态写在无人值守的记录 `docs/goals/<date>-<topic>.md` 里。
  - 结果是：一个会话做到一半的状态，有时在交接文件里，有时在 worker 表里，有时在 goals 里；按执行者命名（Codex）也装不下 AGY 这类 worker，更装不下 main agent 会话本身。
- **用户原话**（2026-12-08，按先后）：
  - 「另外，关于登记表你需要注意一下：任务完成以后，不要一直留在这个 session 的表格中，不然表格会越来越大，而且已经做完的任务就不应该留着。」
  - 「另外，你有没有觉得这个 session 不应该是以 Codex 命名的？本身可能会有很多 work 或者其他的 session 状态。Session相关的是我们在这个项目里conventions规定的，还是HWW规定的？」
  - 「不仅仅是 worker 吧，我们 main agent session 的一些状态是不是也存进去的？你取 worker 肯定也不太对呀」
  - 「为什么Main agent 你每一行都要记负责什么、不碰什么，这本身就是整个项目一些中间状态保存的地方呀，为什么还要记碰什么不碰什么？完全不对吧？这个文件存在的意义，就是为了保存一些我可能做了一半关掉、转手做其他的，或者先关掉的状态，记录已经做了什么、没做什么之类的」
  - 看过方案后：「是的」；又说：「另外，一个项目的 session 状态，我觉得也应该是 HW 通用的东西。你在我们这边规定好以后，你提一条 issue 到那边」
- **项目里先怎么做的**（2026-12-08）：
  - 新建 `docs/sessions.md`「会话状态」：记还没做完就关掉、或者转手去做别的会话，main agent 会话和 worker（Codex、AGY 等 Herdr 会话）都记在这里，一个会话一节：`### <日期> · <名称>（main agent / Codex / AGY …）`，下面四条：在做什么；做完了什么（带位置）；没做完的、下一步（按先后）；怎么接着做（会话 id、续跑命令、任务书路径）。
  - **写**：会话要关掉、或者转去做别的而事没做完时；派 worker 时先加一节。**删**：事做完、验收过就删，历史留在 git 里。做完的事不留。
  - worker 一节写短，细节在它 scratch 里的任务书和进度文件中（见 issue `20261208-how-we-work-task-scratch-and-worker-briefs-fixed.md`）。项目要做什么仍在 `docs/todo.md`，定了什么在 `docs/decisions/`，会话状态只写接手需要、它们又不写的。
  - 原来的 `docs/codex-sessions.md` 并入，做完的 18 行删掉；交接文件的内容压缩成论文会话一节后删去；README 的 docs 表加了一行；项目的 subagents 约定里登记表一条改为「A worker gets a section in `docs/sessions.md` at dispatch …, deleted when the work is accepted … The same file holds the state of a main agent session closed or set aside before its work is done.」
- **通用规则现在怎么写的**：
  - 通用块「State lives in files」：「so that a run that stops and resumes finds the judgements already made」，但没说会话状态本身写在哪。
  - 地图（layout 参考）明说「Where the project stands has no row, because it has no file of its own」，只有无人值守运行有 `docs/goals/`（unattended 参考）。有人值守、做到一半关掉的会话，以及 worker 的状态，没有地方。
  - 通用块把 worker 定为和 subagent 同级的 Herdr 会话，但没有 worker 会话的登记或状态位置；各项目自己发明（本项目原先叫 `codex-sessions.md`，按执行者命名）。
- **为什么要紧**：用户常常把一个会话做到一半关掉、转去做别的，或者几个会话并行。没有固定的地方，状态就散在交接文件、worker 表、goals 记录和待办里；下一个接手的会话不知道该读哪份，用户也找不全。只增不删的登记表越积越大，做完的和没做完的混在一起。
- **方向**（main agent 的推测，没拍板）：
  - 地图加一行「还没做完的会话的状态」，比如 `docs/sessions.md`：一个会话一节，四条字段如上，做完即删。
  - 和 `docs/goals/` 的关系要定：无人值守的运行是一种会话，可以由这里的一节指过去，或者并进来。
  - 通用块的「wrapped up」检查加一条：事没做完就关的会话，先在这里写好自己那一节。
  - subagents 参考写明：派 worker 时在这里加一节，验收后删掉。
- **状态**：已写进 `records` 参考、`docs/sessions.md` 的模板和同步脚本（D20261222-22，用用户点过头的形状，没用下面草稿的一个会话一个文件），未发布；重装后在一个项目里看到照做，再关。原先：处理中（2026-12-08 调研，和 `20261208-how-we-work-todo-fills-with-done-and-trivial-fixed.md` 一起做）。

## 调研（2026-12-08）

- **两个项目各自发明了同一个东西。** diffusion 有 `docs/session-state.md`（18 KB，「the main agent's working board」：在做什么、等什么、还没写进记录的判断、和用户没定的事；写明「kept current, not appended … delete it when its content has moved to its record」），另有 `docs/codex-sessions.md`（17 KB，每个 Codex worker 一行）；它的接手清单停在 12-03，没人维护。hc_deduction 今天把 `codex-sessions.md` 和一个 `HANDOFF.md` 并成 `docs/sessions.md`（11 KB，四节：两个 main agent 会话、两个 worker）。按 `references/maintaining.md`，同一条规矩出现在两个项目里，是它该进通用规则的最好证据。
- **goals 文件。** 各项目的 `docs/goals/` 每份 7–96 KB，既是一次无人值守的现状（第一行、等用户的），又是它的流水记录，结束后留作那次运行的记录。有人值守的会话没有对应的地方。
- **和待办的分工没写。** diffusion 的 session-state 把「做完就移到它的记录、然后删掉」写得很清楚，但没有通用规则撑着，过几天就没人维护了；hc 的待办行里也混着会话进展（见待办那张的第 2 种）。

## 方案（草稿，没拍板；用户要求和待办那张分开谈，等待办那张定了再谈）

**会话状态**：一个没做完的会话一个文件，`docs/sessions/<YYYYMMDD>-<名称>.md`，做完验收就删。两个会话并行时各写各的（hc 现在两个会话写同一个文件）；会话开头 sync 只列文件名，接手哪个读哪个，别的不进上下文。三条：在做什么、没做完的和下一步、怎么接着做。hc 的「做完了什么」一条去掉：做完的在它的记录里，这一节指过去就行（hc 一天就 11 KB）。这改了用户说过「是的」的形状，要给用户看。写的时机：用户说关、转手、compact，派 worker 时。分法：做完以后还有用的进待办或那件事的记录，只对接着做这个会话有用的进会话文件；会话文件按编号指待办，待办不写会话。

另外和 advisor 讨论时去掉的：通用块里加的两句（两个项目没有规则也自己建了会话文件，缺的是家，不是指令；会话开头的读改由 sync 打印文件名）；subagents 参考里另写一条；会话文件「会话开头整份读」。要改的地方：`records.md` 加会话状态一小节；`layout.md` 地图加 `docs/sessions/` 一行；`hww.py sync` 打印会话文件名。
