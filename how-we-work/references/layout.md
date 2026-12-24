---
name: layout
description: "Where files and directories live and what they are called, a task's working files included, and what holds when something is moved, archived or deleted. The project's file holds each place where its map differs from the default, with the reason. What an entry of a record looks like belongs to `records`."
trigger: "Placing something the README's map has no home for, a task's working files included; moving, renaming, archiving or deleting what is already there"
---

# Layout

The user steers several projects and comes back to each after days or weeks; a later session picks the work up with no memory of this one. Both find a thing by where it is and what it is called, without opening it. So each kind of thing has one home, a file goes there the moment it is made, and `README.md` holds the project's only directory map: a place that is not on it does not exist for the next reader.

## The default map

For a new project, and for a kind of thing an older project has no home for yet. An older project keeps the directories and names it has; where its map differs, `docs/conventions/layout.md` gives the reason. The records in the block's table (*Records*) belong on it too, all of them in git, a closed issue in `docs/issues/archive/`. The inside of an experiment's or a report's folder is in that kind's reference.

| What | Where | In git |
|---|---|---|
| The common block, under the project's title | `AGENTS.md` | yes |
| What the project is; the directory map, with this column; the upstream repositories | `README.md` | yes |
| Sessions stopped half way, workers included | `docs/sessions.md` | yes |
| An issue's working material | `docs/issues/<YYYYMMDD>-<topic>-reference/`, beside the issue | no |
| The project's own rules, how one kind of work is done here, where the rules came from | `docs/rules.md`, `docs/conventions/<name>.md`, `docs/rules-sources.md` | yes |
| Each technical problem, the directions tried and their state | `docs/exploration-tree.md` | yes |
| The ledger of all experiments | `docs/experiment-log.md` | yes |
| External datasets; the training servers | `docs/datasets.md`; `docs/servers.md` | yes |
| One line of experiments | `experiments/<YYYYMMDD>-<topic>/` | as the experiments reference says |
| A report, its Word or slide version beside it; a summary for a meeting is the task `meeting-summary` | `reports/<YYYYMMDD>/<task>/` | as the reports reference says |
| A literature survey | `research/<YYYYMMDD>-<topic>.md` | yes |
| What the project holds true, from literature and experiments | `research/key_findings.md` | yes |
| Which decision rests on which paper | `research/paper-index.md`, kept by the paper-read skill | yes |
| Papers, their texts and notes | the user's Zotero library | outside |
| A task's working files | `scratch/` in the home of what the task makes (below) | no |
| The project's own method or product, the code several experiments use | a package at the root, named for what it is | yes |
| The project's data | `data/`, with a README that describes it. Data that belongs to someone else is only read where it lies; what the project uses of it is copied here or to the project's place on the storage server | the README only |
| Upstream code, a full clone kept read-only | `repos/<repo>/` | no |
| Model weights | pretrained: where the upstream code expects them; trained here: in their experiment | no |
| What was replaced or removed and git cannot bring back | `archive/<YYYYMMDD>/` with an `INDEX.md` | no |
| The agent's memory | `.memory/` | as `.gitignore` has it |

Where the project stands is at the top of the exploration tree (the best result, the gap to the goal, the weakest link); what is to be done is in the to-do list.

**A name says what the thing is and when it was made,** so that a listing shows the latest progress and what was done: the date first, then a topic in the user's words. A later version of the same thing adds a mark (`overview-v2.png`). In an older project a new thing takes the form its kind already has there, until the user says otherwise.

A folder whose name and whose parent's README do not tell what is inside gets a README of its own.

## A task's working files

**Filed by what is made, not by who makes it.** The main agent, a subagent and a worker work alike, and no folder is made per executor.

- **The process goes in `scratch/`,** git-ignored, in the home of what the task makes: `research/scratch/<YYYYMMDD>-<topic>/`, `reports/<YYYYMMDD>/<task>/scratch/`, `manuscript/<paper>/scratch/<YYYYMMDD>-<topic>/`. An experiment and an issue have folders of their own for it. It holds what another session, a subagent or a worker needs to go on: the brief (a worker's is a file, `TASK.md`), notes, progress, downloads, drafts, trial renders.
- **The product goes to its home** when it is done. A version shown to the user goes there with its version mark, while the drafts stay in the scratch. Once the task is accepted, say whether what is left was kept or cleared.
- **What only this session needs** stays in the session's scratch directory, outside the project: a session can end at any step, and that directory ends with it. Any other place outside the project only where the user names it for that task.

## Replacing and deleting

- **A version the user has seen stays as it was, beside the new one,** which gets a name of its own: a figure, a prompt, a run's outputs, a proposal they read. They compare, and go back when the new one does not satisfy. A text under git has its history instead (here this is narrower than the block), and a dated report is a snapshot.
- **What git tracks is changed and removed in git.** Where a reader would look for the old text, name the commit (`git show <commit>:<path>`).
- **What git cannot bring back goes to `archive/<YYYYMMDD>/`,** under the day it is moved: untracked files, large outputs, environments, clones, a closed issue's reference folder, old material nobody needs any more. The archive is the project's backup and its recycle bin. The day's `INDEX.md` has a line for each thing: what it is, where it was, why it was moved, how to put it back. An `AGENTS.md` or `CLAUDE.md` is renamed there (`AGENTS.archived.md`), so that no harness loads it as rules.
- **Removing for good is the user's decision,** where this task did not make the thing and git does not hold it; so is emptying the archive. List what is there, what could still be wanted and where else it can be had.
- **A record that is out of date or wrong stays where it is;** its text is handled by the records reference, *Keeping records true*.

## Changing the map

A top-level directory that the default map does not have, a kind of thing moved, an older project brought onto the default map: the user decides, on a rough preview of the map before and after, what goes where. Such a directory needs content that no home covers. On their yes, the README's map changes with it. A rename or a move within the map is yours: do it, and say it in a line.

After a move, every live pointer leads to the new place: links and paths in rules, READMEs, records, scripts, memory and frozen specs. The check is a search for the old path that finds snapshots only; a dated report, a log entry and a spec's body keep the paths they were written with, and the README has a table from old path to new.
