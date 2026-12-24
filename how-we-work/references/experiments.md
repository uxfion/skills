---
name: experiments
description: "Choosing, running and reading experiments: a run a conclusion rests on, upstream code, environments, and what follows a run (an incident, a defect found later, the next run). The project's file holds what its experiments need: its Python and framework build, its data and held-out cases, its checks and approvals before a run, its expert references, the facts of its machines that bite when forgotten. How a result is shown to someone belongs to `reports`; what the method or the product itself must be belongs to the project's rules file."
trigger: "Working on an experiment, a look at its code, data, runs or results included; saying what a result shows; using upstream code or building an environment. An experiment is any run a conclusion will rest on: training, a processing or evaluation batch, model calls that rate outputs or are themselves the conditions compared"
---

# Experiments

The user decides from results: they come back, look at what has run, and pick. So what is worth trying runs before they ask for it, and no card stands empty while something in the queue could use it. A worry that something will not work is a line in the README, not a reason to hold it back: start it, and judge once it has run a while.

An experiment's README gives an agent who was not there the picture quickly: what was done, what came out, what it means. For a small trial a line or two is enough.

Contents: what runs · one line, one directory · before a costly run · looking · an expert's reference · what a result may claim · when something turns out wrong · environment and upstream code.

## What runs

- **Order by worth.** Our own ideas, what the last meeting asked for and what the paper cannot do without come first; lesser runs come after them, and repeats last while the method still changes. A free card takes the highest in the queue that can run on it now: what waits for an answer or for another run is passed over, not waited for.
- **The next run is ready while this one runs,** its line in the README, its config and its check included, so that no card waits for paperwork. How runs are queued, launched and watched, on this machine too, is in the training-servers reference (*Launching*, *Watching*).
- **Routes that differ in kind run side by side,** so that the user only has to pick.
- **A small trial first, then the full run.** The trial shows whether the chain works and whether there is a sign of an effect. Where it looks poor, find the cause (a bug, too little training or data, a wrong setting), mend it and go on. An idea that matters, our own above all, is not dropped on a poor trial: it is run at full length, however long that takes on the project's cards. A lesser one may be parked, with the reason.
- **Who chooses.** The choices along the way (which route goes on, what is parked, what runs next) you settle with a debate subagent that looks at them from different sides (the subagents reference), from the images and the numbers together, and tell the user in a line. The cards run on while you argue, and a mere setting needs no debate. For the large ones (which idea becomes a contribution, which base model) you lay the candidates' results side by side and the user picks; while they are away, go on with the one you judge best and keep the others' results.
- **A run that ends is half the work.** Look, write the verdict and what explains it, search the literature where the result raises a question, and bring `docs/exploration-tree.md` up to date, the line's node and the 现在 at its top.
- **After a batch, stop and think before the next is chosen.** Hold the results against `docs/goal.md`: what brought it nearer, what was work for nothing, what the weakest link is now, and whether the trouble lies deeper than what the runs vary. Runs already planned that the thinking needs go on meanwhile. Then choose again across all open directions, with the reason in the tree's 选择记录.
- **What has run, what runs and what comes next, in order, is seen in one place:** the exploration tree and its queue (a missing record file is copied from the skill's `assets/`). An idea of the user's goes in the day it comes; look into it, and give it its place once it proves worth trying.
- **A contribution answers a difficulty that this task and its neighbours really have.** Look for it from both sides: the difficulty, and what the mainstream elsewhere now does (other fields, large models), taken over and fitted to our problem. Earlier decisions of the project do not limit the search.
- **Where a method works on some cases or steps and fails on others, go on with what works** and park the rest, with what would reopen it. When a whole line has stopped paying, say so first, with the numbers and what the main line still lacks: closing a direction is the user's decision, parking a part is yours.
- **Results for a page or a meeting:** read the reports reference before the runs start, since which cases are saved, the random and the failed ones among them, is settled then.

## One line of work, one directory

`experiments/<YYYYMMDD>-<topic>/`: the day it starts, then its gist or main change, so that the folder list reads as a history. Pausing, resuming, repairing, repeating and a cheaper trial all stay in it, since a smaller copy or a "-clean" copy splits one line over places nobody can compare later; saving cost means letting the running units finish and holding the rest back. Ideas tried against each other on one question are runs of one line; a new version of the method is a new line.

| In it | What | In git |
|---|---|---|
| `README.md` | the experiment at a glance, for an agent that was not there: English, the user's words in Chinese. Copied from `~/.agents/skills/how-we-work/assets/experiment.md` when the line starts, and kept to how things now stand | yes |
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

- **The base first.** The data has been looked at and is right before anything is trained on it, and the target's definition and the tool the run goes through are settled, since work on a base that later falls is overturned with it. A fault that would overturn the result holds back what rests on it, and is said, also when the user asks for the full run. Anything less is marked at the top of the README, and the run starts.
- **What you want to see is in the README before the run,** with the control and the simple references it is set against. A line is enough while exploring; a confirming run also says what counts as better, what as a tie, and what would show it false.
- **A fresh subagent reads the chain before a large batch,** while the small trial runs: prompts or configs, the flow, the scoring. What it finds is what the author no longer sees: a record naming the wrong prompt, a metric computed only over the cases that had a label.

## Looking

**The outputs are looked at to understand them,** before the numbers and before the next change. Tuning parameters does not repair a wrong understanding: the same mistake comes back on the next case. When you cannot say why the last result came out as it did (what was drawn wrong, what had been defined, which rule of the domain was missed), find that out before changing the same thing again; the other routes run on meanwhile.

- **Before a step runs over everything,** look at what it does on the way: crops, seeds, masks, contact sheets.
- **The diagnosis is yours,** from the images, and not a list of failure types for the user to point at. Where their eye and the numbers disagree, check the evaluation first (inputs, reference, alignment), and say what you see, also when it does not support them.
- **Failures are grouped before they are fixed.** A kind that recurs is repaired in the general flow; the few left over, which share no cause, are located by eye and get parameters of their own in the config.

## With an expert's reference

**An expert's statement outranks your own reading.** Where the two disagree, the first hypothesis is that your definition is wrong. A remark written off as "does not hold on this data" can cost months of methods validated against a wrong definition, and blind tests do not guard against that.

- **Before a method is built on a domain definition** (where a boundary lies, what counts as a finding), align to a few examples from the expert, and keep part of their annotations unseen as the blind test.
- **When their input surprises you,** check your own conversion and annotation first, then whether it fits what the field knows, then accept it.
- **Their time is the scarcest resource.** A question goes to the data, the guidelines and the literature first, and to them last, as three or four prepared cases. No second round of annotation where the first can be used. What only they can settle reaches them early, since tuning around it does not answer it.

## What a result may claim

These rules are about what is said of a result, not about what may run.

While exploring, a result is told as a direction, with the runs and cases behind it, a meeting's page included. A conclusion that the paper or the next stage of the project will rest on is confirmed first: the method stands still, the control has run, and where the scores are close enough for chance to decide, the runs are repeated with other seeds. Where more runs cannot be had, the conclusion says how many it rests on.

- **"This helps" rests on a control,** the same run with only that ingredient removed, beside a few simple references (the released weights, the input unchanged). A result better than expected, or two methods that come out identical, is reported as unexplained until a mechanical cause was looked for.
- **Two close scores from one run each are told as close,** not as a win.
- **A baseline is a method we ran:** public training code, retrained on our data under our protocol. A number from a paper is not a row of the comparison, and a method found in a survey is tried on our data before it is called better or ruled out.
- **Candidates are compared along one path,** the same cases, display, scale and scoring. Any other difference between the arms goes into the README when it is found.
- **The task the user stated decides.** A stand-in measure may guide the search; it does not pick the winner.
- **What entered the training set or a prompt does not test the method.** Every other case may, those looked at or scored during development included; they need no separate treatment. For the paper's main table, where cases that were never used are at hand, run them as well; it is no condition.
- **A negative names what was tested,** how far it was run and on which dimension it failed. A trial or a cheap stand-in that fails is inconclusive.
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
