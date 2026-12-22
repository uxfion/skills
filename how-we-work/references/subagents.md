---
name: subagents
description: "Sending a subagent (worker): how many at once, on which model, what the brief holds, what is checked when it returns. The project's file holds the project's own limits: a lower cap, a runner its work must go through."
trigger: "Sending a subagent (worker)"
---

# Subagents

- **How many, on which model.** At most 8 subagents (workers) in flight at once. Browser work and small checks of text or files run on a cheap model; looking at a result or judging how well something works stays on the default model.
- **The brief** gives the goal, the reasons behind it and the completion criteria, with steps only where their order or completeness matters; what is known and what was tried; the inputs by path, the reference and the project convention file this kind of work follows (and the project's rules file where the work designs or changes what the project builds), the product and the one folder it writes to, a done-when that can fail and names what it must look at, and what to report: exceptions only, and if it cannot finish, what it tried, what it established and what is still needed. It carries three things the subagent must do: send no agents of its own (for wide research the user may allow a second level), run no git command that changes anything, write its notes as it goes.
- **Around a long job, a subagent's work ends at the launch.** Its done-when is the job seen running, detached, with its driver started and its spec for `~/.agents/skills/how-we-work/scripts/watch.py` written and answering (`watch.py items`); it hands the spec's path back and ends. Reading what the run produced is a new job.
- **Before and after.** Run `git status` before sending a subagent and again when it returns. What it wrote outside its folder is moved to where it belongs or removed; a change you cannot tell to be the subagent's stays, and is named to the user. Where its report does not cover something the user asked for, read the source yourself.
