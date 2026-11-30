# how-we-work：把活派出去：自己的 subagent，和经 herdr 用别的 harness 当 worker

- **来源 · 日期**：用户，在 skills 仓库的会话里 · 2026-11-30。
- **背景**：通用规则里的 subagent 只指本 harness 自己派出的 subagent（通用块 *Subagents*、subagents 参考）。实际上至少两个项目已经长期在用另一种做法：main agent（Claude Code）在 herdr 里开 tab，启动别的 harness（Codex），把它当 worker 用。
- **用户原话**：
  - 「还有一点，我之前应该也挺经常用的subagent herdr这一套，可以作为一个单独的issue。」
  - 「这套应该在其他的项目中，包括 Diffusion 还有其他的一些 HC 或者 ceus都使用过，你去看一眼. 一个是去找出遇到的问题，然后我刚才追加了一个问题通过herdr把其他harness作为自己的subagent去完成任务」
  - 「应该就在subagent这一节，应该是在conventions吧 或者在记忆里」
- **现场**（main agent 2026-11-30 看到的）：
  - hc_deduction：`docs/conventions/subagents.md` 有一节「Codex workers are the default executor」（分工、模型和启动命令、任务文件、验收后关 tab、崩溃后续跑、登记），登记表是 `docs/codex-sessions.md`。它为此记过一张 issue：约 8 个 Codex worker 并行，Python 没有总内存上限，WSL 内存耗尽崩溃（那边的 `docs/issues/20261127-wsl-oom-uncapped-worker-python.md`）。这件事用户已在本机层面解决，不用再处理（用户 2026-11-30：「WSL oom的问题已经解决了，你不用处理，我已经全部做好了。你可以去看一下，bashrc里的都已经处理得到」）：`~/.bashrc` 里把 reclaude、codex、agy 都包进 `systemd-run --user --scope --slice=agentwork.slice`，这个 slice 上限 35G（`~/.config/systemd/user/agentwork.slice`）。
  - diffusion：`docs/rules.md` 的「Codex workers (herdr)」一节（分工、环境、派发、盯着、验收、每次新会话、修复），同样有 `docs/codex-sessions.md`，还有一条记忆管生成数据时用的模型和额度。
  - ceus：没有成文的做法；那边是 Codex 自己当主 agent、自己派 subagent。
  - 两个项目各写了一遍大体相同的规则，通用规则里没有。
- **为什么要紧**：同一条规则立在两个项目里，是它该进通用规则的最好证据（maintaining 参考）。hc_deduction 那次「reference 没读、提交没做」也发生在工作交给 worker 之后。
- 用户对调研的分工：「注意，他们只是提出 issue，找到相关的材料和问题并整理起来，具体解决如何优化还是在你claude code主对话这边」。
- **方向**：先调研：这套做法在各项目里实际怎么用、遇到过什么问题、通用规则需要说什么。输出在参考资料的 `agy/`，任务说明是参考资料里的 `brief.md`。没拍板。
- **状态**：open，调研中。

## skills 仓库这边自己遇到的（2026-11-30）

这张 issue 开出来的同一天，main agent 就在用这套做法：经 herdr 派 agy 做评审和调研。记下遇到的事，作为现场的一部分：

- agy 的回答超过一屏时，`herdr agent read` 从终端读不全。用户：「另外，我提醒你一点，那边肯定是超过一个屏幕的，让他整理写到文件吧。写在对应issue的reference上是没有问题的」。此后都让它把完整回答写进 issue 的参考资料文件夹，终端里只回路径。
- 后台等待一条命令最多十分钟；长任务要反复重新挂等待，或者靠它写的进度文件看。
- 第一轮给 agy 的任务没有限定范围，它交回的是「拆掉重建」；第二份任务说明把范围和用户已定的事写清楚之后，交回的东西才用得上。任务说明里要写：已经定了什么、不在范围内的是什么、哪些数字它估错了。
- 用户对调度方式的要求：「但你作为主要的Orchestrate.可以和他对话、沟通、交流。他返回一些输出后，你也看一下，然后再不断纠正它、优化它。但需要注意，因为是协同，我们需要制定他们输出的路径，尽量不要把主项目给搞坏掉，让它只输出在一个地方」。
- 用户曾叫停 opus subagent，改由主对话自己做：「我建议你直接在主对话里，自己去操作，而不是派opus subagnet，因为也只有你，就是我现在跟你对话的fable5.2才有能把这个任务做的更好。」这是「什么不交出去」的一例：改规则文字、需要整段上下文判断的活。

## agy-herdr 交回（2026-11-30 19:20 北京），main agent 的验收

`…-reference/agy/findings.md`，五部分：实际怎么做的、遇到的 17 个问题、用户为什么这样工作、通用规则要覆盖什么、没查什么。main agent 抽查了 8 句用户原话和 3 件事实（一条误发给 worker 的消息、一个 worker 记录里的 `spawn_agent`、herdr 的 SKILL.md 第 202 行），都对得上。

它查到的规模：diffusion 45 个、hc_deduction 26 个交互式 Codex worker，另有 diffusion 的 42 个交互式和 696 个批量判分会话；本仓库今天的 agy。ceus 没有经 herdr 派过，那里是用户直接开 Codex 主会话。

问题按 main agent 的判断归成四组：

1. **交接时责任掉了**（代价最大）。把活派出去之后，主 agent 自己不读那类工作的参考资料，归它的提交和记录落空（hc 11-27，46 个实验目录没提交）；任务文件全靠临时手写，漏了项目的约定（diffusion 11-25，当天所有任务文件都没写权重存到数据服务器）。
2. **worker 不知道自己是 worker**。Codex 启动时把项目的 `AGENTS.md` 当成自己的，先跑主 agent 的开场流程；两个项目 74 份任务文件没有一份写「不派自己的 agent」，5 个 worker 自己又派了 13 个；worker 读参考资料 50 个里 46 个被截断，其中 21 个没补读。
3. **等待和收场的手法**。等待写错收不到完成通知（两个项目各被用户问一次）；验收后不关 tab（被提醒三次）；台账的会话 id 没填，崩溃后没有一次用 `codex resume`；范围检查在并行时满屏误报，基本没跑。
4. **给人读的东西派给了 Codex**，被用户叫停三次。用户的线划得很清楚：执行、代码、跑卡、数据、文献排查给 worker；编排、任务文件、验收、git、记录、提问和一切给人读的最终产物留在 Claude Code。

和 agy-codex 的数字有一处要对齐：跑了开场同步的 worker，agy-codex 数 33 个，agy-herdr 数 55 个。差在 diffusion 那边，agy-herdr 把只看不写的 `hww.py sync -n` 也算了。

它的第四部分（通用规则要覆盖什么）分了三层，这个分法 main agent 同意：与哪个 harness 无关的约定归 how-we-work；用哪个 harness、哪个模型、任务文件放哪归项目；herdr 的命令和状态归 herdr 这个 skill。但第四部分里有几条已经是做法而不是需求（每个 worker 单独挂一个后台等待、tab 起统一前缀），这些属于 herdr 的用法，不进通用规则。herdr 的 SKILL.md 第 202 行（第一句话里不要让对方写文件）和这里的做法相反，是要和那个 skill 对齐的一处。

怎么改不在这里定：和 `20261130-how-we-work-real-use-problems.md` 的清单一起交给用户。

## agy-herdr 第二轮答复，验收通过（2026-11-30 23:00），tab 已关

**读到哪里**：末尾「第二轮」一节（五条答复）读完；它据此改过的正文（第四节拆成「必须成立的」和「试过有效的做法」两部分，以及几处数字）main agent 没有重读。

- **跑开场同步的 worker，对齐后的一张表**（71 个）：真跑了同步的 30 个（hc 26 个全部，diffusion 4 个），都发生在读任务文件的同一批调用里；只跑了不写的 `sync -n` 的 25 个；只读了脚本源码的 14 个；完全没碰的 2 个。它第一轮的 55 是把前两类加在一起，还多数了 2 个。
- **什么管用，有一组清楚的对照**：任务文件末尾写「不跑同步」挡不住（hc 25 份都写了，25 个都跑了，因为同步和读任务文件是同时发出的）；管用的是**发给 worker 的第一句话**。第一句什么都没说的，26/26 真跑；第一句带「只写指定的地方」的 42 个里，39 个因为怕越界先去查脚本源码，其中 25 个改跑不写的版本；第一句写明「你是 worker」的只有 2 个，这 2 个是 71 个里仅有的完全没碰同步的。
- **worker 读参考资料被截断，到底有没有代价**：它抽了 11 个（两个项目）。7 个没有因此违反什么，因为要紧的要求主 agent 已经写进任务文件；3 个漏了任务文件没复述、又恰好在被截掉部分里的东西（实验目录自己的环境文件、运行记录、服务器清场）；1 个是整节「在训练服务器上」被截掉之后，别人杀了它的服务，它 2 分钟后自己又拉起来。结论：截断的代价落在「任务文件没复述的那部分」，不能指望 worker 自己把二三十 KB 的参考资料读全。
- **做得顺的派发**（从发出到关 tab 没有一处出事）：diffusion 11-25 下午三个，hc 11-27 两个，本仓库今天三个纵向。共同点：第一句话带了写在哪或「你是 worker」；任务窄，判据是数字，不要它做给人看的东西；发出就挂单独的等待，验收通过的同一条命令里关 tab。
- **agy 和 Codex 的差别**（样本只有今天）：agy 没有照 `AGENTS.md` 去跑开场同步；一律写文件、终端只回路径之后，main agent 验收时一次都不用去翻它的屏幕；能在原 tab 里做第二轮返工（Codex 那边恢复原会话一次都没用过）；新遇到的是等待十分钟上限和它偶尔一瞬间显示成不在工作（main agent 改成连续两次都停才算停）。main agent 自己的两个老毛病在这里又犯了：tab 不关（用户第四次提醒），验收时没读全就说读了（旁路复查指出）。
- 它还总结了 main agent 今天退回 agy 的五类毛病：脚本数出来的数没抽查、信了二手记录、只找坏例、需求里写做法、把模型没照做也写成缺规则。最后一类是 agy 的倾向，区分要由 main agent 来做。

## 用户：用哪种 worker 看当时的用量，一般由用户指定（2026-11-30 23:25）

用户：「还有一件事情，subagent 或者说 worker，有时候是要根据实际情况来排的，一般的话我会指定.在实际使用过程中，有可能 Claude Code 这边的订阅不太够了，我就会派 codex worker 或者 agy worker（不一定），或者如果订阅用量充足直接用自己的subagent，或者用量一般般，也可能是派降一级模型的subagent。都有可能」（原话里的「拍」是语音输入，记作「派」。）

对这张 issue 的含义（main agent 的理解）：
- 用哪个 harness、哪一级模型不是规则能写死的，是用户按当时的订阅用量定的：Claude Code 用量紧时派 Codex 或 agy 的 worker；用量充足时用自己的 subagent；用量一般时派低一级模型的 subagent。
- 所以通用规则该说的是**不管派给谁都成立的那部分**（主 agent 留什么、任务说明里带什么、worker 写在哪、回来怎么验收），不该绑定某个 harness 或某个模型名。
- 现行 `subagents.md` 那一句「A subagent runs on the session's model; … (Claude Code: `sonnet`; Codex: `luna`)」和这个做法不合：它把模型写死了，也没有「用户指定」这一层。agy-records 查到的 `luna` 问题、三个项目各自记的「用 Opus 省用量」的记忆，都是这一句带出来的。怎么改给用户看原文后定。

## 归到这一张的相关问题（2026-11-30 合并）

用户：「有些问题如果是同一个问题,或者比较类似的，你可以归纳在一起」。下面几个问题和本张是同一件事的不同面，原来各开了一张，现在并进来，各占一小节。

### 把活派出去之后，主 agent 该做的事掉了

- **性质**：规则放的位置；规则没说到。
- **规则现在怎么写的**：通用块 *Subagents*：commits、记录、同步留在主 agent。没有哪一句说：某类工作的参考资料里归主 agent 的那些事，派出去之后仍然要主 agent 读、要主 agent 做。
- **出过的事**：
  - hc 11-27：主 agent 在目标文档里写「experiments（worker 自读）」，自己全程没读实验参考资料，46 个目录漏提交。
  - diffusion 11-25：当天 20 份任务文件都没写权重存到数据服务器，约 3 TB 留在训练服务器（用户：「我记得之前应该都规定清楚了」）。
  - 转述时把限定丢了：19 起结论说过头里 11 起是这样。worker 在 README 里写全了限定，主 agent 只读了前 40 行，或看文件名猜配置。
  - 给人读的页面交给 Codex 执笔：3 份全部作废。diffusion 11-25 定了「给人读的留在 Claude Code」，只写进了 diffusion，第二天 ceus 照旧出事。
- **材料在哪**：`20261130-how-we-work-wrap-up-declared-done-reference/v1-wrap-up/findings.md`、`20261130-how-we-work-report-pages-rework-reference/v2-reports/findings.md`、`20261130-how-we-work-experiment-conclusions-overstated-reference/v4-conclusions/findings.md`；`20261130-how-we-work-other-harness-as-subagent-reference/agy/findings.md`（问题 3、4、10）；`20261130-how-we-work-real-use-problems-reference/agy-records/findings.md`（19 处里 16 处仍在主 agent）。
- **要定的**：和「经 herdr 用别的 harness」那张 issue 一起定：不管派给谁，主 agent 留什么、任务说明带什么、回来怎么转述。

### subagent「不碰 git」和「跑之前先提交」撞在一起

- **性质**：两条规则互相冲突。
- **规则现在怎么写的**：通用块 *Subagents*：subagent「touches no git; commits … stay with the main agent」。`experiments.md`：「Commit before a run whose result will be reported or compared, however small the change」。把「写代码加跑实验」一起派给 subagent 或 worker 时，两条不能同时成立。
- **出过的事**：
  - Claude Code 的 subagent：217 次结果进了汇报或比较的运行（22 个 subagent）里，19 个 subagent 开跑前没有任何提交；主 agent 事后提交了 18 个，但开跑之后代码又改了 1 到 103 次，事后的提交还原不了当时跑的代码。
  - hc_deduction 2026-11-27：Codex worker 新建的 16 个实验目录全部没有跑前提交，其中实验 C 的设定到组会之后才入库。
- **材料在哪**：`20261130-how-we-work-real-use-problems-reference/agy-behaviour/findings.md`（第 1 项，第二轮第 4 点）；`20261130-how-we-work-wrap-up-declared-done-reference/v1-wrap-up/findings.md`（事件 14）。
- **要定的**：派出去的实验，跑之前的那次提交由谁、在什么时候做。

### subagent 参考资料把模型写死，实际由用户按用量指定

- **性质**：规则原文与实际做法不合。
- **规则现在怎么写的**：`subagents.md`：「A subagent runs on the session's model; browser work and small checks of text or files run on a cheap model (Claude Code: `sonnet`; Codex: `luna`)」。
- **出过的事**：
  - 用户 2026-11-30：「subagent 或者说 worker，有时候是要根据实际情况来排的，一般的话我会指定…Claude Code 这边的订阅不太够了，我就会派 codex worker 或者 agy worker（不一定），或者如果订阅用量充足直接用自己的subagent，或者用量一般般，也可能是派降一级模型的subagent。都有可能」。
  - 三个项目各记了一条「主模型是 Fable 时 subagent 用 Opus」的记忆，等于各自盖过了这一句。
  - `luna`：2026-11-09 的 Codex 还把 `gpt-6-luna` 列在可选模型里，11-18 起菜单里没有了；写死的模型名 9 天就过时。
  - diffusion 2026-11-25：一夜同时 10 个 Opus subagent，各自上下文 40 万到 65 万 token，用户要求少派、省用量。
- **材料在哪**：`20261130-how-we-work-other-harness-as-subagent.md`（用户原话）；`20261130-how-we-work-real-use-problems-reference/agy-records/findings.md`（P5，第二轮第 1 点）；`20261130-how-we-work-real-use-problems-reference/agy-behaviour/findings.md`（第 4 项，第二轮第 9 点）。
- **要定的**：这一句怎么写：谁定用哪种 worker、哪一级模型；规则里还要不要出现具体的模型名。

### 病人数据那一句没涵盖同一台机器上的另一个 harness

- **性质**：规则原文有空当。
- **规则现在怎么写的**：通用块 *Guardrails*：「It may go to the project's training servers and comes back with the results; to any other machine, service or API only on the user's yes. Your own model, or a subagent's, reading an image to check it needs none.」
- **出过的事**：
  - diffusion 2026-11-25：main agent 把经 herdr 在本机跑的 Codex 当成外部服务，不让它碰 UKB 和横乐的数据。用户：「ukb数据可以让codex做，横乐也是，都是在本机的，我的控制范围内，不属于数据限制，可以让codex完成」「所有在本机上或者在服务器上操作的一切数据都没有违反数据条例，都可以让你或者其他的 Agent 或者 Codex 去做。」
  - ceus、hc_deduction 在项目规则里写清了自己的界线，那是通用块要求的，不算问题。
- **材料在哪**：`20261130-how-we-work-real-use-problems-reference/agy-records/findings.md`（P11，第二轮第 5 点）。
- **要定的**：那一句里「你自己的模型或 subagent」要不要包括用户派的别的 harness 的 worker。

## 调研材料放在哪（2026-11-30 分好）

这张 issue 的材料都在 `20261130-how-we-work-other-harness-as-subagent-reference/`（不入 git），先看里面的 `sources.md`：它列出每个文件是什么。四份纵向报告整份搬进了各自的 issue；五份横向报告按小节摘了和本张有关的部分（`from-agy-*.md`），原件留在 `20261130-how-we-work-real-use-problems-reference/`。

