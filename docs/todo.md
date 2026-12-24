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
| B17 | 2026-12-08 | main agent：D20261208-18 留下的 | 各项目决定文件的开头跟上 D20261208-18：「旧条目只在后来改过里指过去」后面加上「交给以后去做的活做完时，在它的落在哪里补一行」，模板里「落在哪里」一行照改。diffusion、hc_deduction（`docs/decisions.md` 已封存，只改月份文件）、ceus、network、us-enhancement-demo；在跑的项目照 D20261208-16 的写法。同一趟里（D20261222-22）：记录文件的开头照 `how-we-work/assets/` 对一遍，「原话照录」一类的去掉，指向 records 参考 *To-do* 的改掉 | ⏸ | 等用户说推送、重装之后做；做完在 D20261208-18 的「落在哪里」补一行 |
| B18 | 2026-12-22 | 用户：「现在模型已经从我之前常用的 Opus 5.5 换到了 Opus 5.6，所以你现在需要全面优化」 | 按当前模型优化规则，五步（D20261222-1） | ⏳ | 前三步已做完，通用块已定稿（rev 2026-12-22.8，D20261222-4 到 -8），在本仓库试用，用出来的问题记 issue；已推送；12-23 14:49 随一次 `skills` 更新装上了这一版（不是 main agent 装的），其他项目下次同步会换成它。会话开头同步报 `older_common` 时不用重装（`docs/rules.md`）。第 4 步做完、提交在本地（D20261222-17 到 -28），用户在逐份验收：一次一节，看过再往下，看过再提交；12-24 按真实对话又改了一轮（D20261224-4），草稿在工作区，没提交；一份一份给用户看，看过一份提交一份：`experiments` 已看过，下一份 `training-servers`；每份同时对照 `docs/issues/20261224-how-we-work-fit-to-real-use.md` 里用户在各项目说过的话。等用户：推送、重装、通用块两句，见 `docs/goals/20261222-how-we-work-references.md`；计划和进度在 `docs/specs/20261222-how-we-work-fit-current-models-spec.md` 六节 |
