# 待办

留给以后的会话的事和它在等什么。每项一行，写还剩什么要做、这件事的记录在哪；编号 `B<n>` 递增、不重用；状态 ☐ 未开始 · ⏳ 进行中 · ⏸ 暂缓 · ❓ 等人；做完的先把结果写进它的记录，再删这一行。用户的事项带原话，main agent 加的写明来源。这个仓库是公开的：项目只写名字，不写本机路径。

下一个编号：B19

2026-12-08 按新规则删掉了做完的行（结果都已在各自的记录里），原文见 `git show 46349b0:docs/todo.md`。

| # | 日期 | 用户原话 / 来源 | 事项 | 状态 | 何时提醒 / 下一步 |
|---|---|---|---|---|---|
| B7 | 2026-12-01 | main agent：十张 issue 关闭时各自留下的检验 | 发布两周后重跑 2026-11-30 那次调研的扫描，和当时的数字比（另查长任务的 brief 有没有写「起训就交回」，D20261208-17）：整份读过参考的比例（18%）、收尾失守、`git status` 接过滤（29 次）、提问缺背景、途中提问不理、让讨论却动了手（16 次）、该自己定的也来问（20 次）、结论说过头（19 起）；另在 Codex 上实测参考资料读不读得全 | ⏸ | 2026-12-15 前后提。脚本在 `archive/20261201/`：`20261126-how-we-work-references-not-read-at-trigger-reference/scan_cc.py`，以及各张 `…-reference/v1-wrap-up/`、`v3-discuss-or-do/`、`v4-conclusions/`、`…-other-harness-as-subagent-reference/agy/` 下的 `scripts/`；当时的数字在 `docs/issues/archive/20261130-how-we-work-real-use-problems-fixed.md` 和各张已关闭的 issue 里。另加一项（D20261207-1）：用户「先问 advisor」一类的提醒，`rev 2026-12-07` 发布前后各有几次，脚本 `archive/20261208/20261205-how-we-work-advisor-before-not-only-at-hand-over-reference/advisor_words.py`；问 advisor 时带的是问题还是写好的稿子，要人看，脚本数不出来。再加一项（D20261208-12）：各项目会话里每天 `git commit` 的次数，从会话记录里数（git 日志合并过，数不准），基线本仓库 11-30 62 次、network 12-05 37 次 |
| B8 | 2026-12-01 | main agent：`20261130-how-we-work-lessons-kept-only-in-project-memory` 关闭时留下的（D20261201-22） | 各项目的一趟完整对账（`how-we-work/references/maintaining.md` *Reconciling the projects*）：通读六个项目的 `.memory/`、规则文件和约定文件，把站住的教训搬进项目文件，过期的删，通用的带给用户 | ⏳ | 五个项目读过，没读全的列在 D20261208-17；本仓库 `.memory/` 没有通读。下一步：补读那几处，再通读本仓库的记忆 |
| B14 | 2026-09-26 | 用户：「这些暂时都不用」（Hermes 那边的检查，原在记忆 `hermes-agent-instructions-status`） | Hermes 的三项检查：Telegram 里 `/new` 之后看最新会话的系统提示有两个 `auto-loaded via config` 块；`docs/specs/20260926-hermes-agent-instructions-spec.md` §6 的测试；spec 和指南里的 Hermes 版本说明（v0.21.4 → v0.21.5） | ⏸ | Hermes 这块工作重新开始时提；记录在那份 spec |
| B15 | 2026-10-20 | 用户：「你记一下记好了，之后提醒我」；当天提醒时：「先不用管」（原在记忆 `git-sync-conflict-files`） | `.git/` 里五个同步盘冲突副本 | ⏸ | git 出问题或用户问起时提；别的时候不动 |
| B16 | 2026-12-08 | main agent：整体对账带出来的（D20261208-16） | 对账要带给用户的几件，一次一件：七条候选通用规则（D20261208-16、-17）；diffusion `docs/conventions/experiments.md` 第 9、10 条相反；diffusion 规则文件的 Codex workers 一节要不要挪进约定文件 | ❓ | 下一步：按设计原则 §8 逐条给用户看；记录在 D20261208-16、-17 |
| B18 | 2026-12-22 | 用户：「现在模型已经从我之前常用的 Opus 5.5 换到了 Opus 5.6，所以你现在需要全面优化」 | 按当前模型优化规则，五步（D20261222-1） | ⏳ | 已发布（rev 2026-12-24.5，D20261224-14），本仓库和五个项目都同步了。还剩：看一次真的无人值守（显卡监控、断了推到手机、Codex 里的 `wait`），出问题再改；之后做其他 skill 的 issue（用户：「其他的话，我实际上都可以放开来让你跑的」）。等用户：ceus 的两件（12-16 那轮无人值守是不是结束了；内部测试集还封不封）。计划在 `docs/specs/20261222-how-we-work-fit-current-models-spec.md`，决定在 D20261222-1 到 D20261224-14 |
