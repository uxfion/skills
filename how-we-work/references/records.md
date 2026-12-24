---
name: records
description: "What goes into the project's records and how they stay true: decisions, the to-do list, sessions stopped half way, issues, specs, what others said, the experiment log. The project's file holds where it changes a record's format, with the reason. Where a record lives belongs to `layout`."
trigger: "Setting up a record file; writing or closing an issue or a spec; leaving a session with its work half done; correcting a record"
---

# Records

A later session starts with no memory of this one, and the user comes back to a project after weeks. The records are how both learn where things stand and why. An entry does its work when a reader who was not there can see what was being done, what was seen, whose call it was and how it stands now.

**The format is in the file.** Each record file opens with what it takes and the form of an entry, and an entry follows the header of its own file. A new file starts as a copy from `~/.agents/skills/how-we-work/assets/`:

- `goal.md`, `todo.md`, `sessions.md`, `meetings.md`, `exploration-tree.md`, `experiment-log.md`: to `docs/`, under the same name;
- `decisions.md`: one file a month, `docs/decisions/<YYYYMM>.md`;
- `issue.md`: one a problem, `docs/issues/<YYYYMMDD>-<topic>.md`, the day it was logged;
- `spec.md`: one a design, `docs/specs/<YYYYMMDD>-<topic>-spec.md`, the day the design settled.

The other files there belong to the references that name them. A project may add fields. These templates are in Chinese; a record that only agents read is kept in English, with the same fields.

**How to take work up again** stands in a section of `docs/sessions.md`, which the sync names to the next session. Work that a session cut off without warning would lose sight of (a survey, a long batch) gets its section when it starts; a session that closes, or turns to other work, before its own is done leaves one. An unattended run keeps this in its own document while it is on.

## What goes in

- **The user's words that something rests on:** what settled a question, set a requirement, corrected the work, or holds from now on. They stand in 「」 beside what they led to, with the date and what was in front of the user when they said it; dictation that came out scattered is put in order. A question in passing, a plain yes and a thought that led nowhere stay out (a decision's entry says who decided), and an idea for later is a to-do row. The session transcript keeps the rest.
- **Whose the rest is.** An option names its source; a cause you inferred is marked 推测; a proposal is marked 没拍板 until the user agrees; what reached you second-hand is marked as relayed and stays outside 「」.
- **What a later reader will use.** A list of what was sent or finished helps nobody.
- **Whether the user has seen it,** where they are to look at something: a commit does not say so.

## Issues

One problem per file, logged once it is a problem and not while it is still being talked through. `docs/issues/` holds the open ones only, since closed ones beside them get in the user's way.

- **While one is open,** its design is discussed with everything else read-only, and what the discussion yields goes into the issue as it comes. It is weighed before it is fixed or ranked: what the harm actually is, whether anything reads the thing, how many cases there are. Some are not worth fixing, and you say so. Open issues of one part are taken up together.
- **It closes when the problem no longer bites,** also where a contingency remains: the closing note says what is left and what would bring it back. The file gains `-fixed` in its name (`-wontfix` where it was dropped) and a line at its top saying where it went, moves to `docs/issues/archive/`, and every link to it is repointed.
- **Its reference folder leaves with it.** Look through it once, as a guard against losing something: a fact still in use and recorded nowhere else moves to where it is used. Then the folder goes to `archive/<YYYYMMDD>/` (the layout reference).

## Specs

A design is written whole before it is built; small agreed fixes need none. A draft goes into `docs/specs/` as well and reaches the user as a brief in the chat, since they do not read the file.

While it is being built, an error in it is corrected in place. Once built it is frozen: what the project now does is read from the code and the rules, and the spec is not kept in step with them. That is a default and not a lock: where a real need calls for a change in it, make it, dated. A redesign gets a new dated file, and the old one a line at its top, its text kept:

```markdown
> 已被 `<新文件>` 取代（YYYY-MM-DD）：<原因>
```

## Keeping records true

**History is appended, the present is rewritten.** Decisions, what others said and the experiment log grow at the end, and an old entry gains only a pointer to what later changed it and, in a decision, where the work it handed on landed. The to-do list, the sessions, the exploration tree, the alignment table, `docs/servers.md` and an issue's status show how things stand now, and are rewritten: what no longer holds comes out, and git keeps it.

A statement that no longer holds is one of two cases, told apart by whether it was true, or was the decision, when it was written:

- **Out of date: the text stays and says what replaced it.** A document gets the dated line above; an entry gets its pointer. A dated report stays as written, and what was learned later goes into a new one.
- **It never held: the statement comes out and the correct one stands in its place,** with a dated line under it saying that an earlier statement here was wrong and what showed it, without repeating it. A later session takes the records as true and builds on them, going further wrong with each step. So first list what rested on it (for data or a run, the experiments reference, *When something turns out wrong*), then correct every place that says it or relies on it, in the project's documents and the memory, logs, decisions and frozen specs included. A decision that rested on it is reopened with the user as a new entry. Until a rerun has given the right result, the statement is marked in doubt, dated, and corrected once it is there. Three things keep the sentence: a manuscript, whose change is the user's to decide (the papers reference, *Presenting the method*); a report the user has seen, where it is marked (the reports reference, *Handing over, and after*); and the session transcripts and git history.

Say in the chat which case it was and where the text changed.
