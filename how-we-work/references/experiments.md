---
name: experiments
description: "Planning, running and reading experiments: a run a conclusion rests on, upstream code, environments, the training servers, and what follows a run (an incident, a defect found later, the next run). The project's file holds what its experiments need: its Python and framework build, its data and held-out cases, its checks and approvals before a run, its expert references, the facts of its machines that bite when forgotten. How a result is shown to someone belongs to `reports`; what the method or the product itself must be belongs to the project's rules file."
trigger: "for any work on an experiment, a look at its code, data, runs or results included; before planning one or changing its code, data or settings; before a run whose result a conclusion will rest on (training, a processing or evaluation batch, model calls that rate outputs or are themselves the conditions compared); before saying what a result shows; and before using upstream code, building an environment or touching a training server."
---

# Experiments

Three sections apply only in their case: *With an expert's reference*, *Validating a heuristic*, *On a training server*. Every experiment needs the rest.

## What an experiment leaves behind

Three come after you: the user, who decides from the result; a later session, which continues the work without your memory; and a supervisor, collaborator or reviewer, who asks how a number was obtained. An experiment is finished when each of them gets what they need from the files alone:

- **Trace**: what ran, from which code, on which data, under which condition.
- **Trust**: the outputs were looked at and understood, the result was compared with something, and the claim covers only what was checked.
- **Continue**: where it stopped, and the one command that resumes it.

## One line of work, one directory

An experiment line lives in `experiments/<YYYYMMDD>-<topic>/`, named when it starts: the date, then the gist of the line or of its main change, so that the folder list reads as a history. Pausing, resuming, repairing and repeating all happen in that directory. A smaller copy made to save cost, a "-clean" copy made after a fix, or a directory per draft splits one line over places that nobody can compare later. Saving cost means letting the running units finish and holding the rest back until cost allows, in the same experiment.

A new version of the method is a new line and gets a new directory. A repeat of the same condition is a new run in the same directory (*Run records*).

Inside it:

- `README.md`: written when the line starts, completed the day it finishes (form below).
- Its own environment (`pyproject.toml`, `uv.lock`) and, where it uses upstream code, its own copy of that code (next section).
- `runs/`: one record per run, in git (*Run records*).
- `outputs/`: everything the runs produce, one folder per run. Weights the experiment trained stay here too.
- `preview/`, where the line has process products for the user to look at (*Looking*).

Git holds the experiment's own code, the README, configs, lock files, run records, metrics and small manifests. Bulk outputs, weights and the experiment's copy of upstream code stay out of the project's git. Whether previews and other things rendered from patients may be versioned is decided by the common block's guardrail on patient data and the project's own text.

**The day a line finishes**, write the conclusion and the reflection back into its README and append one entry to `docs/experiment-log.md` (Hypothesis · Set-up · Result · Conclusion · Next), naming the directory; bring the line's node in `docs/exploration-tree.md` to its present state (or the place where the project tracks its directions). The log takes one entry per finished line; its heading format is in the records reference of this skill. What is learned later that limits or qualifies an entry is appended under it as a dated caveat. A statement in a README or in the log that turns out never to have held is a different case: the records reference (*Keeping records true*) says how it is corrected.

**The experiment's README** gives an agent that was not there the whole of the experiment in one read: what was asked, what ran and how to run it, what came out and what it shows. The user gets it through that agent's account, so the file is in English, their words quoted in Chinese. An example:

```markdown
# 20261015-seg-finetune

**Purpose.** The user, 2026-10-15: 「<用户提出这条线时的原话>」. The question: does fine-tuning <upstream model> on our data segment better than its released weights?

**Conditions.**
- Upstream code: the copy in this directory, `<upstream repo>/`, at commit `3f2a9c1`; our changes are committed in the copy's own git.
- Data: `<dataset>/v2`, 41 cases for training, 9 held out (no held-out case took part in any tuning).
- Environment: this directory's `pyproject.toml` and `uv.lock`.
- Parameters: `configs/finetune.yaml`.

**Running.** From this directory, on `<alias>`.
- Train: `uv run train.py --config configs/finetune.yaml --seed <seed>`; run again after a stop, it carries on from the last checkpoint.
- Evaluate: `uv run eval.py --run <run>` writes the metrics and the overlays into `outputs/<run>/`.
- Each run's record and status: `runs/`.

**Settled before the run.**
- Done when: the overlays of all 9 held-out cases have been looked at, case by case; metrics are reported only for the cases looked at.
- Control: the same training set-up without the pretrained weights (does pretraining help). Simple reference: the released weights, inference only.
- Criterion: <n> random seeds per arm; a gain over the control counts where it exceeds the spread between seeds; otherwise the result is written as a tie.

**Deviations.** 2026-10-16: batch size 8 to 4 (out of GPU memory); the control was changed the same way.

**Other differences between the arms.** The control ran on another card (same model).

**Incidents.** 2026-10-17: seed 2 stopped at its third checkpoint (server reboot) and was resumed with the same command, as the same run; `runs/20261016-2140.json` records under `interruptions` the time, the cause and the checkpoint it resumed from. No result comes from the interrupted stretch.

**Conclusion.** (written the day the line finishes) What the result is by the criterion set beforehand; what held; what was looked at, and what was only generated.

**Reflection.** Which earlier judgement this corrected; why the plan changed; what the weakest link is now.
```

The example is a reference: an experiment takes the headings that fit it, and adds one for whatever else an agent new to it needs in order to work on it. A heading that fits and has nothing to report says `none`. A known defect in the data goes in one marked line at the very top: what it is, what it affects, whether both arms are affected alike.

## Environment and upstream code

**Each experiment owns its environment.** Its directory has its own `pyproject.toml` and `uv.lock`, fixed once it has run; a small script carries its dependencies in a PEP 723 header. A new uv environment is built from the cache in seconds, so separate environments cost little and nothing shared can shift under a finished experiment. For GPU software, pin every version in the first install (the framework, its CUDA build named explicitly, the packages that build needs), keep one CUDA build per environment, and change versions by building a fresh environment. An environment is rebuilt where it is needed, never moved or copied: it holds absolute paths.

**Upstream code has two copies with two jobs.**

- `repos/<repo>/` is the reference copy: a full default clone, kept current with `git pull`, read-only as code: nothing runs there and no tracked file changes there. The pretrained weights its code expects are the one thing added to it (below). It is not pinned to a commit: when upstream moves, pull. The project's README registers each repository: source, what it is for, where its weights come from.
- An experiment that uses the code clones its own copy straight into its directory, with no `upstream/` level between (`git clone ../../repos/<repo> <repo>`), checks out the commit it needs and names that commit in its README. This copy is the experiment's: change it as needed, commit the changes in the copy's own git, and leave it alone once the experiment is finished. The copy has its own git and stays out of the project's.

**Weights stay with the code that uses them.** Pretrained weights sit where their repository expects them (`checkpoints/` or the like), and an experiment's copy of the code reaches them without a second copy on disk (a hard link does it); weights an experiment trained stay in that experiment's directory.

## Run records

Every run writes `runs/<YYYYMMDD-HHMM>.json`, committed. It holds checksums and settings, never data. An example:

```json
{
  "run": "20261016-2140",
  "status": "done",
  "started": "2026-10-16T21:40:12+08:00",
  "ended": "2026-10-17T03:05:48+08:00",
  "interruptions": [{"at": "2026-10-17T00:52:30+08:00", "why": "host restart", "resumed_from": "checkpoint 3"}],
  "command": "uv run train.py --config configs/finetune.yaml --seed 2",
  "repo_commit": "8c41d07",
  "repo_dirty": false,
  "upstream": {"<repo>": "3f2a9c1"},
  "config": "configs/finetune.yaml",
  "config_sha256": "<sha256>",
  "data": [{"path": "<dataset>/v2/train.manifest", "sha256": "<sha256>"}],
  "host": "<alias>",
  "gpu": "<model>, index 1",
  "not_done": {"mm_calibrated": false, "external_test": false},
  "outputs": "outputs/20261016-2140/"
}
```

The field names are a starting set: a project whose scripts already write run records keeps its own names. What must hold whatever the names, and why:

- **The commit in the record is the code that ran.** Commit before a run whose result will be reported or compared, however small the change (stricter than the block's milestones: before such a run the edit does not wait for a later one); `repo_dirty` says when it was not so. A run without a record cannot be defended later: what it ran can only be written down as presumed.
- **Whatever can change under a comparison is recorded per run**: the upstream commit, the config, the data by checksum, the host and GPU, and for model-call experiments the model snapshot, the effort setting and the harness version (a harness can update itself in the middle of a campaign). Data paths are written relative to the data root, which moves.
- **`not_done` states what this run did not do**, in fields a report can read, so that a later report does not present the undone as done.
- **`status` is one of `running`, `done`, `failed`, `interrupted`.** Failed and interrupted runs are kept and marked. A run resumed from its own checkpoint is the same run: its record keeps its name and its `outputs/` folder, goes back to `running`, and lists each interruption (when, why, the checkpoint it resumed from). `interrupted` is the final status only of a run that nobody resumed. An infrastructure failure (the host went down, a time limit set too low) is `interrupted`, never a failure of the method.
- **A finished run is never overwritten.** Redoing or repeating it is a new run in the same experiment directory: a new record under `runs/` and a new folder under `outputs/`. A derived dataset that several experiments share sits in a versioned directory, and changed data is a new version.
- **The data records its own facts too.** A fact about the data is written by the processing step that has it in hand (for example the physical scale of an image, written by the step that extracts the image, while the header that states it is still open), to a fixed place that later steps read.

**Training is resumable**: the same command, run again after a stop at any moment, carries on from the last checkpoint as if it had not stopped. Before the first full run, stop once at the first checkpoint and confirm that it resumes. A batch script works the same way: run again, it skips what is finished and says what it skipped. Where a run is many independent units (one per case, one per model call), each unit leaves its own small record.

## Before a run

A **costly run** below is one that would be expensive to repeat: hours of a card, money or the usage quota, an expert's or the user's time.

- **The base first.** What a costly run stands on (the data version, the definition of the target, the tool or deployment it runs through) is settled before the run goes from its small trial to full scale, and when the user asks for the full run while one of these is open, say what is open before starting: work done on a base that later falls is overturned with it. The same holds layer by layer: the data is seen to be right before training, the target before the model, the metric before the figure drawn from it.
- **What will count is written before the result exists**, in the README (the example's *Settled before the run*): the done-when of the run, naming the observation that would show it false; the control and the simple references; the criterion that separates "helps" from "a tie". Committed before the run, the hash shows it predates the results. A step designed after seeing results is labelled as such (*What a result may claim*).
- **A small run before the full one** (the common block's guardrail), on real data: one unit end to end, then a few, then all, inside the same experiment directory. A configuration that has already run in that place needs no second small run.
- **The review before a costly run** (the common block: *Review before it counts*) reads the whole chain once more: prompts or configs, the flow, the scoring. What it is there to find is of this kind: a run record that names the wrong prompt hash, a metric computed only over the cases that had a label.

## Looking

Looking is for understanding. Tuning parameters does not repair a wrong understanding of the problem: the same mistake comes back on the next case. So before the next parameter is changed, write down why the last result came out as it did (what was drawn wrong, what had been defined, which rule of the domain was missed); when you cannot, that is the next thing to find out.

- **Look at the intermediates before a batch.** Before a step runs over everything, render its intermediate results (crop boxes, seed boxes, mask overlays, contact sheets) and look at them yourself.
- **The diagnosis is yours.** When outputs look wrong, work out from the images what is wrong and act. A list of failure types for the user to point at hands back a job they gave you. When the user's eye and the numbers disagree, check the evaluation itself first (inputs, reference, alignment), and say what you see, including when it does not support them.
- **Failures are grouped before they are fixed.** With a small sample, look at the failures first and group them: a kind that recurs is repaired in the general flow; the cases left over, which share no cause, are located by eye and get per-case parameters written into the config, and the general flow stays as it is.
- **Process products go where the user can see them** while the work is still moving: the experiment's `preview/` folder (numbered step folders, input beside result, a short README saying what each step shows), so that they can steer early and correct a wrong turn in time.

## With an expert's reference

**An expert's statement outranks your own reading.** When what an expert said or drew disagrees with what you see in the data, the first hypothesis is that your definition is wrong. An expert's remark written off as "does not hold on this data" can leave months of methods built and validated against a wrong definition. Fixing criteria in advance and testing blind guard against tuning, and they do not guard against a wrong definition.

- **Before a method is built around a domain definition** (where a boundary lies, which structure is which, what counts as a finding), get a few examples from the expert and align to them; keep a part of the expert's annotations unseen as the blind test.
- **When expert input surprises you, or a result disagrees with it**, check in this order: your own conversion and annotation pipeline, then domain knowledge (does it fit what the field knows?), then accept it.
- **The expert's time is the scarcest resource.** A domain question goes first to your own knowledge and your reading of the data, then to guidelines and the literature, and to the expert last, as three or four prepared cases. A second round of annotation is not asked for where the first can be used. What only the expert or the data provider can settle is put on the list of questions for them early; tuning around such a question does not answer it. The form of the page of questions is in the reports reference of this skill.

How an expert's reference is read in one field (what to look at first, what explains where a line lies) is that project's own knowledge and lives in its convention file.

## What a result may claim

A conclusion says what was checked, and stops there.

- **"This ingredient helps" rests on a control**: a run with only that ingredient removed and everything else the same, beside a few simple references (examples: the trivial baseline, the input passed through unchanged, the order shuffled). Without the control, a gain that the loss alone produces is credited to the ingredient. The references also guard each metric: when a result is better than expected, or two methods come out identical, look for a mechanical cause before reporting it.
- **A difference smaller than the run-to-run spread is a tie.** A stochastic pipeline is not read from one run: measure the spread over seeds or repeats and write the tie rule beforehand (three per arm is a starting number, not a rule). A verdict read from a single run may rest on the most favourable one.
- **A baseline is a method we ran.** A method counts as a comparison baseline only when its training code is public and it has been retrained on our data under our protocol; a number copied from a paper is not a row of the comparison. A paper without code may still be read and cited (the literature reference).
- **Candidates are compared along one path**: the same cases, display, scale and scoring. Every difference between the arms other than the intended one is written down the moment it is found and carried into the README and the report.
- **Candidates are chosen by the user's statement of the task.** A proxy target you set yourself may guide a search; it does not decide between candidates.
- **One set of data in several roles is checked role by role**: choosing the target, selecting the model, scoring, and any "ground truth" made the same way as the training target.
- **A negative says what it negates.** Name what was tested and on which dimension it failed; one failed probe rules out that probe; a negative obtained with a cheap stand-in is "inconclusive". A blanket "fail" buries the findings inside it.
- **What was added after seeing results is labelled post hoc** and reported apart from what was fixed in advance; it does not revise earlier conclusions. A tie by the advance criterion is written as a tie.
- **Picked cases show how a method works, not how often.** With a small sample give counts, not percentages. Which cases are shown to the user is in the reports reference of this skill.
- **A check is named for what it checks**: "locally stable", not "registration passed".
- **A plan is not a result**: what has not run is not written as a finding, and where only part was looked at, the text says which part.
- **A method found in a survey is tried on our data** before it is recommended or dismissed.

## Validating a heuristic

A heuristic (a threshold, a scoring rule, an automatic QC, a selection rule) is known to work only on the cases it was shaped on, so it is validated on cases it never touched, by a grader who cannot tell what you hope for. One thing has a fixed order; the rest must hold however the work is arranged.

- **Frozen before any held-out result is seen.** This is the one order: the code, the thresholds and the severity definitions are committed first, so the hash predates the results.
- **Tested on data it was not shaped on.** A held-out set that has been looked at is spent, and the next validation needs new data; cases looked at while debugging are locked out of it.
- **Graded blind, with controls.** Known-good and known-bad items are hidden among the real ones; a grader that passes a known-bad item is not trusted on the rest. The graders' raw marks are reported beside your own summary of them.
- **Your own eyes on what a decision rests on**: the few items the decision turns on, and a sample of the items that passed.

While the heuristic is still being shaped on development data, each stage ends with the question whether a better approach exists.

All of this guards against tuning toward the answer you hope for. It does not show that the definition being tested is the right one (*With an expert's reference*).

## When something turns out wrong

- **An incident during a run is repaired in place**, in the same directory: mark the affected cases and results, and record it, dated, in the affected experiment's README (the example's *Incidents*).
- **In a comparison, every unit runs under one condition**: when a repair changes what the units see, results from before it and from after it are not put into one comparison. The earlier units are rerun from the repaired state, or kept apart and marked; a rerun that costs is the user's decision (next bullet). A change that is not a repair (a setting, a limit) waits for the next run and is noted for it.
- **A defect found later is first measured.** List each earlier conclusion it touches and say which stand and which change; do the analysis that needs no rerun before deciding on one; rerunning at cost is the user's decision. Measured this way, a defect often costs no experiment. A conclusion that the defect shows never held is then corrected wherever it was written, as the records reference of this skill says (*Keeping records true*).
- **A flaw in a shared step reopens the verdicts that passed through it** (the common block, *Look, understand, then trust*), the negative ones first: what was rejected because the faulty step showed it badly is checked and rendered again.

## From one run to the next

A run that ends is half the work. After each run: look at sampled outputs before the numbers, write the verdict and its reasoning, bring the line's node in `docs/exploration-tree.md` to its present state, then choose the next step across all open directions and add the choice to the tree's 选择记录. Where the result raises a question, search the literature before the next change.

- **One group of related parameters per round**, old and new on the same cases; with several changed at once nobody can say which one moved the result.
- **An untried sibling direction comes before a third refinement of the same branch.**
- **When part works and part fails, go on with what works and park the rest**, recording what would reopen it.
- **When a line has stopped paying, say so first**, with the numbers, propose closing it with a short summary, and say in the same message what the main line still lacks. Stopping a direction is the user's decision; parking a failing part is yours.

## On a training server

Before connecting to a training server, sending anything to one, running on one, fetching from one or cleaning one, read `~/.agents/skills/how-we-work/references/training-servers.md` whole, in a call of its own. It holds what holds on every server: choosing where to run, reaching the host, where things go on it, installing, GPUs, launching, watching, the order of fetching back, checking and cleaning, and the form of the project's `docs/servers.md`. What only this project needs on its servers stays in its `docs/conventions/experiments.md` and its `docs/servers.md`.
