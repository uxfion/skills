---
name: records
description: "What an entry of each record holds and how a record stays current: decisions, the to-do list, issues, specs, what others said, the experiment log. The project's file holds where it changes a record's format, with the reason. Where a record lives belongs to `layout`; how a rule of the project's own is written belongs to `project-rules`."
trigger: "Setting up a record file, writing an entry whose format no file header gives you, closing an issue, freezing or superseding a spec, or correcting a record"
---

# Records: what an entry holds and how each record stays current

Day to day the format at the top of each record file is enough; those headers are written from this document. Where each record lives is in the layout reference of this skill. The rules of recording that hold in every turn are in the common block in the project's `AGENTS.md` (*Working with the user* and *Records*), and are not repeated here.

## What the records are for

A later session starts with no memory of this one, and the user comes back to a project after weeks. The records are how both learn why things are the way they are. Each entry therefore lets a reader who was not there do three things:

- **Rebuild the scene**: what was being done, in what state, what was seen. A problem is recorded with its context and background.
- **See whose call it was, and in what words.** The user's sentences are the only evidence of what they wanted; a paraphrase carries the agent's reading of them.
- **See how things stand now**, without replaying the history. A standing record holds what a later reader will use. A list of what was sent or finished helps nobody.

## What holds for every record

- **The user's words stand in 「」, with their date and their scene**: what was being asked, shown or done when they said it. The common block has the rule itself (whole, beside what they led to, voice-input errors corrected, the meaning kept, nothing added). Dictation that came out scattered is put in order, within the same two limits. The session transcript remains the letter-for-letter original, which is why the record can be the readable one.
- **What is not the user's says whose it is.** An option names its source (a file, another project, "main agent 提的"); a cause you inferred is marked 推测; a proposal stays marked 没拍板 until the user agrees. Words that reached you second-hand (another project's memory, a subagent's report) are marked as relayed and stay outside 「」.
- **History is appended; current state is rewritten.** In a record that is the history (decisions, what others said, the experiment log), entries are added at the end and an old entry gains only a pointer to what later changed it, and, in a decision, where the work it handed on landed (*Decisions*). A record that shows how things stand (the to-do list, the exploration tree, an issue's status, an alignment table) is rewritten to the present. The one other change an old entry ever sees is the removal of a statement that never held (*Keeping records true*, below).
- **A commit is not a review.** Work the user has not seen may be committed; whether they have reviewed it is recorded apart.
- **An id is never reused.** Read the file's last entries (the to-do list: its header) before taking a number: two sessions may be writing the same file.
- **A decision is written in the turn it settles**, before the work that follows from it. A problem or a passing idea is written the moment it comes up, quickly, and the main line goes on.
- **Each record file opens with what it takes and its entry format**, and an entry follows the header of its own file. The formats below are where a new header comes from; they are shown in Chinese, and a record kept in English takes the same fields in English. A project may add fields; where it changes a format, its own records file (`docs/conventions/records.md`) says why.

## The records

| Record | File | Changes by |
|---|---|---|
| Direction | `docs/goal.md` | rewriting, only with the user |
| Decisions | `docs/decisions/<YYYYMM>.md` | appending |
| To-do | `docs/todo.md` | rewriting |
| What others said | `docs/meetings.md` | appending (what was said); rewriting (the alignment table) |
| Issues | `docs/issues/<YYYYMMDD>-<topic>.md` | rewriting, one file per problem |
| Specs | `docs/specs/<YYYYMMDD>-<topic>-spec.md` | rewriting until built, then frozen |
| An unattended run | `docs/goals/<YYYYMMDD>-<topic>.md` | as the unattended reference of this skill says; its parts are there |
| The project's own rules | `docs/rules.md`; `docs/conventions/<name>.md` | rewriting; the project-rules reference of this skill has the entry and where each rule goes |
| Where the project's rules came from | `docs/rules-sources.md` | appending; a bullet moves with its rule (the project-rules reference) |
| Exploration tree | `docs/exploration-tree.md` | rewriting |
| Experiment log | `docs/experiment-log.md` | appending |

### Direction: `docs/goal.md`

Sections: 方向 (where the project is going and what for), 范围与约束, 完成条件, 修订记录. A statement that came from someone names its entry in the decisions or in what others said. Each revision adds one line to 修订记录: `日期 · 起因 · 改了哪一节 · 谁定的`.

It holds direction only: the project's goal and direction, the end it is to reach. Progress, open technical problems and things to do each have their own record, and the file changes only after discussion with the user, as the common block says. A "current position" section does not belong here.

### Decisions: `docs/decisions/<YYYYMM>.md`

Takes: what the user decided, what the user adopted from a recommendation, and what the main agent decided alone once another document or a later run depends on it. Small decisions inside an unattended run stay in that run's goal document.

The entry keeps the options and the thinking, not only the outcome: where each option came from, and what was thought of it. An option that was turned down keeps its reason, so that it can be re-examined instead of re-proposed, and corrected if the reason turns out wrong.

Id: `D<YYYYMMDD>-<n>`, the day it settled and its number on that day, from 1. One running number for every decision grows too fast.

A decision that is overturned or refined gets a new entry, and the old one's 后来改过 names it; the old entry's text stays as it was written (a statement in it that never held is the one exception: *Keeping records true*). When work a decision handed on (to a to-do row, to a later session) is done, its 落在哪里 gains a dated line: where the result now is, and how it was checked or accepted.

```markdown
## D<YYYYMMDD>-<n> · <要决定的问题>

- **问题**：要决定什么，当时的背景。
- **选项**：每个选项一行，写明出处（哪个仓库、哪个文件，或“main agent 自己提的”）；没说出处的写“对话里没写出处”，不猜。
- **讨论**：用户怎么想（原话，放在「」里）；main agent 的建议和理由；没选的选项各自为什么没选。
- **结果**：选了什么。谁定的：用户定的 / 用户采纳了 main agent 的建议 / main agent 自己定的。
- **落在哪里**：写进了哪个文件、哪一节；交给以后去做的，做完时补上结果在哪、怎么验收的、哪天。
- **后来改过**：被哪一条推翻或细化；没有就写“无”。
```

An entry:

```markdown
## D20260312-2 · 新标的 240 张田间照片，验证集按什么划分

- **问题**：新标注的 240 张照片要分出验证集。它们来自 6 个地块，同一个地块的照片光照和病斑都很像。当时在准备 `experiments/20260312-field-finetune/` 的第一轮微调。
- **选项**：
  - A. 按地块划分，一个地块的照片只在一边。main agent 自己提的。
  - B. 按照片随机划分。出自上游仓库 `repos/SomeUpstream/tools/split.py` 的默认做法。
  - C. 沿用上一批数据的验证名单，新照片全部进训练集。对话里没写出处。
- **讨论**：用户：「按地块分吧。不过这样验证集会不会太小？太小的话数字跳来跳去，也没法比」。main agent：留 1 个地块做验证，约 40 张；数字的波动先用几次重复估出来，写进实验的 README，再决定要不要多留一个地块。B 没选：同一个地块的照片落在两边，验证分数会虚高。C 没选：新照片不进验证集，就看不出模型在新数据上的表现。
- **结果**：A。谁定的：用户定的。
- **落在哪里**：`experiments/20260312-field-finetune/README.md` 的“Data”一节；名单在 `experiments/20260312-field-finetune/splits/val.txt`。
- **后来改过**：无。
```

A spec lists the decisions it settled by id and one sentence each; their content is here.

### To-do: `docs/todo.md`

Takes what is left to do and what it waits on (a person, data, a condition), and what the user mentions in passing as something for later: work a later session has to find. What is done within the session it comes up in needs no row. It is the agent's to keep, since the agent does the work. The common block has it read at the start of a session; look it over again at a milestone, when shelved items may have come due. The user hears of an item when they need to: judge which items those are, without listing every one to them.

**A row says what is left to do and where the work lives.** One row per item. Its steps, its progress, its results and the user's later words live in the work's own record where it has one (an experiment's README and runs, a survey's progress file, an issue, a spec, a decision), which the row names; the row holds only the step in hand, rewritten as the work moves. Work stopped half done has a row, one added then if it had none, so that a session starting cold finds it.

Id `B<n>`, a running number; the file's header keeps the next one, since rows leave:

```markdown
下一个编号：B8

| # | 日期 | 用户原话 / 来源 | 事项 | 状态 | 何时提醒 / 下一步 |
```

状态: ☐ 未开始 · ⏳ 进行中 · ⏸ 暂缓 · ❓ 等人. A row carries the words that started it: the user's, or where you got it.

The last column is what keeps the list alive: the step in hand and where the work's record is, or, for an item the user shelved (「先不用」, 「回头再说」, 「提醒我」), when it comes back; when that moment arrives you raise it, and the user does not ask again. Rows:

```markdown
| B2 | 2026-03-12 | main agent：调研时发现公开数据集 FieldLeaf 可以直接用 | 下载 FieldLeaf 并登记 | ⏳ | 下一步：校验；登记在 `docs/datasets.md` |
| B4 | 2026-03-14 | 用户，问到雨天拍的那一批要不要标时：「回头再说」 | 雨天拍的 60 张照片暂不标注 | ⏸ | 晴天那批的第一轮结果出来时提：要不要补标 |
| B7 | 2026-03-20 | main agent：`docs/goal.md` 的完成条件还没写，用户说第一轮结果出来再定 | 请用户定完成条件 | ⏸ | 第一轮对比的报告交给用户时提 |
```

**When the work is done, its row leaves.** Done means accepted: work whose result the user is to see waits for them (❓); work you can check yourself is accepted by your check. First its outcome goes into the work's own record: what came of it, how it was checked or accepted, where the result now lives. For work a decision handed on with no record of its own, that record is the decision's 落在哪里; for a small change, it is the changed file, and the commit that lands it says how you checked it. A file that still names the row as open (a README's next step, a convention's "until B7") is brought up to date. Once that is written, the row is deleted. A row whose work moves elsewhere (into another row, into an issue), or that the user drops, leaves the same way, once its content is carried over or the reason is written with the decisions.

An open technical problem is a node of the exploration tree; the to-do row is the action that would unblock it, and each names the other.

### What others said: `docs/meetings.md`

Takes everything said about the project by someone other than the user: a supervisor, a doctor, a reviewer, a collaborator, a data provider. It is recorded however it arrives: the notes of a meeting, a chat log the user pastes, one sentence the user relays in passing. A relayed sentence is an exchange about the project as much as a meeting is.

Two parts:

- **原始记录.** Appended by date, as it arrived and unedited, under a heading that says when, who, and how it reached the project, for example `### 2026-03-18 · 合作的农技员看了 12 张拿不准的照片（经用户转达）`. When the user later supplies more of the same exchange, it is added under the same heading with its date.
- **对齐表.** One row per point, id `M<YYYYMMDD>-<n>` from the date of the exchange. A row:

  ```markdown
  | 编号 | 反馈 | 我们做了什么（出处） | 状态 | 下一步 |
  |---|---|---|---|---|
  | M20260318-2 | 病斑外面发黄的一圈也要算进病斑 | 标注说明已改；已标的 120 张里重标了 80 张（`experiments/20260319-relabel-halo/`） | ◐ | 还有 40 张没重标；重标完请他再抽看 10 张 |
  ```

  状态: ✅ 已做 · ◐ 部分完成 · ⏳ 进行中 · ☐ 未开始 · ⏸ 暂缓; ⚠ marks a point that pulls against the project's goal or a recorded decision. How a point was taken (采纳 / 修改 / 不采纳) is said in 我们做了什么, and one not taken gives the reason there; a point is input to weigh, not an order. The table is checked against the files when it is updated, not filled from memory. When one person's points come up again (the next meeting, the next round of comments), the table is what is reported from: for each point, what was done and where.

### Issues: `docs/issues/<YYYYMMDD>-<topic>.md`

Takes a problem met in code, tools or workflow, or a pain point the user mentions in passing. One problem per file; the date is the day it was logged; the topic starts with the part of the project it concerns. The directory holds open issues only, because closed ones beside them get in the user's way.

A question still being talked through is not an issue yet. A problem in one of the user's skills goes to the skills repository, as the common block says; from this project you log it there and go on, and the testing and the fix happen in that repository.

Fields, in this order:

```markdown
# <部分>：<一句话说出问题>

- **来源 · 日期**：谁在什么场合提出或发现的。
- **背景**：当时在做什么任务、为什么做，当时的状态（git 提交、实验目录、环境）。只写手上已有的，让没在场的人看得懂；要另外去查的，留给处理它的人。
- **用户原话**：放在「」里；没有就写“无”。
- **现场**：跑了什么、看到了什么，手上有的 `文件:行号` 和数字。
- **为什么要紧**：它妨碍了什么。
- **方向**：打算怎么处理。推测的原因标“推测”；提议标“没拍板”，直到用户同意。
- **状态**：open / 处理中 / 已解决。
```

An issue:

```markdown
# 预处理：竖拍的照片被转了 90 度，掩膜没跟着转，验证集里这几张对不上

- **来源 · 日期**：main agent 看验证集的叠加图时发现 · 2026-03-22。
- **背景**：在做 `experiments/20260312-field-finetune/` 的第一轮微调（提交 `4d5e6f7`）。训练前把照片和掩膜都缩到 1024：照片由 `prep/resize.py` 处理，掩膜在标注工具导出时已经缩好。当天要出第一轮结果给用户看，所以这一轮没有改预处理。
- **用户原话**（2026-03-22，看了叠加图之后）：「这几张怎么是歪的？先记下来，别耽误今天出结果」
- **现场**：`prep/resize.py:48` 的 `resize_keep_ratio()` 按 EXIF 里的方向把竖拍的照片转正；掩膜没有 EXIF，没有跟着转。验证集 40 张里有 6 张竖拍，这 6 张的 Dice 都低于 0.1，其余 34 张平均 0.71。
- **为什么要紧**：验证集的平均分被这 6 张拉低。这一轮各组用的是同一份数据，组间比较不受影响，但报告里的绝对数字偏低。
- **方向**：缩放之前把照片和掩膜一起按 EXIF 转正；加一项检查：每对照片和掩膜的尺寸一致。训练集里多半也有竖拍的（推测，还没查）。没拍板。
- **状态**：open
```

While an issue is open:

- **Its design is discussed with everything else read-only**, and what the discussion yields goes into the issue as it comes: the user's added facts and words, a direction they set, facts you checked.
- **It is weighed before it is fixed or ranked.** An issue records what was seen; whether it is worth fixing is still open, and some are not. Check what the harm actually is (does anything read the thing? how many cases?) and say which parts are worth doing.
- Open issues of one part are taken up together: what needs a design becomes a spec, a small one is fixed directly.

Closing:

- **Resolved means it no longer bites.** Once the root cause is handled the issue closes, even if a contingency remains; the leftover and what would trigger it go into the closing note. An issue is not left open for good.
- The file gains `-fixed` in its name (`-wontfix` if dropped) and a line at its top saying where it went, moves to `docs/issues/archive/`, and every link to it is repointed, links in frozen specs included.
- **Its reference folder leaves with it.** First it is checked once more, as a guard against losing something and not as material to carry over: what is out of date in it has mostly reached the code or another place already. A fact in it that is still in use and recorded nowhere else moves to where it is used, and links into the folder are pointed at the issue or the spec. Then the folder moves to the project's git-ignored `archive/<YYYYMMDD>/`, with a line in that folder's `INDEX.md` (the layout reference has the form).

### Specs: `docs/specs/<YYYYMMDD>-<topic>-spec.md`

Takes a design: the whole of it, written before it is built. The date is the day the design settled. Small agreed fixes and tidying need none. A draft is put here too and reaches the user as a brief in the chat, never as a file left somewhere for them to open: they do not read the file.

It opens with:

- **状态**: 设计中 / 已定 / 实现中 / 已冻结 / 已被取代.
- **入口**: which sections to read first, and in what order after a compaction or a resumed run.
- **不用读的**: which sections are history or background.

Inside, what the user decided is told apart from what is still a proposal (没拍板), and the section of settled decisions lists ids and one sentence each.

A spec is a snapshot. While it is being built, an error in it is corrected in place. Once built it is frozen: the later edits it still takes are a repointed link and the removal of a statement that never held (*Keeping records true*). A redesign gets a new dated file, and the old one gains one line at its top, its text kept:

```markdown
> 已被 `<新文件>` 取代（YYYY-MM-DD）：<原因>
```

Current behaviour is read from the code and the rules, not from an old spec.

### The project's own rules and their sources

An entry in the rules file (`docs/rules.md`) or in a convention file (`docs/conventions/<name>.md`), and a bullet of `docs/rules-sources.md`: their forms, and which of the two a rule goes to, are in the project-rules reference of this skill.

### Exploration tree and experiment log

Their formats are given here; when an entry is written, and what is added to it later, is in the experiments reference of this skill.

- **`docs/exploration-tree.md`.** One root question; a legend (✅ 已完成 · 🔵 进行中 · ⏳ 条件未满足 · ⬜ 未开始 · ❌ 失败 · ⏸ 暂缓 · 🚫 规则禁止); then one table per technical problem: `节点 | 状态 | 证据 / 原因 | 兄弟方案`. A failed node stays, with the reason. A node waiting on something outside names the to-do row that would unblock it. A 选择记录 at the end takes one line per choice of next node: date, which, why, the candidates after it.
- **`docs/experiment-log.md`.** Entries newest last, each under `## <YYYY-MM-DD> · <title>`, then **Hypothesis · Set-up · Result · Conclusion · Next**, naming the experiment folders.

## Keeping records true

Two cases look alike and are handled in opposite ways. The test is whether the statement was true, or was the decision, when it was written.

- **Out of date: the text stays, and says what replaced it.** A superseded document gets one dated line at its top naming what replaces it and why (the spec line above). An entry of an appended record gets its pointer: 后来改过 in a decision entry, a dated note under a log entry or under a finding. A dated report is a snapshot and stays as written; what was learned later goes into a new report, as the reports reference says.

- **Never held: the false statement is taken out, and the correct one stands in its place.** First find what rested on it: where the statement is about data or a run, list the conclusions that passed through it before changing any text (the experiments reference, *When something turns out wrong*). A finding that turned out false, a premise that was wrong when it was written, a limit nobody set. A later session takes what the records say as true and builds on it, going further wrong with each step.
  - **Where.** Every project document that says how things are, and the memory, history included: a log entry, a findings list, a decision entry, a frozen spec. Search for every place the statement is made or relied on.
  - **A report the user has seen or presented is the exception: its sentence stays, marked.** A report records what was shown on its day, and what was said from it has to stay traceable. How it is marked is in the reports reference of this skill (*After hand-over*).
  - **What stands there afterwards.** The correct statement, and under it a dated line saying that an earlier statement here was wrong and what showed it. The line names what the earlier statement was about and leaves the false statement itself unwritten. An example, in a findings list:

    ```markdown
    - **验证集里竖拍的照片有 6 张**，都来自 3 号地块。
      - 2026-04-02 更正：这里原先写的张数是错的。统计脚本把缩略图也数了进去（`docs/issues/archive/20260322-prep-exif-rotation-fixed.md`）。
    ```
  - **What rested on it.** A decision that rested on the false statement is reopened with the user as a new entry; in the old entry the statement is replaced in the same way, and its 后来改过 names the new entry.
  - **How far the removal reaches.** The project's documents and memory as they stand in the working tree. Session transcripts stay as they are. Git history stays as it is too, unless the user asks for a rewrite for that one time.

When you find either case, say in the chat which it is and where the text was changed.
