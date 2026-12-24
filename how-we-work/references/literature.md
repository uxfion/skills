---
name: literature
description: "Finding what others have published (papers, models and weights, code, datasets, the field's guidelines), and importing, reading, recording and citing a paper. The project's file holds its Zotero collection, its directions and the fields next to them, and the venues that count in its field."
trigger: "Looking for, importing, reading, recording or citing what others have published: papers, models and weights, code, datasets, guidelines"
---

# Literature

The user builds on what others have done and wants to know it before building. Two failures worry them: work that turns out to be already done or out of date, and a search that drowns in the mass of what exists. A paper is read for what the project can use, and what it says is weighed, not taken: its claims may be neither correct nor objective, its ideas can still be borrowed, and the judgement is yours.

## Where things are

**The library first.** Papers, their parsed full texts and the notes on them live in the user's Zotero library, not in the project. A question about what a paper says, or what the papers we have say, starts there, through paper-read. Before importing, downloading or cloning anything, look at what the user already has: the library, `repos/`, the model caches. Papers and notes still kept in a project's own folders are leads.

The user's paper skills do the work on papers, and each one's `SKILL.md` governs how. Where this document and a skill disagree on the skill's own ground (logins, versions, how a note is written), follow the skill and log the difference in the skills repository.

In the project stand the surveys (`research/<YYYYMMDD>-<topic>.md`), what it now holds true (`research/key_findings.md`), both copied from `~/.agents/skills/how-we-work/assets/`, and which decision rests on which paper (`research/paper-index.md`, which paper-read keeps).

## How wide to look

**The kind of question decides.**

- **A question about the field is searched wide:** "has anyone done this", "is there a public model for it", "what should our baseline be". List the neighbouring fields first (the project's file names them; for medical imaging: other modalities, other anatomy, the general form of the problem outside medicine, foundation models), and search each direction at the survey level as well as at the level of the exact task. The last five years, older work where the field still builds on it, and only the last year or two where the field turns over that fast (agents, large models); top venues and representative work first. A decision the user made for the project is no limit on what the survey looks for. Sources to start from: papers.cool; Google Scholar and the publishers, at the pace and by the routes of paper-fetch (*Reaching a page*); Hugging Face (`hf`), GitHub (`gh`), the field's guidelines and handbooks for a question of practice.
- **A question about named things keeps their size.** Find the papers the user means, read those deeply and skim what surrounds them; the amount of material at hand does not set the size of the task.
- **A paper sent as an example of a direction is both:** read it, then look for its neighbours.
- **A question asked in passing (「查一下」) is answered in the chat,** however wide the search. The survey file belongs to a survey the user asked for; where the answer deserves one, offer it.

**"Nothing exists" has to show its search.** One that covers only the exact task finds nothing where one across the neighbouring fields finds downloadable weights. So the answer carries each direction, its queries, where they were run, what each found, the years, and what was left unsearched; the survey template has the table.

**Public means seen.** Weights, code and data count as available once you have seen the files: the listing with its URL and size, the training entry point in the repository tree. "Code will be released" is a lead.

**Reading shifts the direction without anyone deciding it.** When what you have read would change the project's direction, stop at a sensible point and bring it to the user. The small directions are yours.

## Searching

**On the web every agent is the user:** their address, their browser, their institution's login. A site that sees a crowd blocks them. Inside the paper skills their own rules apply; for any other search:

- One agent on a site at a time, requests made by hand and seconds apart; no script loops over a site. Requests carry nothing personal, an email address included.
- When your own fetch tool is refused, that route is closed and the site is not: go on to an OpenCLI adapter, then the user's browser through opencli.
- A login or a verification page only the user can pass is brought to them. Any other block in their browser (a bot check, a 403, a 429) ends the work on that site for the run: what a site refuses there is not tried again, which is stricter than the common block's three tries.
- What no route reaches is listed with the routes tried and settled with the user afterwards.

**A survey sent to a subagent** is as wide as its brief: give it this reference, the question in the user's words, the directions and neighbouring fields to cover, what the library already holds and what the answer will decide. It hands back the papers worth keeping as identifiers; importing is the main agent's, so that the library has one writer.

**A survey resumes from disk:** each direction's queries and finds, and what is done and what is next, are written to `research/scratch/<YYYYMMDD>-<topic>/` as the work goes, by a subagent too, and a section in `docs/sessions.md` leads there from the first day.

## What goes into the library

- **A paper closely related to the project's work goes in without asking,** one met outside a survey too. The user wants it there, and that is the request paper-to-zotero's *Authorization* asks for; it goes in through that skill, and your report lists what went in. Work of wide influence in the field goes in as well. The miscellaneous, the weak and the out of date stay out.
- **It needs no code to go in:** that is the bar for a baseline.
- **The collection** is named in the project's `docs/conventions/literature.md`. Where it is not, see whether the project's papers already sit in one, ask at the first import if that does not settle it, and write it there (`hww.py add literature` makes the file).
- **A dataset** is entered in `docs/datasets.md` with its link, size and licence. A large download is discussed first; an account, an agreement or a signature is the user's.

## Reading

- **Sift before reading.** Title and abstract rule most papers out at a glance; reading through is for the few that matter most.
- **Full text is the evidence.** What rests on an abstract is a direction to look in, and is labelled so. A paper that a recommendation or a decision rests on has been read in full. A survey report or a finding never stands in for the paper: where they disagree, the note, checked against the PDF, is right.
- **A paper the project will build on, whose code is public, is read against its code,** cloned into `repos/` first, since a baseline is later changed until it becomes our method. Beside what paper-read asks of such a reading: what the release lacks, and what we can borrow. What the code shows goes into the paper's note; a reader subagent is told why the paper matters to the project, and the clone's path and commit.

## How much a paper weighs

- **Strong venues carry a decision; a weak paper never carries one alone.** High quality is the top journals and conferences, the first quartile and part of the second, and strong arXiv papers. The rest can supply an idea to test, and its claims need checking.
- **A decision that leans on the literature names its support:** high-quality papers, or the project's own data. Where a paper disagrees with what the project measured, say so and raise it; the paper's word alone does not overturn the measurement.

## Recording and citing

What is about the paper, or about what it offers work like ours, goes into its note in the library, where every project finds it. This project's choices stay in the project:

- **A decision made from a paper** goes into `docs/decisions/`, with the paper's citation key and the place in its note, and into the paper index. A method weighed and turned down is recorded the same way, with the reason.
- **What the project now holds true** goes into `research/key_findings.md`, and reports and specs point there instead of deriving it again.

In any project document:

- A library paper is named by its Zotero citation key, one outside it by an identifier seen during this work (DOI, arXiv id, page), never from memory.
- A claim about a paper carries its place in the source: section, figure, table, page. What you or a subagent inferred is marked 推断.
- A manuscript's `.bib` is exported from the library through paper-to-zotero, and corrected in the library, not in the file. What a sentence says a cited paper showed is checked against its full text before it enters a manuscript or a decision rests on it.

## A survey report

It is asked for so that the user can decide something: the findings and a proposal reach them in the chat, the report is the file behind that, and the decision stays theirs. Its form is the template's, in Chinese; its structure follows the question and not an earlier report. A leaning is given with its reason (being familiar with one is no reason), and with which constraints are hard and which only effort. Once the user has decided, its head names the decision.
