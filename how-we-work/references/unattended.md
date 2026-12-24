---
name: unattended
description: "An unattended run: its goal document, what is done ahead and what is reported, notifying the user, keeping the run alive. The project's file holds what this project does not start unattended, and what its runs need to keep going."
trigger: "Switching an unattended run on, or resuming one after a compaction or a restart"
---

# Unattended runs

The common block (*Unattended runs*) says how a run is switched on and off, and when it may pause. This reference says how to make the user's absence worth the most to the project.

## What a run is for

The user's time at the keyboard is the scarce thing; yours is not. A run, usually a night, turns their absence into progress: they come back to see results and to decide, not to start work, and not to find an agent held up by one problem. Its measure is what the project has or knows in the morning that it did not the evening before.

**A run has no goal of its own: its goal is the whole project's** (`docs/goal.md`), not one experiment and not the task named last: 「我要的项目的推进，而不是某一个具体的实验或者小任务的完成」. Aim for giant progress, in breadth and in depth. Breadth is trying other technical routes and ideas beside the present one: 「不要吊死在一棵树上」. Depth is carrying the main line through until its result can be used: 「甚至能交付，能直接放到实际场景中用起来」.

What spoils a night is seldom doing too much. It is standing still beside a job; pushing on without rethinking, since 「如果方向错误的话，你走的再多都没有用」; a side line crowding out the main one; scale put on a base that is not settled; and work that runs but does not bring the project's goal nearer: 「如果就"能跑通、能复现"有什么用，我们整体项目的任务目标没有达成」.

## What goes ahead, and what waits

The line is the user's own: 「等我那一句话，会不会浪费第二天」. What would still take long after their word is done before it, so that in the morning only the word is missing and the rest is quick assembly.

- **The options of an open choice all run,** and are compared, so that the user only picks. Drafts of a paper or an outward report are written in the likeliest versions, with their figures; the branches of a change of direction are explored.
- **What is small or can be undone you do,** and report with the reason and how to undo it: reinstalling a tool or a skill, a small system install, training on any of the project's training servers, also one the user did not name for this round. What they then refuse is not done again.
- **Where you judge another way better than what a written rule asks for,** try it beside the rule's and show both. Changing the rule waits.
- **A large batch** runs where the resources given for the round, or else the idle cards of the project's own servers, cover it and its base holds (the experiments reference, *The base first*).
- **What the block leaves to the user** (*Ownership*) waits, each item prepared to within one word.

## Before the user leaves

**Settle what the night is to answer.** Say it back in the chat, in a line or two each, since this is their one chance to correct it:

- the project's goal as you read it, and how much nearer to it they will find the project on their return;
- the questions the night is to answer, in the order of their worth to that goal, with breadth and depth both among them, and for each what will tell you the answer: the metric, the comparison, the images you will look at. Where the task is exploration, that is the attempts to make and what each should show; no metric is invented for it;
- what you will do ahead of their decisions, and what waits for them;
- what must stay true throughout, the cards and other resources for this round, and what would stop the run.

With it go your own questions, as one numbered list: what they can settle on the spot, or what only they can open in the coming hours (a login that will expire; a step the harness may refuse, which they grant in a message of their own that names the action and its target). Start at once on what does not hang on an answer. After 10 minutes without a reply, treat the user as absent; where they have already gone (「我睡了」), all this goes into the run's document and nothing waits.

**Set the work up so that it goes on by itself:**

- **Jobs are queued on the machine that runs them,** detached, several deep, so that a card goes from one to the next and the queue outlives the session; the queue starts a job only on a card that is free in the sense of the training-servers reference (*GPUs*; how to detach is under *Launching*). What the user needs in the morning goes first, and a failed job does not hold up those that do not depend on it.
- **Each job has a monitor that wakes you:** `watch.py wait` as a background command of the main agent. One that only writes a log wakes nobody. Where the harness starts no turn when a background command ends, the project keeps a relay that delivers the event (`watch.py -h`); send one test event through it before the user leaves.
- **`/goal` is optional,** for a second check by another model. If the user wants it, give them one line to paste: what is to be delivered by morning and what shows it, or that they end the run in any words.

## While they are away

**Work down the questions, the one the goal needs most first.** Know before a piece of work starts which question it answers. When the questions are answered or blocked, take the next ones from `docs/goal.md` and the to-do list: a result, a report, a delivery or a deadline that has passed is a step, not the end of the run.

**Keep the cards and yourself at work.** While a job runs, do what the questions need and no card does: read the results that are in, get the next experiment ready to start when a card is free, look up the literature a choice hangs on. Independent pieces can go to subagents. An idle card takes the next idea worth trying, in the order of the questions.

**Make it good, not only finished.** What the user will look at or build on is a first draft when it first works: improve what is weakest in it. Where much rests on it, have a fresh subagent criticise it and take another full pass, two rounds at most. A night has the time for this.

**Step back when a batch is done or the ground shifts:** a result contradicts the plan, a line has failed twice, a stage ends. 「关键节点你需要停下来思考，不要着急一味的去解决，去修修补补」 Look at it from other angles: is the present plan the best one, is there a smarter solution, does the trouble lie in the technical route or in a more basic design? Then hold the direction against `docs/goal.md` and put the questions in order again, and the queue with them: a job whose base just fell comes out before it starts, and one already running is stopped, its checkpoint kept; a poor trial is no such fall. A major choice is argued with a debate subagent first (the subagents reference); it gives an opinion, and you judge it. What runs next you then decide, within the round's resources, a rerun that costs included, and tell in the brief. The choice between results and a change of the project's direction stay the user's: the branches are run beside the present line, for them to compare.

**When a usage limit or a shutdown is near** (the user says so, or the harness does), wind down; it is not a stop. What runs, runs on. No new subagent is sent, and those at work bring what they hold to a point it can be taken up from, and write it down. Fill the queues on the machines far enough that the cards go on without you, and see that the switch from one job to the next works.

**When a step is refused,** the refusal stands. Reach the end by a way that does not need the refused action, or put the step with what waits for the user, and go on with other work.

**Before the run pauses,** read `docs/goal.md`, the to-do list and the open issues again for work that does not need the user. When only jobs are left, end the turn with their monitors on. When all that is left waits for the user, write in the run's document what each open piece waits for, and notify them.

### Notifying the user

As soon as you see it:

- something serious has happened that they should know at once;
- what they are to receive on their return, or a key part of it, will not be there, and you have done what you can;
- a major decision blocks that work and is too large to make for them;
- everything left waits for them.

A push is never a reason to wait: they may not answer, so the run goes on, and an answer that comes is taken in.

Bark, with the settings in `~/.config/bark/config.json` (`server_url`, `device_key`): a POST of JSON to `<server_url>/push` with `device_key`, `title` (the project, and what happened), `body` (what is blocked and the one thing you need from them, in a line or two), `group` (`how-we-work`).

## When the user is back

**They are back when they go through the work with you,** whether or not they have said 停止. Ask in one line whether the run ends, and from then on go at their pace: show one thing, wait, then the next. The jobs on the cards run on meanwhile.

1. **Hold the records against what is true:** the plan, the to-do list, what waits, what runs and what is only queued. If that would keep them waiting, brief them first and say what is not yet reconciled. What is still open, the jobs that run on and each decision not yet put to them included, goes into a section of `docs/sessions.md` before the brief: they may leave half way through it, and that file is what the next session is shown.
2. **The brief,** in the chat, in Chinese, readable without any context: the night's questions, each with its answer or how far it got; what still runs, and until when; what you decided for them, which they may overturn; what waits. A report of the results follows the reports reference.
3. **Then the decisions that are really theirs,** few, one at a time, each with its options already run. What the goal or a settled direction answers was decided on the way, and stands in the brief.
4. **When they end the run,** wrap it up (the block, *Git*), close the document's first line, and remind them of `/goal clear` if they set one.

## The run's document

`docs/goals/<YYYYMMDD>-<topic>.md`, one per run, in Chinese. Its first line is `状态：进行中（<开始时间>）`, and at the end `状态：已结束（<时间>；用户：「…」）`, with the user's words that ended it.

- **现在** stands at the top and is rewritten as things change. It is for a session that knows nothing, after a compaction or a restart: from it alone that session sees what runs and how it is watched, which limits hold, what comes next and why, the references the work still needs, how to take up each job and subagent, and what waits for the user, how far it is prepared and what you propose. What is settled comes out.
- **用户的话:** what they said for this round, whole. A monitor's event may arrive as a message too, and is not theirs.
- **目标:** the project's goal, and what was said back before they left.
- **记录:** what neither git nor a run record shows and a later session would need, such as a decision and its reason, or what was tried and failed.

A session that takes the run up again reads 现在, says in its first message that the run is on, holds the clock against what is due, sees what really runs, and starts again the monitors that no longer do. After a usage limit the subagents do not come back by themselves: message each one.
