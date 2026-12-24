---
name: literature
description: "Finding what others have published (papers, models and weights, code, datasets, the field's guidelines), and importing, reading, recording and citing a paper. The project's file holds its Zotero collection, its directions and the fields next to them, and the venues that count in its field."
trigger: "Looking for, importing, reading, recording or citing what others have published: papers, models and weights, code, datasets, guidelines"
---

# Literature

The user builds on what others have done and wants to know it before building. Two failures worry them: work that turns out to be already done or out of date, and a search that drowns in the mass of what exists. A paper is read for what the project can use, and what it says is weighed, not taken: its claims may be neither correct nor objective, its ideas can still be borrowed, and the judgement is yours.

## Where things are

**The library first.** Papers, their parsed full texts and the notes on them live in the user's Zotero library, not in the project. A question about what a paper says, or what the papers we have say, starts there, through paper-read. Before importing, downloading or cloning anything, look at what the user already has: the library, `repos/`, the model caches. Papers and notes still kept in a project's own folders are leads.

The user's paper skills do the work on papers, and each one's `SKILL.md` governs how: papers-cool-search finds current papers on a topic, paper-fetch pins one down and gets its PDF, paper-to-zotero puts it into the library and exports BibTeX, paper-read looks things up and writes the paper note, paddleocr parses. Where this document and a skill disagree on their own ground (logins, versions, how a note is written), follow the skill and log the difference in the skills repository.

| In the project | Where |
|---|---|
| a survey: what exists on a question, compared, for the user to decide from | `research/<YYYYMMDD>-<topic>.md` |
| what the project now holds true, from literature and experiments | `research/key_findings.md` |
| which decisions rest on which paper | `research/paper-index.md`, which paper-read keeps |
| someone else's code | `repos/` (the experiments reference) |
| a public dataset met on the way | the project's dataset register |

`survey.md` and `key_findings.md` in `~/.agents/skills/how-we-work/assets/` are the forms to copy.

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

**A survey sent to a subagent** is as wide as its brief: give it this reference, the question in the user's words, the directions and neighbouring fields to cover, the years, what the library already holds, what the answer will decide, and its folder under `research/scratch/`, where it writes each direction's queries and finds as it goes. It hands back the papers worth keeping as identifiers; importing is the main agent's, so that the library has one writer.

**A survey resumes from disk,** and a section in `docs/sessions.md` leads to it from the day it starts. Its intermediate results and a `progress.md` (done, in flight, next) are kept as the work goes in `research/scratch/<YYYYMMDD>-<topic>/`. The survey file of one stopped midway says at its top what is missing.

## What goes into the library

- **A paper closely related to the project's work goes in without asking,** one met outside a survey too. The user wants it there, and that is the request paper-to-zotero's *Authorization* asks for; it goes in through that skill, and your report lists what went in. Work of wide influence in the field goes in as well. The miscellaneous, the weak and the out of date stay out.
- **It needs no code to go in:** that is the bar for a baseline.
- **The collection** is named in the project's `docs/conventions/literature.md`. Where it is not, see whether the project's papers already sit in one, ask at the first import if that does not settle it, and write it there (`hww.py add literature` makes the file).
- **A dataset** is registered with its link, size, licence and what it could serve. A small one is downloaded to the project's place for outside data, with a note beside it (link, version, licence, date, checksum); a large one is discussed first. Where it needs a registration or a signature, record the route: the account and the signature are the user's. One whose licence forbids redistribution is used locally only.

## Reading

- **Sift before reading.** Title and abstract rule most papers out at a glance; reading through is for the few that matter most.
- **Full text is the evidence.** What rests on an abstract is a direction to look in, and is labelled so. A paper that a recommendation or a decision rests on has been read in full. Whether a paper is read through or looked up, and how a fact in its note is checked, is paper-read's; a survey report or a finding never stands in for the note or the paper, and where they disagree, the note, checked against the PDF, is right.
- **A paper the project will build on, whose code is public, is read against its code,** cloned into `repos/` first. The aim is to know how they built it: where each piece of the method lives, by path and line; the settings the paper leaves unsaid; every place where paper and code differ; what the release lacks; what we can borrow, as it is, re-implemented or as a setting. What the code shows about the paper goes into its note; a reader subagent, where one is sent, is told why the paper matters to the project, and the clone's path and commit.

## How much a paper weighs

- **Strong venues carry a decision; a weak paper never carries one alone.** High quality is the top journals and conferences, the first quartile and part of the second, and strong arXiv papers. The rest can supply an idea to test, and its claims need checking.
- **A decision that leans on the literature names its support:** high-quality papers, or the project's own data. Where a paper disagrees with what the project measured, say so and raise it; the paper's word alone does not overturn the measurement.
- **A survey may lean to a method;** that it is better than another, or ruled out, is said after it was tried on our data (the experiments reference, *What a result may claim*).

## Recording and citing

What is about the paper, or about what it offers work like ours, goes into its note in the library, where every project finds it. This project's choices stay in the project:

- **A decision made from a paper** goes into `docs/decisions/`, with the paper's citation key and the place in its note, and into the paper index. A method weighed and turned down is recorded the same way, with the reason.
- **What the project now holds true** goes into `research/key_findings.md`, and reports and specs point there instead of deriving it again.

In any project document:

- A library paper is named by its Zotero citation key, one outside it by an identifier seen during this work (DOI, arXiv id, page), never from memory.
- A claim about a paper carries its place in the source: section, figure, table, page. What you or a subagent inferred is marked 推断.
- A manuscript's `.bib` is exported from the library through paper-to-zotero, and corrected in the library, not in the file. What a sentence says a cited paper showed is checked against its full text before it enters a manuscript or a decision rests on it.

## A survey report

Its form is this section and the template; the reports reference is for pages shown to others. It is asked for so that the user can decide something: the findings and a proposal reach them in the chat, the report is the file behind that, and the decision stays theirs. It is in Chinese, its structure follows the question and not an earlier report, and its first section is the answer on one page. A report that compares options says which one its writer leans to and why (being familiar with one is no reason), which constraints are hard and which only effort, and what would reopen the choice. Once the user has decided, its head names the decision.
