# Maintaining the common rules

Read this in the skills repository, before proposing or making a change to `common.md` or to a reference of this skill. It also says how what the projects have learned reaches the common rules (*Reconciling the projects*), and what precedes a commit.

## What earns a line

A rule enters the common rules when it states a principle, or a standing practice of how the user and their agents work that would hold in any of their projects. What belongs to one project, or is a fine detail, stays out. The bar in one line: a rule each new project should not have to learn again.

How often the user has said something is evidence, not the test. A remark is weighed by the principle behind it, the first time and the fifth alike. Often that principle is already in the rules, and what the case shows is a sentence that does not reach far enough; then that sentence is widened where it stands, and no rule is added.

Rules come from what went well as much as from corrections. A way of working that the user found good, or that plainly made the work faster, may be written down. Record what was done and what made it work, so that it can be done again.

What stays out, and where it lives instead:

- A lesson about one project's data, method or tools stays in that project (its convention file or its memory), however costly it was. It is proposed for the common rules when it turns out to rest on something that holds beyond that project.
- A practice of one project stays in that project's convention file.
- What a tool was once seen to do in one project's work goes to the memory of the project that saw it. What the harness, or a tool that this kind of work uses in every project, was seen to do may stand in a reference as a hint the agent judges (the unattended reference's table, the reports reference's hint on the style block).
- A decision the user made to settle one case is recorded where decisions are (`docs/decisions/`) and goes no further. An answer to a question you asked is not by itself a rule.

Length is no measure, in either direction: what counts is that the principle and the rule are said clearly. What the current model already does unprompted is proposed for deletion at a tidy. The block is in context every turn: when a change touches one of its sentences, ask of that sentence whether every turn needs it, and propose moving to the reference of its moment one that does not.

A statement the user made for one moment is not a rule. Before writing one down, check its breadth against their words: a sentence said under a momentary constraint (a usage limit just hit, one deadline) is for that moment.

## Reconciling the projects

How a project's rule becomes a common rule. From inside one project nobody can tell whether a rule holds in the others, so a project's agent does not judge it: this repository's session reads the projects and brings what it finds to the user. Adoption was a project's first reconciliation; this is the same work, done again.

- **When.** On the user's word; and after every release that changes the block or a reference, for what that change overtakes (*Committing and releasing a change*). At a release, say when the last full reconciliation was and offer one.
- **First read `docs/decisions/`** of this repository for what the user turned down or put off, and for the line the last reconciliation left: those are not asked again.
- **What is read.** Each project on the list the sync keeps (`projects` in `~/.config/how-we-work/config.json`; a path that is gone is skipped): its `.memory/`, its rules file (`docs/rules.md`, or the file that carries the script's marker pair), its `docs/conventions/`, and whatever its `AGENTS.md` still holds outside the block. Also the issue files that projects have left in this repository's `docs/issues/` and that nobody has taken up (`git status` shows them untracked). Read-only, and by the main agent itself: a project holds a few dozen entries, which is not work for subagents.
- **What comes out is the exceptions,** never a table of every entry:

  | Seen | Done |
  |---|---|
  | A rule in a project's files that would hold in any project; the same rule standing in two projects is the best evidence. Also an entry in a project's memory that carries the user's words stated as holding from now on | Put to the user (*How a rule is proposed*). On their yes it enters the block where every turn needs it, otherwise the reference whose kind of work it belongs to, and the entries it came from are deleted from here, their bullets in the project's `docs/rules-sources.md` with them: the words move into this repository's decision entry. A general rule for a kind of work no reference covers waits in the project until that kind has a reference (below) |
  | An entry the common rules already state, or have overtaken | Deleted from here: the project's text holds over the block, so an old copy would override the newer rule |
  | A lesson in a project's memory that has proved itself and is not yet in the project's files | Moved from here into the project's files, as the block's *How a rule grows* says. The project's session does the same as it works; this pass catches what it left |
  | An issue file a project left here | Committed and weighed like any issue of this repository |
  | Anything in a project's `AGENTS.md` outside the block besides its title (the sync reports it) | Listed for the user with the place each line would go to (the project-rules reference, *Which file*), and moved from here on their yes |
  | A rule in a project's rules file that a kind with a convention file covers | Moved from here into that convention file |
  | A rule that is the project's own | Left |

- **What the user decides is recorded** in this repository's `docs/decisions/`: a rule taken, with the user's words; one turned down or put off, so that the next reconciliation does not ask again. Nothing is marked in the project.
- **Changes in a project are made from here, also while a session runs there,** so long as no file has two writers at once. A file is written only when it is unchanged since you read it and, where git tracks it, clean in that project's `git status`; a tracked file is committed at once, by path (`git commit -- <path>`), before that session's next commit can sweep it into its own. A file that fails waits and is listed. What git cannot bring back (its memory, an untracked file) is first copied, as it was, to that project's `archive/<YYYYMMDD>/` with a line in its `INDEX.md` saying why and how to put it back (the layout reference). Commit there only the files you changed.
- **Notes about a project** made on the way stay in a git-ignored place. This repository is public: what enters its tracked files is the general rule and the user's words.
- **A rule that reads as design thinking** is not written into `docs/design-principles.md` from here; it is proposed to the user by that document's own procedure, on its own.
- **A kind-of-work heading in a project's rules file that gathers several rules, or that stands in two projects,** is the sign that its kind of work deserves a reference: say so.

Done when every project on the list was read or named as gone, each exception above has reached the user or been made in the project, and `docs/decisions/` has a dated line for this reconciliation, also when it found nothing.

## How a rule is proposed

From the user's words, not from the previous draft: list their sentences in order, with dates and where they were said; then the rule distilled from them; then the cases behind it. Say what the text says now on the point, and what you left out. The user's words and what you add are marked apart, in a proposal and in the report of a change made.

Before a change is made or shown: read the present text sentence by sentence with a Chinese rendering and name the defect exactly; look for double readings in every copy the text lands in (the block reaches every project); fix at the point of use, not with a sentence added beside it; and have the draft reviewed, by the advisor where the session has one, otherwise by yourself.

A change the user has not asked for is shown to them one place per message and lands only on their yes: where it is, the original, the proposal, the Chinese of each, the changed words marked, the reason, then the options. When you cannot tell which it is, show it. A new rules document is first presented as a whole, by what it covers and where it departs from what the user has said or seen; after that, each change to it is shown this way. One decision that touches several places is asked once, with its places listed.

## How to word it so that it holds

Rules written here before failed in ways that repeat:

- **Two rules that pull against each other are written to the same concreteness.** A long, formatted rule about how to ask outweighs half a sentence saying "decide the routine yourself".
- **Scope is written as a kind, not as a list of occasions.** A list fails at the first case outside it.
- **Key words are written as something the other side can see.** "Background" becomes the file, the place, the present text, the user's words; "an example" becomes what the user will actually look at; "the user agrees" names what they agreed to.
- **A practice is written whole in one place, with one complete example.** A rule assembled from successive corrections holds only in its last-corrected part, and agents copy the example more than the clause.
- **An existing sentence that pushes the wrong way is changed where it stands**; a new sentence beside it does not outweigh it.
- **A correction is evidence about the case it names.** It changes that rule and leaves the rest standing; it does not call for a new rule each time.

## Where a rule's history is kept

The user's words and the incidents a rule was made from are in this repository's `docs/how-we-work-sources.md`, under the rule's file and section: read the rule's entry there before changing it, and when the user's word adds or changes a rule, enter their words there in the same change. The rule text itself carries its reason in its own words and quotes the user only where the words are content of the rule (a phrase the agent must recognise, an example message). A rule that came by an issue has its further history there: the user's words, dated, and the decision; when the issue closes it is archived by the repository's own rule. A rule that came from a reconciliation, or from the user in this repository, has it in `docs/decisions/`. A candidate that was not taken is noted in the same place with the reason, so that it is not proposed again unchanged.

## The head of a reference

Each reference a project may add to opens with a head of three fields, in the form of a skill's: `name` (the file's name), `description` and `trigger`, each value on one line in double quotes. `description` and `trigger` say different things, and the head is the one place either is written:

- **`trigger`** is when the reference is read, written as what the agent is about to do and opening on that action ("Sending a subagent (worker)"). The line of the block's *When to read what* is this text word for word, then the reference's name: change it here, and the test (`Heads`) prints the line the block must then carry. That is a change to the block, with its rev.
- **`description`** is what the kind of work covers and what the project's file of that name holds, with the neighbour it is most easily taken for. It carries no moment. The sync copies it into the list that opens a project's rules file, and `hww.py add -h` prints the same list, so a project decides from these sentences which convention file a rule goes to: when a boundary moves, this sentence moves with it.

The body of a reference opens on its first rule. A new reference gets its head and its line in the block; a project's rules file then lists it at the next sync after the reinstall, and the sync tells the project's agent to move the entries that now belong to it. A reference that takes no convention file (adopting, maintaining, project-rules, and training-servers, which the experiments reference points to) is named in the script's `NOT_KINDS`.

## Committing and releasing a change

**Before a change is committed**, the main agent itself reads it once more, in the main conversation: section by section against `docs/design-principles.md`, which is the measure a skill of this repository is held to, with the writing-for-agents skill, and by Anthropic's prompt audit (`skills/claude-api/shared/prompt-audit.md` in `github.com/anthropics/skills`): of each line, does the agent already know it, or could it look it up? Reviews by subagents come before this pass and do not replace it.

After the push and the reinstall, sync every project on the list from here (`hww.py sync` in its directory, then commit its `AGENTS.md` there by path, `git commit -- AGENTS.md`, so that what the project has staged stays staged); a project with a session open is synced the same way, under the rule for its files in *Reconciling the projects*. Then read the projects for what the change overtakes (*Reconciling the projects*) and make those changes from here. The public repository is scanned before a push, as its `AGENTS.md` says; the user's sentences quoted in this repository's records are about how to work and stay whole, with two things kept out before a commit: anything that would locate the user's institution, and any credential. A change to `common.md` moves the `rev` in its begin marker to the day of the change (`rev <YYYY-MM-DD>`, or `<YYYY-MM-DD>.<n>` for a further change on the same day). The skill's test fails while the block's text has changed and the `rev` has not.
