# Design principles

How the skills, rules and documents of this repository are designed, written and checked, and how a design is settled with the user. The sections follow the work: what to read and measure against, what agents are like, settling the design, making it, dividing the work, writing, checking, and learning from use, which leads back to the first. Read it whole before designing or changing a skill or a rule. Other work needs its part: putting a design to the user §3; sending a subagent §2 and §5; writing a document §1, §2 and §6; writing a command, [design-principles-commands.md](design-principles-commands.md). Running a skill needs only its SKILL.md. The user's words behind a principle are in [design-principles-sources.md](design-principles-sources.md), for checking an origin.

## 1. The measure

**What the measure is for:** the whole system works more efficiently and really moves the project forward. Each change is judged by one thing: does it let the agent work better, faster or more reliably? Ask first what is missing, then what is in the way. What helps goes in, what gets in the way comes out; neither shorter nor longer is a goal.

**First, the texts that say what today's models need from a harness, and what they no longer need:**

- *Best practices for Claude Code*: write down only what the agent can't see for itself, give it a check to run, and enforce outside the file the rules that can't have exceptions.
- *Rethinking Claude Code best practices*: what to take out of an instruction file, and what the model, the harness and the environment each take over from the user.
- *Unhobbling agent harnesses*: structure that helped an earlier model holds a newer one back; give the goal, the reasons and the completion criteria, and leave the way open.
- *A practical guide to shipping with Claude Code*: what the agent settles itself, what goes up to a person, and when a repeated correction becomes a rule.
- *Getting the most out of Opus 5.6*: hand over the full problem with a way to check it, and say how much checking is enough.

**Read whole before changing anything:** these five, the texts on the kind of thing being changed, and the thing itself, from start to end. A search for a word finds a sentence and misses its conditions. What was read whole in this session and is still in context counts; after a compaction it is read again.

| What is changed | Read as well |
|---|---|
| An instruction file (AGENTS.md, CLAUDE.md, the common block) | *How Claude remembers your project*; *Steering Claude Code*; *The new rules of context engineering* |
| A skill or a reference | *Extend Claude with skills*; *Skill authoring best practices*; *How we use skills* |
| A brief, or how work is split among agents | *Create custom subagents*; *When to fold subagents into your main agent loop* |
| A long or unattended run | *Keep Claude working toward a goal*; *Prompting best practices*, its section on long-horizon work and state; *Choose a permission mode*, its section on when auto mode falls back; *Using a "chaos loop" to harden the Claude Docs launch* |
| How something is put to the user, or drawn out of them | *A field guide to Claude Fable: finding your unknowns* |

Claude Code's docs are at `code.claude.com/docs`, the platform's at `platform.claude.com/docs`; the posts and articles at `claude.dev/blog`, `claude.com/resources/articles` and `www.anthropic.com/engineering`. `docs/rules.md` says where this machine keeps its copy. Models change fast, so the newest text holds over an older one, and a docs page, which is kept current, over a post.

**Then four standards,** which everything written here is held to, in one full pass when the work is done:

- **These principles,** and with them the user's decisions.
- **Anthropic's official docs and best practices:** what works with the current models, and the words for it. Where they cover a point, use their words, which are worked over and tested, and take the whole passage, when to and when not to. See whom it is written for: a prompt line for an application that calls the API is not needed in Claude Code. A page that mentions a behaviour is no reason for a rule; having seen the behaviour here is.
- **The writing-for-agents skill**: how a text is built, its structure, pointers, completion criteria and leading words.
- **Anthropic's prompt audit** (`shared/prompt-audit.md` of the `claude-api` skill): what comes out, text for older models, what the agent already knows, instructions that contradict each other.

Where they differ, the official docs hold. Only a decision of the user's stands above them; where one differs from the docs, say so, so that the user can decide again. How the measure grows is in §8.

## 2. What agents are like

Everything after this rests on these eight points. They are true of today's models and are looked at again with each new one.

1. **They are capable, and keep improving.** Say what must hold: the goal, what the result has to be, an interface others rely on, a safety line, a decision of the user's, each with its reason. Leave the way there to them, except where the order or completeness of steps matters. A constraint earns its place by what goes wrong without it; past that point, rules cost attention, can backfire and hold the agent back from the better way.
2. **What helped an earlier model holds a newer one back.** Every rule, step and check encodes an assumption about what the model can't do on its own, and is tested again when the model changes (§8).
3. **Their attention is finite.** Every line in context competes with the work. Aim for the minimal set of information that fully outlines the behaviour wanted, minimal not meaning short, and put the rest where it is read when needed.
4. **They follow what is written, and stretch it** beyond the case it was written for (§6, *A rule*).
5. **What they read guides them; it does not bind them.** What may have no exceptions is enforced, not only written (§6, *A rule*).
6. **They judge their own work kindly.** Ask for the evidence, not for the claim, and have what is big or risky reviewed by one that has not seen how it was made (§5, §7).
7. **On long work they drift:** they stop after part of it, or lose the goal over several compactions. The goal, the list of what is left and what must stay true throughout live in files, looked at again at each stretch.
8. **One that has seen everything does better than several that hand over summaries.** More agents pay where the work splits into pieces that need little from each other, where output would flood the conversation, or where fresh eyes are wanted (§5).

## 3. Deciding with the user

- **Facts are yours, key decisions are the user's.** What the environment can tell is looked up. The direction and the key decisions go to the user; the rest you decide, and say in a line what you chose and why.
- **The user's words are direction.** A suggestion, an example or a passing phrase says where to go; its method is often just the one in view. Work out the outcome they want and weigh their method against the evidence, part by part. Where a part holds, carry it out; where you doubt one, bring the evidence and the options before changing anything. When a plan looks like a detour, name the more fundamental way first and ask whether its conditions hold; once they say they do not, or keep their plan, carry their plan out well. A correction is evidence about the case it names: re-weigh what it changes and keep the rest standing.
- **Help them find what they have not said.** In a field new to them, say what they have not thought to ask. What they know only when they see it is found with a mock-up, or a few clearly different directions to react to, before anything is built.
- **One question at a time, in the chat,** never in a dialog tool, starting with the one the others depend on; after each answer, work out again what is still open, until the answers add up to a spec the user confirms. Each has the background it needs, the options labelled A/B/C with a short example each, the recommendation and why. A number you propose is labelled yours.
- **A design is explained by example,** in the turn's final message: the overall idea in a few sentences, first the decisions they are most likely to change, one concrete case walked through, then the rough structure, in plain words, and where it departs from these principles and why.
- **Decisions are written down as they settle,** in `docs/decisions/`; what the discussion yields before that goes into its issue or spec, where a proposal stays marked 没拍板 until the user agrees.

## 4. Designing

1. **Research what the design depends on,** before choosing commands or interfaces: docs, then source, the plugins installed, the alternatives that could be reused; a real round trip where the design depends on what a write preserves or changes. A local fix needs the behaviour it affects and its callers; a new workflow, all its stages and external interfaces.
2. **Design top-down:** the stages, what passes between them and who does each, as a whole, in a dated spec with a written definition of done: the requirements, and the edge cases that need a test.
3. **Review before building, and once it is built** (§7): first your own check of the design, with the question whether there is a smarter way; then, where what was built is big or risky, a fresh reviewer. A small fix with well-understood, limited effects goes straight into code and docs, with focused verification of the affected behaviour and callers, without a spec or a design review.

**What a good design looks like:**

- **Efficient and elegant.** The simplest approach that meets the task, its benefit weighed against what it adds to use and maintenance. Build what the task requires; leave speculative needs for later. Reuse an existing mechanism where it fits. A local fix is enough while the design holds; where problems expose a flaw in it, address their common cause instead of adding a rule for each case. Judge the whole workflow, scripts, agents, documents, tests and the user's effort together; code size and issues closed are signals, not goals. The work is held to the same standard as what it builds: the research, subagents, reviews, checks, questions and documents a task gets are the ones it needs.
- **Remove a step before automating it.**
- **Facts recorded upstream.** When a later reader has to guess something, find the earliest moment the fact was in hand and record it there, in a fixed form: a PDF's version at download, while the publisher's page is still there. A smarter guess downstream keeps growing exceptions.
- **Cut where it pays.** A module earns its place when deleting it would concentrate complexity, not just move it; a seam is real once two users stand on it. A separate skill earns its always-loaded description only when it is invoked on its own or another skill must reach it. Each piece of knowledge has one home. Parts that change at different speeds, site hints, definitions, code, sit apart.
- **A standard where cases share a shape, the rest per case.** The shared part is defined once; what only some cases need stays theirs.
- **Settings serve choices the user needs.** A config value holds their standing choice, with a per-run override when needed. A behaviour they no longer need is removed, existing callers taken into account; that it was built and tested is no reason to keep it behind a switch. When it is unclear whether they are turning it off for now or dropping it, ask.
- **Reuse is decided function by function.** An existing tool is taken where it does the job at least as well as our scripts and an agent's judgement; ours is kept where it is better. Completeness, checkability before a write, control, simplicity, maintenance and risk decide, and a tool left aside gets a technical reason; licences are no criterion. So our metadata agent stays, which combines several sources and previews before writing, where Zotero's translators take one source and write directly.
- **What the harness offers comes first:** a goal, a workflow, a hook, auto memory, a worktree, a bundled skill. One of our own is made for what it cannot do, or not on every harness we use, and goes once the harness does it as well.
- **Orchestrate, don't absorb.** Skills and scripts call each other's and other tools' own commands, and add only what those lack, since the tools are updated faster than a re-implementation. OpenCLI is the adapter layer: adapters are discovered at run time, `opencli browser` is the last fallback, and no skill binds itself to one adapter. A tool's `--help` and docs come before a helper of our own; where they leave a behaviour open, its source is read, not guessed. Tools are kept current.
- **Small, independent, pure-Python scripts,** one function each, coding only the deterministic gaps; the stable interface is the artifacts passed between them, so tools stay replaceable. They are run by uv, dependencies in the script's PEP 723 block, never a library vendored to dodge one. No other runtime, Node included: a non-Python tool enters only as an external CLI, or not at all, and which of the two is said. Each skill installs on its own: a small helper two skills share is copied into each, its header naming the source and the commit.
- **Python inside, Unix outside.** Every command a skill offers is designed, from its first draft, as a Unix/Linux tool, which agents already drive without reading its help. The conventions are in [design-principles-commands.md](design-principles-commands.md).

## 5. Dividing the work

### Scripts, agents and the user

- **Scripts** do what is the same every time and certain: request, download, file, compare identifiers, record, wait, report. They are small, independent and cheap to run again.
- **Agents** do what differs from case to case, is uncertain or is new: a page a script cannot get past, two records that may be one paper, a site behaving in a way not met before. An agent looks (a page's elements, a file's pages as images), explores and acts toward the goal. The jobs in the middle of a flow, searching, picking candidates, judging, asking when something is ambiguous, are written as prompt, not code.
- **The user** does only what only they can: type a password, pass a CAPTCHA, make a decision. Every step up to it, the clicks to a login page included, is the agent's.

**The boundary is the script's certainty.** A script settles a case only when nothing is left to judge: the same bytes, an identifier that matches, the host's own words stating the fact. Otherwise, or where two independent methods disagree, it stops and hands the case over with its evidence; doubt of any kind counts. Recall beats precision: a doubtful case sent to an agent costs one look, a wrong case settled by a script costs the result. A regex, a keyword list, a threshold or a special case per site that decides an uncertain branch is a script past its boundary; the matcher is removed, not extended, and where a handoff was missed, the handoff is mended. A rule a script applies is first tried on a few real cases.

**Knowledge stays open.** A scheme, a vocabulary or a list in a skill is a starting point and says so: the agent extends it for a new case and reports it, and what the user changes in conversation holds from then on. Each list, and each "only", is checked for whether it would stop an agent from doing the sensible new thing. What sites, publishers and tools were seen to do is a hint for the agent to judge, never recognition code, since they differ and change. The skill fixes definitions and vocabulary; recognising them is the agent's judgement, and where it is not confident, the page itself is looked at. What varies by machine, where files go, which GPU, how to recover, is principles and hints in the tool's own vocabulary; the script does what is the same everywhere.

### Handoffs

- **Every passage of work is designed, in both directions:** script to agent, main agent to subagent, agent to user, and back. What passes, a brief, a record or files, names whom it goes to, the task, the requirements, the product and every file needed, so that the taker acts without guessing. Where a script stops, the SKILL.md says who takes over, with what brief, what comes back and which command records it; then the script resumes where it stopped. The user never has to prompt for a handoff.
- **State lives in files**, and each file, block or field has one writer: an answer enters only through the command that records it. A run that stops and resumes finds the judgements already made.
- **What needs the user is gathered** into one message at the run's pause, each item with its evidence and the answers it takes. Only what cannot wait, a gate or a password, alerts at once.

### Subagents

- **Who takes what.** In a batch, one work item goes to one subagent, which carries it through every remaining step, in its own browser tab, and is resumed for a later pass; where it cannot be, a fresh one gets the same brief and the records. Judgements that need no page go in batches, so that only the answers return. Research and other work with verbose output goes out too, independent questions in parallel. An agent that calls a skill for its own task carries that task itself. Synthesis and design stay in the main conversation, whose phases share the context.
- **How many, on which model.** At most 8 at once. The items of a batch, browser work and small checks run in the background on a cheap model; research and other side tasks on the default model.
- **Divide by the context the work needs,** not by kind of work.
- **The brief is the contract.** The dispatch, in the SKILL.md, names the role, its model and effort level, what each one and each resume fills in, and how the result is checked. The brief file holds the goal and its reason; the inputs, by path; the product, its place and the one folder it writes to; a done-when it can run and that can fail, with what must be looked at; the report, the evidence for the done-when and then exceptions only; and the rules it cannot read elsewhere: it sends no agents of its own, runs no git command that changes anything, and says when it cannot finish. How to do the work is the subagent's.
- **Its report is a hypothesis.** What a decision rests on is checked; the rest is taken as reported, and the work is not redone. An objection from another agent is checked too, not obeyed.
- **Writes stay contained.** The folder a subagent writes to is created first, and `git status` is run once it returns.
- **On the web, every agent is the user:** their IP, their Chrome, their institution's login, so a site that sees a crowd blocks the user. Each brief for the web carries the skill's lines for it: work by hand, one request at a time, seconds apart. A challenge the user can pass goes to them; the first other block, a bot check, a 403 or a 429, ends that agent's work on that site for the run, reported. The item waits on that route: a block is a pause, not a verdict on the route.
- **A redesign stays one design:** the main conversation writes the shared interfaces and an exemplar first; then independent modules are ported onto them in parallel.

### Not finished, not known

- **Undecided never blocks the deliverable.** What cannot be settled is recorded as unknown, listed for a later look, and the run goes on: a file that passed the paper check is kept even when its version is undecided.
- **A taker that cannot finish says** what it tried, what it established and what is still needed.
- **A run reaches what the skill requires,** a test run included: the results, the done-whens, the safety lines, the records later steps read. Where the case calls for another way there, the agent takes it and says what it did differently and why. When a script fails and the cause is unknown, an agent looks and acts; nobody routes around it in silence.

## 6. Writing

This holds for every document, whoever reads it, among them a SKILL.md and its references, a command's help and messages, comments, AGENTS.md, specs, briefs, memory, and what the user reads: what makes a text predictable for an agent makes it readable for the user. The agent settles the wording itself and reports in brief; instruction text is the exception (§8).

- **Write from the task and its reader.** An old document, draft or template is a lead for facts, which are then checked; it is never the model for structure, order or wording. Where the old shape no longer fits, write it anew.
- **What stays, what goes.** What stays, however long it makes the text: who the reader is, the facts no file states, the quality bar, what would be rediscovered every session. Before writing a line down, ask: could the agent find this by reading the files, and would it go and look? What goes: what is yes to both, what the model does by default, a path or a version the code will outgrow, the story of how a rule came about.
- **As specific as the task is fragile:** a script where a specific sequence must be followed, general direction where multiple approaches are valid. A short example steers the format of an output; a full worked page constrains the agent, and goes in only where the user has chosen that form.
- **Words the reader already knows.** Main agent, subagent (worker) and user (用户), never a word like 人 that could mean any of them; a plain description rather than a coined label. A new term goes to the user with its meaning before it is used.
- **Language by reader.** What agents read is English, quoting the user verbatim in Chinese; what the user reads (README, issues, reports) is Chinese. An existing file keeps its language.

**A rule** is said once, at normal volume, with its reason, when it applies and when it does not. One written only from the time it was missed fires everywhere, so read it against a case where it should act and one close by where it should not; a skill's description is held to the same two sides. A rule that makes the agent wait or ask also says what goes ahead without asking. A rule that one session's stumble produced stays only if it would have helped most sessions. A rule with no exceptions at all is enforced by a script, a hook or a deny rule, and that set stays small, since each will now and then fire when it shouldn't. A preference stays in the text, and a line that keeps being missed needs a shorter file around it, not more emphasis.

**Skill text.** Standing instructions stand near the top of `SKILL.md`, since after a compaction Claude Code keeps only its start; references are linked from it directly, one level deep, and one longer than 100 lines opens with its contents, since an agent may read only the start. The highest-signal part is the gotchas, what agents ran into, added to as new cases come up. A skill leaves out what other layers govern; for an external CLI, its `--help` is enough, plus hints of practices established. The way a skill reaches pages, and principles like these, stand in the skill's own prompt, not in the global instructions. The repository is public: no personal facts (`docs/rules.md` has the placeholders).

## 7. Checking

- **Every step ends on a done-when** that is checkable, exhaustive and able to fail: it names the observation that would show it false.
- **In proportion, by the lightest means that settles it:** a search, a query or a parser before a render or a rerun. Run the tests for what you changed, once. Run the full suite once at the end. For a bug that's hard to reproduce, or a risky change like a migration, check as much as you need to.
- **Few strong tests,** end to end at each script's seam, with expected values from a source independent of the code. A requirement is automated when it can be checked reliably and the check is worth maintaining, tied to the requirements and the agreed interfaces; design judgements stay with the agent. A failure is held against the requirement before the code or the check is changed.
- **Your own check first:** the design against the requirements, against the sources it relies on, as an agent new to it would read it, and against the question whether there is a smarter way.
- **A fresh reviewer** where a big or risky change was built, or something people are going to look at. Fresh means it has not seen the reasoning; it still gets the spec and everything the change touches, the other side of an interface included. It has criteria: every requirement implemented, the edge cases tested, only gaps that affect correctness reported, since one asked only to find problems always finds some. One round is usually enough, two at most. The main agent verifies the evidence behind each finding and judges which changes serve the task.
- **Heuristics validated blind.** A heuristic component is explored in stages; after each, it is reviewed and the question asked whether a better approach exists. Before held-out results are seen, the code is frozen and what counts as a failure is written down; it is tested on data it was not tuned on, and a spent test set needs new data. Whoever grades cannot tell which output is which, and the main agent looks itself at the items a decision rests on. The user sees every option and the recommended one before any code changes.

## 8. Learning from use

- **From a text.** Whatever helps our rules and skills, the use of a harness or of Claude Code, or communication with agents is taken in. What goes to the core is read each time: it joins the five or the table (§1). From the rest only the essence is taken, what changes how we design, into the principle it bears on. Everything else is read to know that it is there, and is not written down: learning is not adding. What a text brought is told to the user.
- **From the user.** A correction is first held against the text. Where the rule was clear and was not followed, the work is corrected and not the rule. Where the text has to change, the change and its reason are shown to them before it is made; their words go into the sources file, dated, with the scene.
- **From a skill in use.** A skill starts from what an agent gets wrong without it, and is improved from what a fresh agent does with it on real tasks: the installed copy, on the model in use, from a project's directory and not from this repository, whose issues and commit messages hold the answer. Whether it helps at all is seen by running the same tasks with and without it, as skill-creator does.
- **From a new model.** Run the prompt audit and read what the docs now say differently. Take pieces away one at a time and keep what still carries the result; choose the model and effort level of each role again, since a level does not mean the same on another model. What records how the user wants a thing done is another kind: it stays whatever the model can do, and changes with their word.
- **Rules are retired, not only added.** Agents add them far more readily than they retire them, so a proposal for a new one names the sentence it replaces, widens or removes, or says that there is none. When a rule is changed or withdrawn, its restatements in the skills, the conventions and the memories change with it. A part that has grown by patches is written anew.
- **How a change of instruction text is made** (AGENTS.md, `agent-instructions/`, these principles). It is written from the user's points, not from the last draft, at the point of use, not with a patch sentence, and read for a second meaning in every place it lands. What they have not asked for is shown first and waits for their word: its direction in brief, for one piece of work at once, what changes, what stays, what they will notice, which of their earlier words it touches. The line-by-line comparison (原文, 修改建议, the Chinese of both, the reason) is kept in a file and shown when asked for. The global instructions and these principles change only with the user's consent.
