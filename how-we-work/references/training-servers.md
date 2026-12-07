---
name: training-servers
description: "Running on a training server: choosing where to run, reaching the host, where things go on it, installing, GPUs, launching, watching, and fetching back, checking and cleaning; the form of the project's `docs/servers.md`. It has no project file of its own: what a project adds stands in its `docs/conventions/experiments.md`, and the facts of its servers in its `docs/servers.md`."
trigger: "Connecting to a training server, sending anything to one, running on one, fetching from one or cleaning one"
---

# On a training server

The part of the experiments reference that applies when a run leaves the local machine; the rest of that reference holds on a server as it does locally.

Which servers are the project's, their aliases, storage roots and hardware are project facts and live in the project's `docs/servers.md` (form at the end of this document). What holds on all of them:

**Choosing where to run.** Judge by the time to the result, counting set-up and transfer: a job goes to a server when that brings the result sooner, and only what the server speeds up is moved. A job of three hours or more is the scale at which moving pays, as an example and not a threshold. When throughput is unknown, time a few representative steps first. Prove the job on a small run before the full one; where the local machine cannot run it, the small run is on the server too.

**Reaching the host.**

- Connect by the SSH alias and nothing else. The alias carries the login, and logins change while aliases stay. Keep user names out of documents and scripts; when a command needs the name, read it at that moment (`ssh <alias> id -un`).
- A failed check of a host or a service is not yet a fact about it: it is retried (three tries at most, as the common block says) before "the host is down" is reported. One short timeout does not make a host offline.

**Where things go on the host.**

- Each host has one storage root that is the home of all the user's projects there; a project keeps its files in `<storage-root>/<project>/`, one directory per experiment line under it (`<storage-root>/<project>/<the experiment's directory name>/`) beside what its runs share (the data, an environment several runs use), and nothing in the login's home or in system paths. A host with no storage root on record: ask before creating anything. The root may be in RAM (`/dev/shm/.tmp`): the vllm-serve skill's reference on shared machines (*A root in RAM*) says when, and its memory estimate is made again before a large dataset goes there or a run with large outputs starts.
- **Use the caches that are there; create none** (the common block's guardrail). The storage root's environment (where it has an `env.sh`, source it before each command, `ssh <alias> '. <storage-root>/env.sh && …'`, since a non-interactive ssh loads no shell profile) points uv, Hugging Face and the compile caches at one shared place, so every project downloads once. How such a root is set up is in the vllm-serve skill's reference on shared machines. A cache directory made inside one project is the mistake: the caches are shared by all the user's projects on a machine, and the default uv cache is the faster for it. The same holds on the local machine.
- Keep the tools' defaults and set a variable only for a real special case. A changed default is one more thing to rule out when something breaks.
- Nothing on a shared server carries the user's identity. That covers paths and file contents and the git author, so no `.git/` directory is sent (the project's, or that of an upstream copy) and nothing is sent that the run does not need; after each transfer, search what was sent, file names and file contents, for the user's identifiers (their name, their login names, their email address), and read the search's output to its last line.
- **Installing.** The common block's guardrail on installs leaves the training server to this document. The rule here: a tool the work needs is installed in user space under the storage root, with the tool's own installer (uv from its install script, `curl -LsSf https://astral.sh/uv/install.sh | sh`), and environments are built in place there: this is part of running on the server and needs no yes. A system package, or anything that needs sudo, is never installed on a server. A step that does need root (the ownership of a directory after a login change, for example) is the user's to run: write the exact commands, they run them in their own root terminal, and you verify the result.

**GPUs.** Read `nvidia-smi` (with the process owners) before every start. Other people's jobs come first, and so do the user's jobs from other projects: take idle GPUs and leave every process you did not start. A GPU between two runs of its owner's job looks idle for a moment, so sample it a few times a minute apart. Sharing a busy GPU is the user's call for that run, and they may withdraw it. A job that stopped is restarted once its stop is understood. A fault of its own is repaired and the job resumes. A kill by someone else may be a mistake the first time, and the job is resumed once; killed a second time, they need the card: give it up, and go on with another card or wait. Record every kill in the run record (when, which card, what was lost). Where several agents of the project start jobs, the main agent assigns the cards.

**Launching.** Say what runs, where and for how long, as the common block asks. Start it detached, so that it outlives the session, with its log in a file. What the run needs to keep going (a driver script, a queue file) lives in the project or under the storage root (the common block's guardrail on files a later step needs): a session restart clears the session's own directory, the driver of a running campaign with it. Write the set-up down as it happens (the exact commands, the lock file, the GPU, where outputs go), in the experiment's README or run record, so that the run can be started again from the notes. A batch that will run with nobody watching confirms that what it depends on really answers before it dispatches, and carries a written stop rule (for example: stop everything when two of the first ten units fail).

**Watching.** A long job is watched by a script, and the foreground stays on the main line. The script runs detached like the job and lives with it (*Launching*): it does what follows the job without judgement (fetching, sampling, scoring with fixed scripts) and records each event, and a route back delivers the event to the main agent's session. An event is anything that changes what the user or the main agent would do (the job ended or died, the loss is NaN, nothing has advanced for a stretch, the disk is filling, someone else's job has taken the card), and each output the plan names for a look (a snapshot or a curve at a named step), since only a look catches a run that drifts while it still advances. An agent looks only when an event reaches it. The route back holds no other agent's session open (a wait in a subagent's session keeps that subagent alive), and it is seen to deliver one test event before it is relied on. A problem is raised as the common block says of an anomaly in a run: at once, with a proposed handling.

**Fetching back, checking, cleaning.** While the job runs, what would cost a rerun to lose (checkpoints, trained weights, logs) is pulled back into the experiment's directory by the script that watches the job, with incremental `rsync`, at each checkpoint or on a schedule (every half hour, say): a server that goes down takes with it whatever was not pulled. When the job ends, in this order:

1. **Fetch** everything needed back to the local machine, all of it: code changes, configs, logs, outputs, weights, into the experiment's directory in the project. The server is shared and its disks are cleared from time to time; and the project is the one home, with no derived copies or forks kept elsewhere.
2. **Check** it locally: checksums of the weights against the remote, and a local run that shows the result works (an inference, an evaluation step). A matching size or an exit code of 0 is not the check.
3. **Clean** the server, as a separate step after the check: only once everything is local and a local inference works. Remove what this run put there (its own directory under the project's, its processes) and nothing else. What other runs of the project still use (the data, a shared environment, another run's directory) stays until the last of them is fetched and checked; `<storage-root>/<project>/` itself goes only when no row of `docs/servers.md` names anything in it. A project still in development may say in its own file that it keeps data, weights and environments on the server for the coming experiments; fetching and checking happen all the same, since the local copy is the real one.

Done when the local check has passed, the project's `docs/servers.md` shows what is still on the host (or the row is gone), and the experiment's run record has its final status.

**The project's `docs/servers.md`**, in this form:

```markdown
## Hosts

| Alias | Storage root | Hardware | Network and tools | Notes |
|---|---|---|---|---|
| `<alias>` | `<storage-root>` (user, <date>: 「<原话>」) | <GPUs, memory, cores> | <what is reachable and how fast, which tools are installed> (<date>) | <who else uses it, which GPUs are usually busy, free disk> (<date>) |

## What lives on the hosts

| Host | Directory | What it is |
|---|---|---|
| `<alias>` | `<storage-root>/<project>/20261015-seg-finetune/` | run 20261016-2140: code, env, outputs (until fetched and checked) |
```

A row is added to the second table when a run or a deployment first creates something on a host, and removed when it has been fetched, checked and deleted. Entries about a host's state (free disk, speeds, which GPUs are usually busy) carry their date.
