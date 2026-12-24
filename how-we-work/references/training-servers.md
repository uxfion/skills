---
name: training-servers
description: "Running on a training server: choosing where to run, reaching the host, where things go on it, GPUs, launching, watching, and fetching back, checking and cleaning. It has no project file of its own: what a project adds stands in its `docs/conventions/experiments.md`, and the facts of its servers in its `docs/servers.md`."
trigger: "Connecting to a training server, sending anything to one, running on one, fetching from one or cleaning one"
---

# On a training server

Which servers are the project's, their storage roots and hardware are in its `docs/servers.md` (a new one is copied from `~/.agents/skills/how-we-work/assets/servers.md`). The servers are shared, and their disks are cleared from time to time: a server is a place to compute, and the project on the local machine is the one home.

## Where to run

By the time to the result, set-up and transfer included: a job goes to a server when that brings the result sooner, and only what the server speeds up is moved. A job of some three hours is where moving begins to pay. Where the throughput is unknown, time a few steps first. The small run before the full one is on the server too where the local machine cannot run it.

## Reaching the host

- **By the SSH alias and nothing else.** Logins change, aliases stay; a command that needs the name reads it at that moment (`ssh <alias> id -un`), and no document or script holds it.
- **A failed check is not yet a fact about the host or the service.** Try three times before "it is down" is reported.

## Where things go on it

- **`<storage-root>/<project>/`,** one directory per experiment line beside what its runs share, and nothing in the login's home or in system paths. A host with no storage root on record: ask before creating anything. Where the root is in RAM (`/dev/shm/.tmp`), read *A root in RAM* in the vllm-serve skill's `references/shared-machines.md` before a dataset or a run with large outputs goes there: it says how much memory stays free.
- **The caches that are there, and the tools' defaults.** Where the root has an `env.sh`, source it in each command (`ssh <alias> '. <storage-root>/env.sh && …'`, since a non-interactive ssh loads no profile): it points uv, Hugging Face and the compile caches at one place that all the user's projects share. No project makes a cache of its own, on the local machine either, and a tool's variable is set only for a real special case.
- **Nothing on it carries the user's identity:** paths, file contents and the git author, so no `.git/` goes there, an upstream copy's included, and nothing the run does not need. After each transfer, search the names and the contents of what was sent for the user's name, logins and email address, and read the output to its last line.
- **Tools go in user space** under the storage root, by their own installer (uv: `curl -LsSf https://astral.sh/uv/install.sh | sh`), and environments are built in place; that needs no yes. Nothing that needs sudo is installed. A step that does need root is the user's: write the exact commands, they run them, you verify the result.

## GPUs

- **Read `nvidia-smi` with the process owners before every start.** Take idle cards, sampled a few times a minute apart, since a card between two runs of its owner's job looks idle. In choosing a card, other people's jobs come first, and so do the user's from other projects; leave every process that is not this project's, and stop what its earlier sessions left behind. Starting on a busy card is the user's call for that run.
- **Where someone's job lands on the card you are using,** move yours to a free card at its next checkpoint. Where none is free, stay and run on.
- **On a borrowed server its owner comes first,** and the line above does not hold. Watch for the person, not only the card: a login or a shell of theirs is the sign. Look at what they are doing; where they are about to use the card, free it at once with the checkpoint kept, and tell the user. Come back when nobody needs it. `docs/servers.md` says which servers are borrowed, which cards and hours are ours, and when they go back.
- **A job that stopped is restarted once its stop is understood.** A fault of its own is repaired. A kill by someone else may be a mistake the first time, and the job is resumed once; killed a second time, they need the card: give it up and go on elsewhere. Every kill goes into the run record: when, which card, what was lost.
- Where several agents of the project start jobs, the main agent assigns the cards. One queue feeds them all: a run, or a model service, goes to whichever card is free, and is not tied to the card it was first written for.

## Launching

Training on a free card of the project's servers is yours to start: say what runs, where and for how long.

- **It outlives the session:** detached, its log in a file, its driver and queue in the project or under the storage root, the commands in the experiment's README. The driver does what follows without judgement (fetch, sample, score) and leaves a marker for each step that ended or failed.
- **A queue gets past a failed step.** The step leaves its marker and the end of its log, what depends on it is held back, and the rest goes on. A step that was skipped is not marked as done. A stop rule covers what would fail for all alike (for example: two of the first ten units).
- **The launch ends when the first steps look right:** the first batch written, the loss finite, the card well used. Where a slow loader or a small batch leaves it half idle, raising its use is yours to do then, and not to be found out in the morning.

## Watching

By `~/.agents/skills/how-we-work/scripts/watch.py` (`-h` has the spec, the events and the flow), while the foreground stays on the main line. An output the plan names for a look is an event too, since only a look catches a run that drifts while it still advances.

**The cards are watched too,** by a `gpus` item that names every one the project may use now, those without a job included: every marker can read "finished" while a card is empty all night. An empty one gets the next run of the queue.

While the job runs, a message to the user carries a line of its state: what runs, how far it is, when it should finish.

## Fetching back, checking, cleaning

**What would cost a rerun to lose comes back while the job runs:** checkpoints, weights and logs, by the driver, with incremental `rsync`, at each checkpoint or every half hour or so. When the job ends, in this order:

1. **Fetch** the code changes, configs, logs, outputs and weights into the experiment's directory, or the place on the storage server that the project's file names. What can be downloaded or rebuilt stays behind.
2. **Check** it here: the weights' checksums against the remote, and a local run that shows the result works. A matching size or an exit code of 0 is not the check.
3. **Clean** the server only after that: what this run put there and nothing else. What other runs of the project still use stays until the last of them is checked. A project in development may say in its own file that it keeps data, weights and environments there; fetching and checking happen all the same.

Done when the local check has passed, `docs/servers.md` shows what is still on the host, and the run's record has its final status.
