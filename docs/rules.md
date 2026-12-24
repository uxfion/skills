# Rules: this project

<!-- how-we-work:rules — the script's lines, rewritten by `hww.py sync`; write below the end marker -->
What the thing this project builds must be, whoever builds it, and how it is designed and changed; after that, rules for kinds of work that have no reference, and what this project does otherwise than the common block says of every turn. Read it whole before designing or changing what the project builds. It holds over a convention file on the same matter.

How one of these kinds of work is done here, however specific to this project, stands in `docs/conventions/<name>.md` (`hww.py add <name>` makes the file):

- `experiments`: Choosing, running and reading experiments: a run a conclusion rests on, upstream code, environments, and what follows a run (an incident, a defect found later, the next run). The project's file holds what its experiments need: its Python and framework build, its data and test set, its checks and approvals before a run, its expert references, the facts of its machines that bite when forgotten. How a result is shown to someone belongs to `reports`; what the method or the product itself must be belongs to the project's rules file.
- `layout`: Where files and directories live and what they are called, a task's working files included, and what holds when something is moved, archived or deleted. The project's file holds each place where its map differs from the default, with the reason. What an entry of a record looks like belongs to `records`.
- `literature`: Finding what others have published (papers, models and weights, code, datasets, the field's guidelines), and importing, reading, recording and citing a paper. The project's file holds its Zotero collection, its directions and the fields next to them, and the venues that count in its field.
- `papers`: Writing and changing a manuscript, its figures and tables, a cover letter and a response to reviewers. The project's file holds how it runs its paper: the journal and template, how it compiles, the order of its revision, its change log, its practice for figures, tables and letters.
- `records`: What goes into the project's records and how they stay true: decisions, the to-do list, sessions stopped half way, issues, specs, what others said, the experiment log. The project's file holds where it changes a record's format, with the reason. Where a record lives belongs to `layout`.
- `reports`: Showing results to someone: any page that presents the work (a report, a group-meeting page, a talk, a Word file, a page of questions) and the figures and comparison tables in it. The project's file holds the terms of its field, its display pipeline and its own places. A manuscript belongs to `papers`.
- `subagents`: Sending a subagent (worker): how many at once, on which model, what the brief has to name, where a long job is handed back; and the debate subagent, which argues a choice or a key decision, or checks an important piece of work. The project's file holds the project's own limits: a lower cap, a runner its work must go through.
- `unattended`: An unattended run: its goal document, what is done ahead and what is reported, notifying the user, keeping the run alive. The project's file holds what this project does not start unattended, and what its runs need to keep going.

One bullet per rule, with its reason or its reach; one that departs from the common rules says from which and why. Where a rule came from (its first words, the date, the user's words or who proposed it) goes to `docs/rules-sources.md`, and moves when the rule moves. What changes what a rule says goes to the user first, the rest is yours. Left out are how things stand now, what the common rules say already, and what the code or another document shows; the exact command that checks the work stays in. Nothing of the project's stands in `AGENTS.md`.
<!-- how-we-work:rules-end -->

## What goes to the user first

A key decision, put to the user first, includes here a change to what the rules say: this file and `docs/conventions/`, `docs/design-principles.md`, `agent-instructions/`, and the rules a skill gives its agents. The design of the code is the main agent's.

## Before work on a skill

- Read `docs/design-principles.md` whole before designing or changing a skill or a rule; its opening says which part other work needs. The official docs it names, and the prompt audit, are kept on this machine in `/root/dl/claude-guides`, each at the path of its web address; `./update.sh` there fetches them anew and commits what changed.
- The how-we-work block in `AGENTS.md` and the references it points to are the installed skill's, synced here as in any project, with the installed `hww.py`. The `how-we-work/` directory of this tree is the version under development, read as the thing being changed; elsewhere it governs nothing until it is pushed and reinstalled. After a release, run the sync here as well.
- **On trial here since 2026-12-22, until the next release:** `AGENTS.md` carries this tree's block, synced with `how-we-work/scripts/hww.py sync`, and the references are read from `how-we-work/references/` in this tree. The installed skill is older, so its sync stops with `older_common` and asks for a reinstall: leave it. GitHub has the new version since 2026-12-22, so a reinstall would bring the block on trial to every project; it waits for the user's word.

## Writing a skill

- In a `SKILL.md`, use paths relative to the skill directory — never agent-specific ones (e.g. `.claude/skills/`).
- Every script a skill's docs or its entry run, the entry itself included, opens with `#!/usr/bin/env -S uv run --quiet --script`, then its PEP 723 block, `dependencies = []` when there are none: the block is what keeps uv out of the caller's project, so `--no-project` adds nothing, and `--quiet` keeps uv's install lines off stderr. Each is executable in git: the docs reach the entry through PATH (`docs/design-principles-commands.md`), and the other scripts sit on that same PATH. Since this checkout has `core.fileMode` off, `git update-index --chmod=+x` sets the bit.
- After changing a skill's commands — options, operands, output, help — or the letter table in `docs/design-principles-commands.md`, run the conventions check from the repo root, `uv run tests/check_conventions.py`: it holds every skill not on its `NOT_YET` list to that file; take a skill off the list once it is brought over.
- When adding or removing a skill, update the list in README.md.

## The repository is public

- The repo is public. Institution and personal values in committed files are placeholders: `<institution>`, `<proxy-domain>` (a proxied host is the host with dots as dashes, then `.<proxy-domain>`: `ieeexplore-ieee-org.<proxy-domain>`), `<sso-host>`, `<discovery-host>`, `<accountid>`, `<email>`, `<user>`; the real values live in local config outside the repo. The scan before a push covers everything the push publishes: files and commit messages.

## The global instruction sources

- The global instruction sources are `agent-instructions/CLAUDE.md`, `AGENTS.md` and `HERMES.md`; once a change to them is confirmed, sync the global copies (`~/.claude/CLAUDE.md`, `~/.codex/AGENTS.md`, `~/.hermes/skills/agent-instructions/SKILL.md`). `HERMES.md` is `AGENTS.md` plus frontmatter and one `**In Hermes**` paragraph after the first Auto memory paragraph: after any change to `AGENTS.md`, regenerate it so that removing those two leaves `AGENTS.md` byte for byte. Change the Auto memory section only per `agent-instructions/auto-memory-update.md`.
- `agent-instructions/references/` is a checksummed source archive — don't edit it.

## Records

- An issue's topic starts with the skill's name.
