# Maintaining the common rules

Read this in the skills repository, before proposing or making a change to the block, a reference, a template or a script's text, and before reconciling the projects. How a rule is worded, how a change is put to the user and what it is checked against are in `docs/design-principles.md` (§6, §8, §1); this file holds what is how-we-work's own.

## What earns a line

**A rule each new project should not have to learn again:** a principle, or a standing practice of the user and their agents that would hold in any of their projects.

- **Start from what happened.** Before a rule is written or changed, read what the user said about its subject in the projects' sessions, and what the agent had just done. They often say both sides at different times (run more; stop and think), and the rule holds both. Their word gives a direction: write it as one, not as a list of what must be done. The measure then checks the wording.
- **Weigh the principle behind a remark,** the first time and the fifth alike. Often it is in the rules already, and one sentence is widened where it stands. What was said under a momentary constraint (a usage limit, one deadline) is for that moment.
- **Rules come from what went well too:** what was done and what made it work, so that it can be done again.
- **Left out** is what the model does by itself, what stands elsewhere already, and what has neither the user's words nor a failure behind it: 「有些 reference 是没必要的，不要过多地写了」. Before such a line goes, look in the projects' sessions too, since the sources file does not hold everything the user said.
- **Where it goes:** into the block what every turn needs; into a reference what one kind of work needs; into the head of a template what whoever writes that file needs. What was said or learned about one project's data, method or tools stays in that project: these rules are for all of them.
- **A rule that exists and is still broken needs its cause found,** not a second sentence. It may be that the projects read an older version, that a brief did not carry it, or that a template's example teaches the opposite, since agents copy an example more than the rule beside it.
- **A practice the user rejects goes everywhere it stands:** the design principles, the references, the templates and their examples, the memory, and at the next reconciliation the projects' own files. One copy left brings it back.

## Putting a change to the user

One file at a time, in the chat, short and in plain words, for someone who has not seen the text: what the file is for, what stays, what changes with the before and the after in Chinese, and for each change what happened, in which project. They answer from what they see there. Once they agree it is committed, and the next file follows. What turns up beside the main line is noted and waits for its end; an issue that the file itself touches is settled with it.

## Where things stand

- **The user's words and the incidents behind a rule** are in `docs/how-we-work-sources.md`, under the rule's file and section. Read the entry before changing the rule, and enter new words there in the same change. A candidate not taken is noted with the reason in `docs/decisions/`, so that it is not proposed again unchanged.
- **The head of a reference** has three fields, each on one line in double quotes: `name`; `trigger`, when it is read, opening on what the agent is about to do; `description`, what the kind of work covers, what the project's file of that name holds, and the neighbour it is most easily taken for. The line in the block's *When to read what* is the trigger word for word, and the test (`Heads`) prints the line it must carry. The sync copies the description into the list that opens a project's rules file: when a boundary moves, it moves with it. A reference that takes no convention file is named in the script's `NOT_KINDS`.
- **The form of a record** is in the head of its template in `assets/`. A project's file is a copy, so a change to a template reaches existing files only at the reconciliation after the release.

## Bringing a project in

On the user's word naming the project. **A new one:** write `AGENTS.md` with a title and the empty marker pair, and run the sync; a second run prints `current`. Everything else is set up when first needed.

```markdown
<!-- how-we-work:begin -->
<!-- how-we-work:end -->
```

**One under way** has rules already, in an `AGENTS.md` or `CLAUDE.md`, in documents, in memory. Each gets one place, in a table kept in the project, so that none is lost or weakened on the way:

| The old rule | Where it goes |
|---|---|
| The block, a reference, the global instructions or a skill says it | Dropped |
| Overtaken by something the user said later | Dropped whole: left standing with their word beside it, it goes on being followed |
| A fact of the project | The document of its kind |
| A rule of its own, one that looks general included | How the work is done: `docs/conventions/<name>.md`. What the thing it builds must be: `docs/rules.md`. Where it departs from a common rule it says so |

- **The user sees a brief first:** how many drop, how many stay, and the few that change how work is done there. Until their yes nothing is removed.
- **Its directories and names stay;** where a place differs from the default map, `docs/conventions/layout.md` says so. A move the user has decided comes after the rules, in a commit of its own, and leaves alone what a running job reads.
- **Where it cannot stop for the sorting,** the block goes in at once, with a line above the old rules that the block holds for new work, and a to-do row for the rest.
- **Prepared here first,** as the user usually has it: settle with them the decisions that shape the result, and leave the project's session one short file with those decisions and the traps it would not find by itself.

## Reconciling the projects

From inside one project nobody can tell whether a rule holds in the others, so this repository's session reads them and brings what it finds to the user.

- **When:** on the user's word, and after every release, for what that change overtakes. At a release, say when the last full reconciliation was and offer one.
- **First read `docs/decisions/`** for what the user turned down or put off, and for the line the last reconciliation left.
- **What is read,** by the main agent itself: each project on the list the sync keeps (`projects` in `~/.config/how-we-work/config.json`; a path that is gone is skipped), its `.memory/`, its rules file, its `docs/conventions/`, the heads of its record files, whatever its `AGENTS.md` holds outside the block; and the issue files projects have left in this repository, untracked.
- **What comes out is the exceptions,** never a table of every entry:

  | Seen | Done |
  |---|---|
  | A rule that would hold in any project (standing in two is the best evidence), or a memory entry with the user's words stated as holding from now on | Put to the user. On their yes it enters the block or the reference of its kind, and the entries it came from are deleted from the projects, their words moved into this repository's sources |
  | An entry the common rules already state, or have overtaken; the head of a record file that contradicts its template | Deleted or replaced from here: the project's text holds over the block, so an old copy would override the newer rule |
  | A lesson in a project's memory that has proved itself | Moved into that project's files (the block, *How a rule grows*) |
  | A rule in the rules file that a convention file covers; a line in `AGENTS.md` outside the block | Moved to its place (*Bringing a project in*), the line in `AGENTS.md` on the user's yes |
  | An issue file a project left here | Committed, and weighed like any issue |
  | Several rules under one kind-of-work heading that has no reference | Said: that kind may deserve one |

- **Changes in a project are made from here, also while a session runs there,** so long as no file has two writers at once. A file is written only when it is unchanged since you read it and clean in that project's `git status`, and is committed at once by path (`git commit -- <path>`), before that session's next commit can sweep it into its own. One that fails waits and is listed. What git cannot bring back (memory, an untracked file) is first copied to that project's `archive/<YYYYMMDD>/` with its line in `INDEX.md`.
- **Notes about a project** stay in a git-ignored place: what enters this public repository is the general rule and the user's words.

Done when every project on the list was read or named as gone, each exception has reached the user or been made, and `docs/decisions/` has a dated line for this reconciliation, also when it found nothing.

## Committing and releasing a change

1. **Before the commit** the main agent reads what it wrote through once, against the measure (`docs/design-principles.md` §1). A change to `common.md` moves the `rev` in its begin marker to the day of the change (`<YYYY-MM-DD>`, or `<YYYY-MM-DD>.<n>`); the skill's test pins the block's text to it.
2. **Before the push,** on the user's word, the public repository is scanned (`docs/rules.md`, *The repository is public*). The user's sentences about how to work stay whole, except what would locate their institution, and any credential.
3. **After the push and the reinstall,** sync every project on the list from here: `hww.py sync` in its directory, then commit there by path what the sync wrote, so that what the project has staged stays staged. Then reconcile for what the change overtakes.
