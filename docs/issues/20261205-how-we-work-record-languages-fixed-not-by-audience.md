# how-we-work：记录和规则出处的语言在参考里定死成中文，没有按通用块的「Language by audience」

- **来源 · 日期**：一个维护网络配置的项目，用户在会话里指出 · 2026-12-05。
- **背景**：用户说这个项目的配置和文档现在基本只由 agent（Claude Code 或别的 harness）读、改，用户自己只看对话和 `README.md`，要求自己不看的文件按 language by audience 写成英文。main agent 照 `records`、`project-rules` 两份参考规划哪些文件改英文时，发现参考把大部分记录的语言定死成中文，于是计划里写了「决策和规则出处按参考固定用中文」，用户对这一点提出了疑问。
- **用户原话**（2026-12-05）：
  - 「所以我感觉有一些东西我基本上不看的或者完全不会看的，你就写成你方便的英文，就是根据 language by audience」
  - 「出处固定用中文这个是不是有点问题啊？为什么是固定用中文而不是 language by audience 呢？这个你要在 skills 那个仓库记个 issue。」
- **通用规则现在怎么写的**：
  - `common.md`「Words」：「Files the user reads are in Chinese; files only agents read are in English, quoting the user in Chinese; an existing file keeps its language.」
  - `references/records.md`「The records」一表：Direction、Decisions、To-do、What others said、Issues、Specs、An unattended run、Exploration tree 的语言一栏都写死为 Chinese；只有 Experiment log 一行写的是「by the common block's rule: Chinese where the user reads it, English where only agents do」。
  - `references/project-rules.md`「Sources」：rules-sources「kept in Chinese」；同一份参考又说新的规则文件用英文，理由是「as the other files agents read are」。
- **为什么要紧**：用户不读这些记录的项目里，通用块和参考给出相反的答案，两边又都是通用规则，项目说不清以哪个为准。照参考写，agent 只读的文件就成了中文，和用户的要求相反；照通用块写，每个项目都得在 `docs/conventions/records.md` 里另写一段理由，各项目的做法也会不一样。
- **方向**（main agent 的推测，没拍板）：规则出处和决策主要是给后来的会话查原意的，真正必须是中文的，只是「」里的用户原话。参考不再给每类记录定死语言，改成写这类记录通常是谁在读，语言由通用块那条规则决定，就像 Experiment log 那一行现在的写法；用户原话一律留在「」里的中文。用户通常要读的记录（比如一个合作者也在看的 `meetings.md`）照旧用中文。
- **状态**：处理中（2026-12-08）。已改、未发布（D20261208-11）：`records.md` 的记录表去掉语言一栏，格式示例那句加「a record kept in English takes the same fields in English」；`project-rules.md` 删掉「kept in Chinese」；写死中文查明不是用户定的。改完的后果（新项目的 spec 会是英文）告诉了用户，用户 2026-12-08：「spec 可以写成英文，因为我不会去看的，我一般都是通过 mainAgent 跟你沟通。」还剩：和 A4（提交太碎）一起，等用户一句话发布；发布后对账 network；然后关闭。
