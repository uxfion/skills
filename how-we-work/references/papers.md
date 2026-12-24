---
name: papers
description: "Writing and changing a manuscript, its figures and tables, a cover letter and a response to reviewers. The project's file holds how it runs its paper: the journal and template, how it compiles, the order of its revision, its change log, its practice for figures, tables and letters."
trigger: "Writing or changing a manuscript, its figures or tables, a cover letter or a response to reviewers"
---

# Papers

The paper goes out under the user's name, to a reviewer who sees the paper and nothing else. So the reader meets one finished piece of work, what it states is what was done, and every change you make stays visible until the user has read it.

From the reports reference, *What the page claims* and *One voice* hold here too (read those two sections), and ids, paths and version labels of the project never enter the manuscript. Citations, and what a sentence says a cited paper showed, follow the literature reference.

## One whole

**The body shows one whole, not the running record of experiments and revisions.** Abstract, introduction, contributions, method, results, captions and discussion tell one argument, and every rewrite, and every option you put to the user, is written for that argument. This is a way of reading the paper, not a check of each decision against the full text.

- **A claim that recurs reads the same everywhere.** When one place changes, bring the others along in the same piece of work, the supplement, the cover letter and the response to reviewers included, and name them in your report.
- **A draft is written for the finished work,** from the project's goal and not from how far the experiments are this week: the tables and figures the paper will need stand in it, empty where the result is not in. Each gap goes to the to-do list as the run that fills it, and where running and writing compete for time, running comes first. Before the paper goes out every claim has its result; a number that was not obtained is never put in.
- **Its measure is the papers of the same journal or level.** Read several, hold ours against them in innovation, in how the story is told and in the amount of work, and fill the gaps. The story starts from the clinical or technical problem that the work solves.
- **Sentences are plain and literal,** at the level of a top venue, and tell that story well.

## Not defensive

A defensive sentence is said in advance for fear of what a reviewer might ask, and marks a text as written by AI. The rule is a pair: the first half alone deletes explanations a reader needs, the second alone brings the hedges back.

- **A sentence whose only job is to answer a question nobody asked is left out, or replaced by the positive fact.** "The threshold was not tuned on the test set." is defensive; "The threshold was set on the validation split." tells the reader what was done.
- **Where a reader stumbled, or the user expects one to, the text says what was done, once:** a definition, a total, which reference a metric uses, a table of the data where two counts do not seem to add up.

## Presenting the method

The evaluation is objective, and within that the paper presents the method at its best.

- **Never:** nothing is fabricated, and the way of evaluating is not tuned so that the method wins. A change to it is made because it judges more objectively, and is tried on a case or two before the full run.
- **Yours to do:** among presentations that are all true (which of several valid variants, references or related metrics is reported, in which order results appear) write the one that favours the method most, and tell the user in a line which you chose and what the others were. A variant is a candidate only when the method and settings the paper states produce it. A subgroup or a metric picked because its result looked good is said to be picked so (the experiments reference, *What a result may claim*). A weakness is said once, lightly, as a limit or a next step.
- **Reported first, decided by the user:** a finding materially unfavourable to the method, and any place where what the paper states and what the code or the data did disagree. Put it to them before any text changes, with the ways out (correct the text, or rerun as the paper states), the numbers each touches and what the paper would then say. A number copied wrong, where the traced output leaves one answer, you correct in red and report. Any other discrepancy is not settled by an agent on its own, in either direction; the records say what was actually done, and what the user decided.

## Facts

- **Every number, table and figure can be traced** to the weights, the script and the output that produced it, through one index that the project's `docs/conventions/papers.md` names (where there is none, set one up beside the manuscript), so that its inference can be run again; the index changes with the number. A number you cannot trace is raised before it is repeated.
- **Numbers agree** between text, tables and captions, with their units, and a reader's sums come out.
- **Facts about people, money, ethics and where data came from are the user's.** Author names and order, affiliations, grant numbers and their order (it can carry meaning), the ethics wording: enter what they give character for character, and ask for what is missing.
- **What a reviewer, a co-author or a supervisor said** is recorded in `docs/meetings.md` and followed point by point until the text or the response answers it, each weighed on its merits.

## Red until read

**What changed is red until the user has read it,** so that their eye goes to it. Mark sparingly: the words that changed, not the paragraph around them. Where a page would be mostly red the colour shows nothing: a passage written anew, or a draft they have never seen, is named in your report instead. In a LaTeX source a revision macro (`\rev{…}`) prints its content red, with a switch in the preamble that turns the colour off.

- **The red comes off only when the user says they have read those changes properly.** 「大致看了一遍」 is not that. A commit does not wait for the review: unread changes are committed red.
- **A deletion leaves nothing red on the page,** so name each one and its place in your report.
- **A figure the user drew or accepted, when redrawn,** stands beside the one they have seen.
- **A copy for someone else** is built with the colour switched off and the marks still in the source; afterwards the working state, red on, is restored.
- **A sentence that goes to the user as a question** is shown as a change: where it is, the original and the proposal, the Chinese of each, the changed words marked, the reason, then the options.
- **In an unattended run,** the versions prepared for a choice of the user's stand side by side, each named, none chosen.
