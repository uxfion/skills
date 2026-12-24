---
name: subagents
description: "Sending a subagent (worker): how many at once, on which model, what the brief has to name, where a long job is handed back; and the debate subagent, which argues a choice or a key decision, or checks an important piece of work. The project's file holds the project's own limits: a lower cap, a runner its work must go through."
trigger: "Sending a subagent (worker); calling a debate subagent, over a real trade-off, before a key decision goes to the user, or on an important piece of finished work"
---

# Subagents

- **At most 8 at once,** subagents and workers together. Browser work and small checks of text or files run on a cheap model; looking at a result, or judging how well something works, does not.
- **The brief says what done looks like,** names the references, convention files and rules the work follows and where it may write (its working files, a worker's written brief included, go in the task's `scratch/`: the layout reference), and asks for the problems met outside the task to be reported, not fixed. When the subagent returns, `git status` shows what it wrote elsewhere. A worker gets a section in `docs/sessions.md` when it is sent, deleted once its work is accepted.
- **What a subagent does not see.** Explore and Plan start without `AGENTS.md`, so what they have to keep to stands in the brief. A worktree starts by default (`worktree.baseRef`) from the remote's default branch, without what is unpushed or uncommitted here.
- **No subagent waits on a long job,** which is anything of more than a few minutes: training, sampling, a check on the CPU, a download. One sent to launch it ends once the job runs detached, its first steps look right and `~/.agents/skills/how-we-work/scripts/watch.py items` answers for its spec. It hands back the spec's path, and you run `watch.py wait` on it as a background command. Its brief says this, since a brief is all it sees.
- **When one returns, look for processes it left running** and stop them. A loop that waits for a process by its name finds itself and never ends, and the harness goes on showing the subagent as waiting; a wait names a pid or a marker file. When the user says that one hangs, look at the processes, not only at the list of agents.

## The debate subagent

It argues with you from fresh eyes: over the choices along the way, before a key decision is taken to the user, and when an important piece of work is done. What has one sensible answer, or can be changed in a minute, needs none. What the two of you can settle from the project's goal and the directions already set does not go to the user as a question: decide it and tell them.

- It gets the question and the paths of all that bears on it, and forms its own view before it sees yours.
- **It looks at the question from different angles,** for a better solution or one nearer the root. Which angles is its own judgement, since every question differs.
- It gives an opinion and edits nothing. It reports everything it found, inside the question or not, ranked: the biggest problem first, with the cause under it and the evidence. You check what it says and decide, from how things stand, what to act on.
- It has 15 minutes a round: its brief says so, and you remind it when they are up. No other subagent has a time limit.
- Argue back and forth with the same one. Finished work, and the question whether something is still needed, go to a fresh one.
