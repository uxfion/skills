---
name: layout
description: "Where files and directories live and what they are called, and what holds when one is moved, replaced, archived or deleted. The project's file holds each place where its map differs from the default, with the reason. What an entry of a record looks like belongs to `records`."
trigger: "before deciding where a new file or directory goes or what it is called, and before moving, replacing, archiving or deleting one."
---

# Layout: where things live

The common block in the project's `AGENTS.md` says which record takes what; this document holds the whole map and what must hold when the map changes. What an entry of each record looks like is in the records reference of this skill.

## What the layout is for

The user steers several projects and comes back to each after days or months; a later session picks the work up with no memory of this one. Both find a thing by where it is and what it is called, without opening it. Two things therefore hold everywhere:

- **One home per kind of thing.** A kind of content lives in one place, and a file lands in the home of its kind the moment it is created. Files left where they were made (Markdown files scattered over the root, a tool's output beside the code) are what the user has to stop and ask about.
- **`README.md` holds the project's only directory map.** `AGENTS.md` holds the common block and nothing of the project's, `docs/goal.md` the direction; neither repeats the map. (An existing project whose records are not in the default places names those few places in its `docs/conventions/layout.md`: the adopting reference.) A place that is not on the map does not exist for the next reader.

## The default map

This is the default for a new project. A project whose map differs follows its own `README.md`, and gives the reason for each difference in its own layout file (`docs/conventions/layout.md`). An existing project keeps the directories and the names it has (*Names*). Bringing an existing project onto this map is a change of the map (below) and waits for the user.

The last column says whether git tracks the thing. For the inside of an experiment's or a report's folder, that kind's reference has the list. The common block's guardrail on patient data stands above every "yes" in the column.

| What | Where | In git |
|---|---|---|
| The common block of rules, under the project's title | `AGENTS.md` | yes |
| What the project is; the only directory map, with this column; the list of upstream repositories | `README.md` | yes |
| The project's direction: goal, scope and constraints, completion criteria | `docs/goal.md` | yes |
| What is to be done and what it waits on; the user's passing ideas | `docs/todo.md` | yes |
| A decision: options, the user's words, who decided, the reason | `docs/decisions/<YYYYMM>.md` | yes |
| What anyone other than the user said about the project (a supervisor, a doctor, a reviewer), and what was done about each point | `docs/meetings.md` | yes |
| A design | `docs/specs/<YYYYMMDD>-<topic>-spec.md` | yes |
| An unattended run: its goal, its record, what waits for the user | `docs/goals/<YYYYMMDD>-<topic>.md` (the unattended reference of this skill) | yes |
| A problem met in code, tools or workflow | `docs/issues/<YYYYMMDD>-<topic>.md`; closed ones in `docs/issues/archive/` | yes |
| An issue's working material: reports, drafts, prototypes, data | `docs/issues/<the issue's file name without .md>-reference/`, beside the issue; when the issue closes, to `archive/<YYYYMMDD>/` (the records reference, *Issues*) | no |
| The project's own rules: what the thing it builds must be, how that is designed and changed, and rules for kinds of work no reference covers | `docs/rules.md` (the project-rules reference of this skill) | yes |
| How one kind of work that has a reference is done in this project | `docs/conventions/<name>.md` | yes |
| Where the project's rules came from: the date, the scene, the user's words | `docs/rules-sources.md` | yes |
| Each technical problem: the directions tried, their state, what blocks them | `docs/exploration-tree.md` | yes |
| The ledger of all experiments | `docs/experiment-log.md` | yes |
| External datasets, one met during a literature search included; the training servers | `docs/datasets.md`; `docs/servers.md` | yes |
| One line of experiments: code, configuration, README, run records | `experiments/<YYYYMMDD>-<topic>/` (the experiments reference) | see the experiments reference |
| What a line of work produces on the way, put where the user can look while the work is still moving | `preview/` inside that experiment's folder (the experiments reference) | see the experiments reference |
| A report | `reports/<YYYYMMDD>/<task>/` (the reports reference) | see the reports reference |
| A summary over a stretch of time, such as the one before a group meeting | `reports/<YYYYMMDD>/meeting-summary/`, a task folder under the day it is written (the reports reference) | as a report |
| A version of a report made for other people (Word, slides), with its template and build script | the folder of the report it was made from | as the report |
| A literature survey | `research/<YYYYMMDD>-<topic>.md` (the literature reference) | yes |
| What the project now holds true, from literature and from experiments | `research/key_findings.md` (the literature reference) | yes |
| Which of the project's decisions rest on which paper | the project's paper index, `research/paper-index.md` unless the project already has one; the paper-read skill keeps it and has its form | yes |
| The progress of a long survey, kept so that it can resume | `research/scratch/` | no |
| Papers, their parsed texts and the notes on them | the user's Zotero library, reached through the paper skills; not in the project | outside the project |
| The project's data | `data/` and the directories its README names | no; a README that describes the data, yes |
| Upstream code | `repos/<repo>/`: a full clone, kept current, read-only (the experiments reference has the rules) | no |
| Model weights | pretrained: where the upstream repository expects them; trained here: in the experiment that produced them (the experiments reference) | no |
| What was removed or replaced and git cannot bring back | `archive/<YYYYMMDD>/` with an `INDEX.md` | no |
| The agent's memory | `.memory/` | as the project's `.gitignore` has it |
| Throwaway files | the session's scratch directory | outside the project |

Where the project stands has no row, because it has no file of its own: what is unsolved goes to the exploration tree and what is to be done to the to-do list, and `docs/goal.md` holds the direction only (the records reference, *Direction*).

## Names

- **Each kind of thing has one form of name**, the one the map gives it. In a project that began with this map, a new thing takes the form the map gives its kind. In an older project whose things are named otherwise, existing names stay, and whether new ones take the default form from now on is the user's to say once (asked at adoption); until they have said, a new thing takes the form its kind already has there.
- **A name tells what the thing is and when it was made, without opening it.** This is the user's test: a listing shows the latest progress and what was done. The date first, so that a listing sorts by time, and a topic in the user's words that says what was done are what must hold; how the date and the words are joined is the project's (the map's paths show the default). A version mark or a running number is added to a name that already says what the thing is (`overview-v2.png`).

## A new directory or kind of file

- **A new top-level directory needs content that no existing home covers.** It is a change of the map: show the user what it would hold and why no existing place takes it, and on their yes add it to the README map in the same change.
- **A folder tells what it holds.** A top-level directory, and any folder whose name and whose parent's README do not already say what is inside and how its contents are named, gets a README or an index, so that the user can tell which folder did what without opening it.
- **A new kind of record** (a file that will collect entries) states its entry format at its top before the first entry goes in, and gets a row in the README map.

## Changing the map

Moving a kind of thing, renaming a top-level directory or bringing an older project onto the default map is a design, and the user decides it. What they need to see is the map itself, before and after, as a rough preview: what goes where, the file structure above all.

After a move, two things hold:

- **Every live pointer leads to the new place**: links and paths in rules, READMEs, records, scripts and memory, the links in frozen specs included. A search for the old path that comes back empty outside the snapshots below is the check.
- **Snapshots keep their text.** A dated report, a log entry and the body of a frozen spec say what was true when they were written; old paths inside them stay as written, and the README carries a table of old path → new path for whoever follows one.

## Replacing and deleting

What happens to the old thing depends on who may still need it.

- **A version the user has seen stays beside the new one**, as the common block's guardrail says. Here is what that takes. It covers what the user judges by comparing: a figure, a prompt, a run's outputs, a review or a proposal they read. The new version gets a name of its own (a version mark on the same name, `overview-v2.png` beside `overview-v1.png`; a new run folder) and the seen one is left exactly as it was. A text document under git has its history instead, and a report is a snapshot (the reports reference). The user compares versions, goes back to an earlier one when the new one does not satisfy, and looks back on earlier explorations.
- **What git tracks is changed or removed in git.** Its history is the old version; where a reader would look for the old text, name the commit (`git show <commit>:<path>`).
- **What git cannot bring back goes to `archive/<YYYYMMDD>/`**, the date being the day it was moved there: files outside git, large outputs, environments, clones, an issue's reference folder when the issue closes, material no longer needed. The archive is the project's recycle bin and its backup: dated, outside git, the place from which what was deleted, moved or rebuilt by mistake is put back. Each dated folder has an `INDEX.md` that lets a later reader put anything back without asking. An invented example (the names, the paths and the commit are made up):

  ```markdown
  # archive/20260402：目录迁移时换下来的东西

  恢复点：提交 `1a2b3c4`（迁移之前的最后一次提交）。

  | 什么 | 原来在哪 | 为什么归档 | 怎么恢复 |
  |---|---|---|---|
  | `SomeUpstream/`（浅克隆，含虚拟环境） | `third_party/SomeUpstream/` | 换成 `repos/SomeUpstream/` 的完整克隆；代码没有本地改动 | `mv archive/20260402/SomeUpstream third_party/` |
  | `root_env/`（`pyproject.toml`、`uv.lock`） | 仓库根目录 | 每个实验改为自带环境 | 两个文件移回根目录，`uv sync` |
  | `20260312-val-split-reference/`（一张已关闭 issue 的参考材料） | `docs/issues/` | issue 已关闭，还在用的事实已写进 spec | `mv archive/20260402/20260312-val-split-reference docs/issues/` |
  ```

  An archived `AGENTS.md` or `CLAUDE.md` is renamed (`AGENTS.archived.md`) so that no harness loads it as rules.
- **The archive makes a removal reversible; the decision to remove stays where it was.** Moving something into the archive, where a reference of this skill says to (an issue's folder at closing), is not removing it. Removing what this task did not create is the user's decision, and so is emptying the archive: list what is there, say what could still be wanted and where else it can be recovered from, and wait for their word.
- **A record that is superseded or wrong stays where it is.** What happens to its text is in the records reference of this skill (*Keeping records true*).

## Temporary files

The common block's guardrail gives the core: a file that a later step or a later session needs lives in the project. The whole rule goes by who will need the file after this session.

- **Nobody will: the session's scratch directory.** Downloads on their way somewhere, staging copies, one-off scripts, intermediate output that minutes can recreate. It is cleared at milestones.
- **A resumed session, the user or a later reader will: the project**, in the home of the work it belongs to: the experiment's folder for a run's intermediate results, the issue's reference folder for the material of a design or a review, the git-ignored `research/scratch/` for the progress of a long survey. A session can end at any step (a usage limit pauses it), and its scratch directory ends with it.
- **Outside the project: only when the user names that place for that task.** What the user is to look at reaches them as a path inside the project.

  Dated hints from one machine of the user's, where the project sits on a Linux side beside a Windows desktop and a synced drive; another machine has other places, and the rule above is what carries over:

  - 2026-10-26: scratch files do not go to the Windows side.
  - 2026-11-03: material for review goes to the desktop's download folder only when the user names it.
  - 2026-11-04: a file goes to the synced drive only when the user names it; otherwise to the archive or a report.
