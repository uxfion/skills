---
name: experiments
description: "Choosing, running and reading experiments: a run a conclusion rests on, upstream code, environments, and what follows a run (an incident, a defect found later, the next run). The project's file holds what its experiments need: its Python and framework build, its data and held-out cases, its checks and approvals before a run, its expert references, the facts of its machines that bite when forgotten. How a result is shown to someone belongs to `reports`; what the method or the product itself must be belongs to the project's rules file."
trigger: "Working on an experiment, a look at its code, data, runs or results included; saying what a result shows; using upstream code or building an environment. An experiment is any run a conclusion will rest on: training, a processing or evaluation batch, model calls that rate outputs or are themselves the conditions compared"
---

# Experiments

An experiment is worth its cost when its result changes something: a decision, a sentence of the paper, the next step. It is finished when three who come after you find what they need in its files: the user, who decides from the result; a later session, which goes on without your memory; a supervisor or reviewer, who asks how a number was obtained.

Contents: exploring or confirming · what runs next · one line, one directory · before a costly run · looking · an expert's reference · what a result may claim · when something turns out wrong · environment and upstream code.

## Exploring or confirming

The two need different rigour, and the experiment's README says which it is. In both, the outputs are looked at, data in two roles is checked for a leak, and what is compared runs along one path.

- **Exploring finds where to go:** several routes side by side that differ in kind, one pass each, in the cheapest setup that can still show the difference. The spread of the base (the range of its score over a few seeds) is measured once, early: a gain that exceeds it enters the method for now, to be confirmed with the whole, and a route that lost one pass is parked, not refuted. What exploring found is shown as a direction, with the number of runs behind it, a meeting's page included, and not as a finding.
- **Confirming shows that something holds:** the method stands still, and all of *What a result may claim* applies, over several seeds and on cases that did not pick the winner; where there are too few cases for that, the claim says so. Repeats belong here, since while the method still changes, each change throws them away.

## What runs next

**The goal decides, not what is at hand.** Rank the open directions together by what `docs/goal.md` still lacks; while the method still changes, our own ideas come first and repeats last. Before a run, name what its result will change and how each outcome will be read; a run that changes nothing is not started. Where the results are for a page or a meeting, read the reports reference before the runs start: which cases are saved, the random and the failed ones among them, is settled then. When the run that matters most is not ready, making it ready is the next job, and one that merely is ready does not take its place.

- **The measure before the method.** Try a new measure and its pass line on answers you know: the input untouched, a worsened one, a case known to be good. Where doing nothing passes, or the good case fails, repair the measure first, since every verdict made with it falls with it. What the data cannot measure is put to the expert or the user early, while exploring goes on with what can be read.
- **A doubt whether an idea will work is a reading to take,** where the test is cheap, and not a reason to leave it out.
- **A run that ends is half the work.** Look, write the verdict and what explains it, search the literature where the result raises a question, bring `docs/exploration-tree.md` up to date, the line's node and the 现在 at its top (a missing record file is copied from the skill's `assets/`), and choose again across all open directions, with the reason in its 选择记录.
- **The queue is several deep,** so that a card goes from one run to the next. How a long run is launched and watched, on this machine too, is in the training-servers reference (*Launching*, *Watching*).
- **Where part works and part fails, go on with what works** and park the rest, with what would reopen it. When a whole line has stopped paying, say so first, with the numbers and what the main line still lacks: closing a direction is the user's decision, parking a part is yours.

## One line of work, one directory

`experiments/<YYYYMMDD>-<topic>/`: the day it starts, then its gist or main change, so that the folder list reads as a history. Pausing, resuming, repairing, repeating and a cheaper trial all stay in it, since a smaller copy or a "-clean" copy splits one line over places nobody can compare later; saving cost means letting the running units finish and holding the rest back. Ideas tried against each other on one question are runs of one line; a new version of the method is a new line.

| In it | What | In git |
|---|---|---|
| `README.md` | the whole of the experiment in one read, for an agent that was not there: English, the user's words in Chinese. Copied from `~/.agents/skills/how-we-work/assets/experiment.md` when the line starts, and kept to how things now stand | yes |
| `NOTES.md` | the dated notes of the work, where there are any | yes |
| code, configs, `pyproject.toml`, `uv.lock` | the experiment's own | yes |
| `<repo>/` | its own copy of upstream code (below) | no |
| `runs/` | a record per run, small metrics and manifests | yes |
| `outputs/` | what the runs produce, a folder per run, trained weights included | no |
| `preview/` | what the user looks at while the work is moving, so that they can correct a wrong turn early: numbered steps, input beside result, a line on what each shows | no |

**A run's record,** `runs/<YYYYMMDD-HHMM>.json` or what the project's scripts write, lets anyone say later exactly what ran:

- the command, its start and end, and whatever can change under a comparison: the commits of upstream and of our own code, the config and the data by checksum, the host and GPU; for model calls the model snapshot, the effort and the harness version, since a harness can update itself in the middle of a campaign;
- what the run did not do, so that no report presents it as done;
- where a run is many independent units (a case, a model call), a small record for each;
- its status: `running`, `done`, `failed` or `interrupted`. Failed and interrupted runs are kept. A run resumed from its checkpoint is the same run and lists each interruption; a host that went down is `interrupted`, never a failure of the method.

A finished run is never overwritten: a repeat is a new run beside it, and changed data is a new version of the data.

**Training is resumable:** the same command, run again after any stop, goes on from the last checkpoint, and a batch skips what is done. Before the first full run, stop once at a checkpoint and see that it resumes.

**The day a line finishes,** its conclusion and reflection are in the README, `docs/experiment-log.md` has an entry, and its node in `docs/exploration-tree.md` shows where it stands and what is next.

## Before a costly run

One that would be expensive to repeat: hours of a card, money or quota, an expert's or the user's time.

- **The base first.** The data version, the target's definition and the tool it goes through are settled before the full run, since work on a base that later falls is overturned with it. While one of them is open, say so, also when the user asks for the full run.
- **What will count is written before the result exists,** in the README: when it is done and what would show it false; the control and the simple references; what separates "helps" from "a tie". When exploring, what would send you on with the idea and what would park it is enough.
- **A fresh subagent reads the chain once,** for a confirming run or a large batch, against that README: prompts or configs, the flow, the scoring. What it finds is what the author no longer sees: a record naming the wrong prompt, a metric computed only over the cases that had a label.

## Looking

**The outputs are looked at to understand them,** before the numbers and before the next change. Tuning parameters does not repair a wrong understanding: the same mistake comes back on the next case. When you cannot say why the last result came out as it did, that is the next thing to find out.

- **Before a step runs over everything,** look at what it does on the way: crops, seeds, masks, contact sheets.
- **The diagnosis is yours,** from the images, and not a list of failure types for the user to point at. Where their eye and the numbers disagree, check the evaluation first (inputs, reference, alignment), and say what you see, also when it does not support them.
- **Failures are grouped before they are fixed.** A kind that recurs is repaired in the general flow; the few left over, which share no cause, get parameters of their own in the config.

## With an expert's reference

**An expert's statement outranks your own reading.** Where the two disagree, the first hypothesis is that your definition is wrong. A remark written off as "does not hold on this data" can cost months of methods validated against a wrong definition, and blind tests do not guard against that.

- **Before a method is built on a domain definition** (where a boundary lies, what counts as a finding), align to a few examples from the expert, and keep part of their annotations unseen as the blind test.
- **When their input surprises you,** check your own conversion and annotation first, then whether it fits what the field knows, then accept it.
- **Their time is the scarcest resource.** A question goes to the data, the guidelines and the literature first, and to them last, as three or four prepared cases. No second round of annotation where the first can be used. What only they can settle reaches them early, since tuning around it does not answer it.

## What a result may claim

A conclusion says what was checked, and stops there.

- **"This helps" rests on a control,** the same run with only that ingredient removed, beside a few simple references (the released weights, the input unchanged). A result better than expected, or two methods that come out identical, is reported as unexplained until a mechanical cause was looked for.
- **A difference smaller than the run-to-run spread is a tie.** The spread is measured over seeds or repeats before a verdict is reported; a verdict from one run may rest on the luckiest one. Asked before that, give the number, how many runs it rests on, and that it is open.
- **A baseline is a method we ran:** public training code, retrained on our data under our protocol. A number from a paper is not a row of the comparison, and a method found in a survey is tried on our data before it is called better or ruled out.
- **Candidates are compared along one path,** the same cases, display, scale and scoring. Any other difference between the arms goes into the README when it is found.
- **The task the user stated decides.** A stand-in measure may guide the search; it does not pick the winner.
- **Data in two roles is a leak until checked:** cases that trained a model, stood in a prompt, chose the target or picked the version do not also score the result.
- **A negative names what was tested** and on which dimension it failed. A cheap stand-in that fails is inconclusive.
- **What was added after seeing results is labelled post hoc** and kept apart from what was fixed before.
- **Picked cases show how, not how often;** small samples get counts, not percentages. What was not run, or not looked at, is said.

## When something turns out wrong

- **An incident is repaired in place:** the affected cases are marked and the README says, dated, what happened. Results from before a repair that changes what the units see are not put into one comparison with those from after it. A change that is not a repair (a setting, a limit) waits for the next run.
- **A defect found later is measured first.** List each conclusion it touches, which stand and which change, and do what needs no rerun; often no experiment is lost. A rerun on a free card of the project's servers is yours to start; one that costs money, much quota, a card lent for something else or the expert's time is the user's decision (in an unattended run, yours within the round's resources). What never held is corrected wherever it was written (the records reference, *Keeping records true*).
- **A flaw in a shared step reopens every verdict that passed through it,** the negative ones first: what a faulty rendering hid is rendered and looked at again.

## Environment and upstream code

- **Each experiment owns its environment,** fixed once it has run; a new one costs seconds from uv's cache. For GPU software every version is pinned in the first install, the CUDA build by name, one build per environment. An environment is rebuilt where it is needed, never moved or copied, since it holds absolute paths.
- **Upstream code has two copies.** `repos/<repo>/` is the reference, a full clone kept current with `git pull`; nothing runs there, and nothing is added but the pretrained weights below. An experiment clones its own straight into its directory (`git clone ../../repos/<repo> <repo>`), checks out the commit it needs, names it in the README, and commits its changes in the copy's own git; so may a subagent, since the block's rule on git is about the project's own history.
- **Weights stay with the code that uses them:** pretrained ones where their repository expects them, reached from an experiment's copy by a hard link; trained ones in their experiment.
