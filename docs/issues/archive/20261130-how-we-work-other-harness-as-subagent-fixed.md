> 已解决（2026-12-01）：subagent 和 worker 两个词同级，默认 subagent、用户点名才用 worker；`references/subagents.md` 剩三条；跑实验不和提交挂钩；diffusion 和 hc_deduction 各自「默认派 Codex worker」的开头已改（D20261201-3 到 -15、-23、-24）。遗留：worker 怎么启动、怎么盯、怎么关仍在 Herdr 的 skill 和项目的约定文件里，how-we-work 只有定义；真用出问题再开新的一张。 参考资料文件夹移到了 `archive/20261201/20261130-how-we-work-other-harness-as-subagent-reference/`（不入 git）。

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
- **状态**：已解决（2026-12-01），见文件开头。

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

怎么改不在这里定：和 `20261130-how-we-work-real-use-problems-fixed.md` 的清单一起交给用户。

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
- **材料在哪**：`archive/20261201/20261130-how-we-work-wrap-up-declared-done-reference/v1-wrap-up/findings.md`、`archive/20261201/20261130-how-we-work-report-pages-rework-reference/v2-reports/findings.md`、`archive/20261201/20261130-how-we-work-experiment-conclusions-overstated-reference/v4-conclusions/findings.md`；`archive/20261201/20261130-how-we-work-other-harness-as-subagent-reference/agy/findings.md`（问题 3、4、10）；`archive/20261201/20261130-how-we-work-real-use-problems-reference/agy-records/findings.md`（19 处里 16 处仍在主 agent）。
- **要定的**：和「经 herdr 用别的 harness」那张 issue 一起定：不管派给谁，主 agent 留什么、任务说明带什么、回来怎么转述。

### subagent「不碰 git」和「跑之前先提交」撞在一起

- **性质**：两条规则互相冲突。
- **规则现在怎么写的**：通用块 *Subagents*：subagent「touches no git; commits … stay with the main agent」。`experiments.md`：「Commit before a run whose result will be reported or compared, however small the change」。把「写代码加跑实验」一起派给 subagent 或 worker 时，两条不能同时成立。
- **出过的事**：
  - Claude Code 的 subagent：217 次结果进了汇报或比较的运行（22 个 subagent）里，19 个 subagent 开跑前没有任何提交；主 agent 事后提交了 18 个，但开跑之后代码又改了 1 到 103 次，事后的提交还原不了当时跑的代码。
  - hc_deduction 2026-11-27：Codex worker 新建的 16 个实验目录全部没有跑前提交，其中实验 C 的设定到组会之后才入库。
- **材料在哪**：`archive/20261201/20261130-how-we-work-real-use-problems-reference/agy-behaviour/findings.md`（第 1 项，第二轮第 4 点）；`archive/20261201/20261130-how-we-work-wrap-up-declared-done-reference/v1-wrap-up/findings.md`（事件 14）。
- **要定的**：派出去的实验，跑之前的那次提交由谁、在什么时候做。

### subagent 参考资料把模型写死，实际由用户按用量指定

- **性质**：规则原文与实际做法不合。
- **规则现在怎么写的**：`subagents.md`：「A subagent runs on the session's model; browser work and small checks of text or files run on a cheap model (Claude Code: `sonnet`; Codex: `luna`)」。
- **出过的事**：
  - 用户 2026-11-30：「subagent 或者说 worker，有时候是要根据实际情况来排的，一般的话我会指定…Claude Code 这边的订阅不太够了，我就会派 codex worker 或者 agy worker（不一定），或者如果订阅用量充足直接用自己的subagent，或者用量一般般，也可能是派降一级模型的subagent。都有可能」。
  - 三个项目各记了一条「主模型是 Fable 时 subagent 用 Opus」的记忆，等于各自盖过了这一句。
  - `luna`：2026-11-09 的 Codex 还把 `gpt-6-luna` 列在可选模型里，11-18 起菜单里没有了；写死的模型名 9 天就过时。
  - diffusion 2026-11-25：一夜同时 10 个 Opus subagent，各自上下文 40 万到 65 万 token，用户要求少派、省用量。
- **材料在哪**：`20261130-how-we-work-other-harness-as-subagent-fixed.md`（用户原话）；`archive/20261201/20261130-how-we-work-real-use-problems-reference/agy-records/findings.md`（P5，第二轮第 1 点）；`archive/20261201/20261130-how-we-work-real-use-problems-reference/agy-behaviour/findings.md`（第 4 项，第二轮第 9 点）。
- **要定的**：这一句怎么写：谁定用哪种 worker、哪一级模型；规则里还要不要出现具体的模型名。

### 病人数据那一句没涵盖同一台机器上的另一个 harness

- **性质**：规则原文有空当。
- **规则现在怎么写的**：通用块 *Guardrails*：「It may go to the project's training servers and comes back with the results; to any other machine, service or API only on the user's yes. Your own model, or a subagent's, reading an image to check it needs none.」
- **出过的事**：
  - diffusion 2026-11-25：main agent 把经 herdr 在本机跑的 Codex 当成外部服务，不让它碰 UKB 和横乐的数据。用户：「ukb数据可以让codex做，横乐也是，都是在本机的，我的控制范围内，不属于数据限制，可以让codex完成」「所有在本机上或者在服务器上操作的一切数据都没有违反数据条例，都可以让你或者其他的 Agent 或者 Codex 去做。」
  - ceus、hc_deduction 在项目规则里写清了自己的界线，那是通用块要求的，不算问题。
- **材料在哪**：`archive/20261201/20261130-how-we-work-real-use-problems-reference/agy-records/findings.md`（P11，第二轮第 5 点）。
- **要定的**：那一句里「你自己的模型或 subagent」要不要包括用户派的别的 harness 的 worker。

## 实际用法的简报（2026-11-30 夜，main agent 整理，给用户讨论用；没有改任何规则）

用户：「Subagent 和 worker 还经常用的。这个先要了解实际情况，因为在各个项目中或多或少都用到过了，然后确定一下使用的习惯。然后给我一份简报，再跟我讨论，有一些需要让我确定的。」「有些是藏在他的memory中的」。

main agent 自己读的：hc_deduction 的 `docs/conventions/subagents.md`、diffusion 的 `docs/rules.md`（*Codex workers (herdr)*），四个项目和本仓库记忆里讲派活、模型、用量的 12 条，通用块 *Subagents* 和 `subagents.md`。数字来自 agy 的调研（本张的 `agy/findings.md` 和 `from-agy-*.md`，验收时抽查过）。

**三种派法都在用。**
- Claude Code 自己的 subagent：四个项目 11 场会话 94 次派发。
- 经 herdr 的 Codex worker：diffusion 45 个加 42 个打分会话，hc_deduction 26 个；两个项目各写了一套几乎相同的规矩。
- 经 herdr 的 agy worker：本仓库 11-30 十个，做调研和第二意见。
- ceus 不一样：用户直接开 Codex 当主会话，它自己派 subagent。

**用户在各项目里说法一致的习惯。**
1. 主对话只做指挥：计划、拆任务、写任务文件、验收、git、记录、问用户、分析和反思；不闲等，早看早纠正。
2. 给人读的东西留在主对话：报告、论文、图，尤其主图；worker 只交数据、表、图背后的数。
3. worker 在项目目录里干活，只写指定的文件夹。
4. 用哪种 worker、哪一级模型，由用户按当时的用量定，隔几天就变（本仓库：主模型 Fable 时 subagent 用 Opus；diffusion：先是默认 Opus、重要的 Fable，后来全 Opus 加关键处问 advisor，极简单的 Sonnet；Claude Code 用量紧时活交给 Codex）。
5. 同时最多 8 个，Codex worker 也算在内。（hc 一条 10 月的旧记忆还写着 5 个。）
6. 任务没说死的，worker 自己定并汇报；实在定不了才停。
7. 验收通过就关 tab；要返工在原会话里返。
8. 工具坏了（Codex 卡死、要升级），主对话自己修，事后说。
9. 省 Claude Code 的用量：一个 agent 一件有边界的事，不留长期盯着的，不为小事唤醒上下文很大的 agent。
10. 数据在本机或项目的服务器上，哪个 harness 的 worker 都可以处理（diffusion，用户原话在本张前面）。

**出过的事，按代价。**
- 交出去以后主对话该做的掉了：46 个实验目录没提交；约 3 TB 权重留在训练机；217 次要汇报或比较的运行里 19 个 subagent 开跑前没有任何提交；转述 worker 结果时丢限定（19 起结论说过头里 11 起）。
- worker 不知道自己是 worker：第一句话没说的 26/26 先跑了主 agent 的开场同步，第一句写明「你是 worker」的 2 个都没跑。
- 任务说明漏了项目的约定：worker 读参考资料大多被截断，代价只落在任务文件没复述的那部分。自己的 subagent 也一样：该指明参考资料的 73 次里 27 次没指，压缩后 23 次里 17 次。
- 给人读的页面和主图交给了 Codex：被叫停三次。
- 等待和关 tab 的手法：属于 herdr 的用法。

**现在的通用规则。** 通用块 *Subagents* 三句、`subagents.md` 六条，只说本 harness 自己的 subagent；模型写死（跟会话的模型，小检查用 sonnet / luna）；worker 一个字没有；「不碰 git」和「跑之前提交」互相冲突。

**要用户定的，和 main agent 的倾向**（讨论中，一条都没拍板）：
1. 通用规则管「交给别的 agent 的活」这一整类，自己的 subagent 和别的 harness 的 worker 用同一套；herdr 的命令留给 herdr 那个 skill（不是本仓库的），哪个 harness、哪个模型留给用户和项目。倾向：是。
2. 谁定用哪种 worker 和模型：规则写「用户定；没说而活又大时问一句」，不出现模型名。倾向：是。
3. 「给人读的留在主对话」是只对 Codex，还是对所有派出去的（Opus subagent 也不写报告页）。
4. 派出去的实验，跑之前那次提交由谁、什么时候做。
5. 上限 8 个是不是所有种类合计。倾向：是。
6. 病人数据那一句要不要把「用户派的别的 harness 的 worker」写进去，还是留给各项目。
7. `subagents.md` 重写后放哪：留在指针后面，还是把短的核心放回通用块。

## 用户看过简报后说的（2026-11-30 夜）

原话（语音输入，明显的错字已改；两处没听清的照录并标出）：

- 「给人读的留在主对话，实际上我指的是留给 Claude Code，然后用 opus5.5 或以上的模型。因为 codex，也就是 OpenAI 的模型太不说人话了，我没法跟他沟通，而且他产出的那些文本叙述都非常不可读，然后画的图也没有品味。所以我才会说给人读的那些东西，然后再读出对话〔没听清，照录〕，这里指的是 Claude Code。还有一点，现在我们把 antigravity agy 也加进来了，Agy 的品味也是 Opus 5.5 级别的，所以它也可以胜任给人读的这份工作。但是 Codex 系列即使最高级别的 Astra 模型都不能胜任给人读的工作（报告、论文、图，尤其主图）。这个是我的本意。」
- 「现在 agy 也进来了，agy 也可以作为 orchestrator 的主对话，Claude Code 也是可以作为 orchestrate 的主对话。但是 Codex 一般会作为 worker，因为 openai 模型 astra/sol 的特性，使得他非常的不可读，经常说一些人类听不懂难以理解的话。但是如果给他明确的任务和边界，他又做得非常好，甚至有时候做得比 AGY 的 neon 好。」
- 「另外还需要注意一点，就是这种模型可能会经常迭代，过个一个月，就会有新的模型出来。」
- 「关闭的话，一般是先 Ctrl+D 关掉 harness，然后再关 tab。」
- 「还有一点，你要怎么设计一个和 worker 沟通交流的方法，或者说怎么去监控他有没有做完？有什么反馈，有什么你要去跟他说的话之类的，这一套沟通交流的通道。」
- 「但是我这里你又搞不进去〔没听清，照录〕，你不要讲通用规则了。你说通用规则，我根本就不知道是 common 还是 Reference 里的某一个文件。」

main agent 据此改的理解（简报里「要用户定的」第 3 条有了答案，另外几条的前提也变了）：

- 「给人读的」这条线划在模型上，不划在主对话和派出去的之间：能做的是 Claude Code（Opus 5.5 或以上）和 agy；Codex 不做，最高一级也不做。
- 谁当主对话：Claude Code 或 agy；Codex 一般当 worker，任务和边界给清楚时它做得很好。
- 这些判断跟着模型换代走，一个月就可能变，所以规则文字里不能把模型名写成规则本身，要写成带日期、可以改的事实。
- 关 worker：先 Ctrl+D 退出 harness，再关 tab。
- 要设计的一块：和 worker 之间的沟通通道（怎么知道它做完了、它怎么反馈、main agent 怎么对它说话）。
- 和用户说话时不说「通用规则」，每次说出是哪个文件：`common.md`（通用块）还是 `references/` 下的哪一份。

## 沟通通道：用户接着说的，和已有的那套设计（2026-11-30 夜，讨论中，没拍板）

用户：「还有很多东西要定，包括 worker 在哪里工作，哪个路径下工作。监控的话，是一个 work 一个监控，还是统一一个监控？因为要考虑到有多个 work，可能有一些先返回，有些后返回，还有要返工、要沟通的情况。如果输出太长的话，就没法通过herdr去获得就必须要让他写到文件里面。然后具体沟通怎么去实现。但是我记得我们之前有设计一套派发 sub agent 和主 Agent 沟通的策略，有一套通用的+定制的沟通的机制。」

用户记得的那套是 2026-11-01 给各 skill 定的交接标准（spec `docs/specs/20261101-skills-handoff-standard-spec.md`，现行说法在 `docs/design-principles.md` §1、§6）。用户：「应该是就在我们的reference里面的呀」，随后说明意思：「就是指docs/specs/20261101-skills-handoff-standard-spec.md 对应在skills里的理念和思路。有在HWW中体现吗？」（main agent 中间一度把这句话读成「那套就是 how-we-work 的 `references/subagents.md` 加项目约定文件」，读错了。）

main agent 逐条对照的结果（`how-we-work/references/subagents.md` 和通用块 `common.md`）：

| 交接标准里的想法 | how-we-work 里有没有 |
|---|---|
| 任务说明必有三样：交回什么、能失败的完成条件、subagent 读不到的规矩（只派一层、不碰 git、做不完说什么） | 有，`subagents.md` *The brief* |
| 接手的一方必须看的东西写进完成条件 | 有，同一条 |
| 输入给路径；只能写一个文件夹；一样东西一个写的人 | 有，*The brief*、*One writer per file* |
| 它的汇报只是线索 | 有，*Its report is a lead* |
| 状态在文件里，不在对话里 | 只在通用块的原则里有一句；`subagents.md` 里任务说明和汇报都当成一段话，没说落成文件 |
| 任务说明按读者分两处：给 main agent 的派发说明，给 subagent 读的任务文件 | 没有 |
| 下一轮恢复原来的那个；恢复不了就派新的，给同一份任务文件和记录 | 没有 |
| 其余按任务写，怎么做交给接手的一方 | 没有明说 |
| 攒到停顿处一条消息问用户，等不了的立刻提醒 | 只在 `unattended.md` 里有 |

结论：核心的契约搬过来了，三样没搬：落成文件、按读者分两处、恢复原会话。两个项目给 Codex worker 自己摸索出来的 `TASK.md`、结果文件、「崩溃后续跑而不是重开」，正是这三样。

main agent 的方向（没拍板）：把这三样补进 `references/subagents.md`，再加交接标准本身也没有的「中间」（worker 的身份、途中的进度、怎么知道做完、几个同时跑、收尾）；项目自己的选择留在各项目的 `docs/conventions/subagents.md`。

## 用户定了的（2026-12-01 凌晨）

记在 `docs/decisions/202612.md`：D20261201-1（how-we-work 里不再提病人数据，已改）；D20261201-2（跑之前的提交仍只归主对话；几套常用的派法不带日期，派之前问用户用哪一套；终端状态和文件并用）。上面「2026-11-30 夜」各节里有几段其实写在 12-01 零点以后。

herdr 的「integration」（用户问的那个钩子）：本机一个都没装（`herdr integration status`）。按 herdr 0.9.5 的文档，Claude Code 和 Codex 的 integration 报的是会话标识，用来在 herdr 的服务重启后恢复会话；它们的状态（空闲、在干活、做完、卡住）仍然是 herdr 读屏幕判断的，装了也不变。装不装是用户的机器配置，没有动。

## 整套设计（2026-12-01 白天，main agent 提的，没拍板）

> 2026-12-01：用户没有接受这一节的表和「每种主对话一套默认」，见下一节「用户：默认用 harness 自带的 subagent；把混在一起的拆开」。九条里各条的内容仍是材料。

### 用户这次说的

main agent 问四套派法（自己的 subagent 同级、降一级、Codex worker、agy worker）对不对，用户：

- 「还有一种情况就是agy主agent，然后会派同级的sub agent。我感觉你这套就是几套常用的方案，需要分清楚：什么作为 harness、什么作为主模型，这个是确定的嘛？因为我在打开一个项目的时候，这些就已经确定了。至于具体用哪个 sub agent 和哪个 worker，是可以问一嘴的。你把整套方案都全面地优化设计一下，因为现在我觉得你不是很清楚，没达到我想要的程度。」（原话里的「哈纳斯」是语音输入，记作 harness。）
- 「然后按照我们三原则来 design principle + writing for agents + doctor prompt-audit」
- 「另外有一点，我不是很希望会阻塞任务的进行，有时候如果我没有回的话，就是做的默认一套。还有一点我刚才想到了，agy 和 codex 一般不会遇到 token 用量的限制，大部分情况下是 Claude Code 那边会遇到用量紧张，所以会派其他的 worker」（原话里的「排」是语音输入，记作「派」。）

这几句细化了 D20261201-2 的第 2 点（「派之前问用户一句」）：问不能挡住活，用户没回就按默认的一套走。第 1 点（跑之前的提交归主对话）和第 3 点（终端状态和文件并用）不变。

### 这次查的两件事实

- agy 当主对话（`agy --help`、`agy models`，2026-12-01）：有分级的模型（Gemini 4 Neon / Carbon / Hydrogen，也能选 Claude Opus 5.5、Sonnet 5.5）。它派自己的同级 subagent 是用户说的。它经 herdr 派别的 harness 当 worker：它在 herdr 的 pane 里有 shell，原理上可以，实际没有用过的记录，**未确认**。
- herdr 的 `SKILL.md`（已安装的版本）有三处和设计有关：(a) 「Antigravity and Grok can be idle while background tasks or subagents keep running, so a settled-state wait is not proof those jobs have finished」，所以终端状态停了不等于做完；(b) 读屏读不全时才让对方写文件，「do not request file output in the initial prompt」，和我们的做法方向相反；(c) 不关不是自己开的 tab，blocked 时先读屏再发键。

### 想法

派活分两层。**第一层在打开会话时就定了，不问**：主对话是哪个 harness、哪个主模型。**第二层每次派活时定**：这份活交给谁。交给谁只有三种：自己的 subagent（同级）、自己的 subagent（降一级）、别的 harness 的 worker（经 herdr）。每种主对话有一套默认；main agent 派之前用一行说出交给谁、为什么，然后直接派，不等回答；用户说换就换，说过的话在这场会话里一直算数。

派出去以后的事只有一套，不管交给谁：留在主对话的事、任务文件、第一句话、途中、交回、验收、返工、收。

### 第一层和第二层的表

| 主对话（打开时已定） | 用量 | 默认交给谁 | 用户点名时 |
|---|---|---|---|
| Claude Code | 会紧 | 边界清楚的执行活（代码、跑卡、数据、表、排查）→ Codex worker；给人读的 → 主模型够格时留在主对话自己做，不够格时 → agy worker；调研、第二意见 → agy worker；起一个 worker 不值当的小活（读几个文件、小检查）→ 自己的 subagent 降一级 | 自己的 subagent 同级（用量足时） |
| agy | 基本不受限 | 自己的 subagent 同级 | Codex worker（未确认 agy 经 herdr 派过没有） |
| Codex（ceus 是这样用的） | 基本不受限 | 自己的 subagent | 给人读的东西不在这里出：用户在这种会话里怎么处理，未确认 |

主模型在表里起两个作用：「同级」「降一级」是相对它说的；主对话自己能不能做给人读的东西也看它（Claude Code 开在 Opus 5.5 以下时不能）。

谁能做给人读的东西（报告、论文、图，尤其主图）：Claude Code 上 Opus 5.5 或以上的模型，和 agy；Codex 不做，最高一级也不做。这一行跟着模型换代改，由用户一句话改。

默认的一套写在哪：项目的 `docs/conventions/subagents.md` 写了默认就用项目的（hc_deduction、diffusion 已经写了「Codex worker 是默认执行者」）；没写就用 `references/subagents.md` 里上面这张表。同时在跑的合计最多 8 个，各种都算。

以上表里的默认、「说过的话整场会话算数」、无人值守时同样按默认走，都是 main agent 提的。

### 派出去以后的一套（写进 `references/subagents.md`，对哪种主对话、哪种接手方都成立）

1. **留在主对话的。** 读这类工作的参考资料和项目约定（任务文件要靠它写）；提交，包括跑之前那一次；记录；开场同步；问用户；验收；把结果转述给用户。给人读的东西，接手方做不了的就留下。
2. **交给谁。** 上面的表，一行说明后就派。
3. **任务文件。** 交给 worker 的一律有；交给自己的 subagent 的，活不止一来一回（会返工、要跑东西）时有，一次性的读和小检查写在派发的那段话里。放在接手方只许写的那个文件夹里。里面有：目标和为什么；输入的路径；已经定了的和不在范围内的；这类工作的参考资料和项目约定里这份活必须做到的那几句（照抄，因为 worker 读长文件会被截断，代价正落在任务文件没复述的部分）；交回什么、写在哪个文件；能失败的完成条件；要停下来的地方；它别处读不到的几句（你是 subagent：不跑开场、不碰 git、不再派 agent、只写这个文件夹；任务没说死的自己定并写进汇报；实在定不了，写 `BLOCKED.md` 停下）。
4. **第一句话。** 发给 worker 的第一句只有三件事：你是这个项目 main agent 的 subagent，跳过 `AGENTS.md` 的开场；读哪份任务文件；只写哪个文件夹。依据：71 个 Codex worker 里第一句写明身份的只有 2 个，这 2 个是仅有的没碰开场同步的；样本小，是目前最好的线索，下一次真实派发时要再看。
5. **途中。** 每个接手方做完时主对话各自被叫回，不用一条命令依次等几个；等待断了就重挂。主对话接着做自己的事，第一份产出出来就看。显示卡住时先读它的屏幕再发任何键。
6. **交回。** 终端里只回一两行：做完还是卡住，结果文件的路径。内容在结果文件里。**做完 = 终端状态停了，并且结果文件在**（agy 后台还在跑时也会显示空闲）。主对话对它说的话也一样：短的直接发，长的写成它文件夹里的文件，发路径。
7. **验收。** 派之前和回来后各一次 `git status`；完成条件由主对话自己核对；结果文件整份读完再转述，转述时带上它写的限定；它的汇报是线索。
8. **返工和中断。** 回原来的会话；会话没了就恢复那个会话；恢复不了才开新的，给同一份任务文件和它留下的记录。
9. **收。** 验收通过的同一步里关掉：先退出 harness（Ctrl+D），再关 tab；只关主对话自己开的。

### 跑之前的提交（D20261201-2 第 1 点）放进流程里是什么样

任务文件里写一处停：代码写好、小样跑通，回一行「可以跑了」。主对话把它文件夹里的代码提交（这次提交只是存档，不是审查，审查在验收），回一句「跑」。代码在派之前就有的（只让它跑），派之前提交，不设这处停。8 个 worker 同时跑时主对话会多被叫回 8 次，每次是一条提交加一句话；几个同时到的并成一次提交。代价是有的，换来的是 hc 11-27 那 16 个目录、Claude Code 那 19 个 subagent 缺的东西：跑的是哪份代码。

### 拿真事走一遍：hc_deduction 11-27（8 个 Codex worker，46 个目录没提交）

按这套：主对话是 Claude Code，项目约定写了默认 Codex worker，main agent 说一行「8 个实验交给 Codex worker（项目默认）」就派。派之前它自己读 experiments 参考（当时写的是「worker 自读」，自己没读），所以任务文件里有「跑之前提交」对应的那处停、有运行记录和服务器清场那几句（当时被截掉、3 个 worker 漏了）。第一句话写明身份，worker 不跑开场同步（当时 26 个全跑了）。每个 worker 到「可以跑了」停一下，主对话提交再放行。做完回一行加结果文件，主对话读完整份再对用户说，验收过就 Ctrl+D、关 tab。当时出的四件事（没读参考、没提交、跑了开场、tab 没关）各落在第 1、3、4、9 条上。

agy 当主对话派同级 subagent 的情况：第一层是 agy，默认就是自己的同级 subagent，不用起 worker，第 3 到 9 条照用（任务文件按第 3 条看活的大小，第 4 条的第一句话只对 worker）。

### 各放在哪个文件

- `how-we-work/common.md`：*Subagents* 三句改成两种都管，并说留在主对话的是什么；*Plain names* 的角色里加 worker（别的 harness 里由 main agent 启动的 subagent）；*When to read what* 里「Sending a subagent」那一行改成把活交给别的 agent。
- `how-we-work/references/subagents.md`：上面的表和九条，去掉写死的 `sonnet`、`luna`。文件名不改（各项目的约定文件跟着这个名字）。
- 项目的 `docs/conventions/subagents.md`：默认交给谁、模型和启动命令、任务文件夹放哪、登记表。hc_deduction 和 diffusion 各写了一遍的通用部分，发布后对账时删掉。
- herdr 这个 skill：命令和状态。不是本仓库的，不抄进来。

### 对照三原则

- 设计原则：合的地方：状态在文件里、一样东西一个写的人（§1）；共有的形状定一次、其余按活写（§3）；给接手方的是背景和必须成立的，怎么做归它（§4）；用现成的 herdr 命令，不另写派发脚本（§3 *Orchestrate, don't absorb*）；设置只为用户要选的东西：项目默认加当次改口（§3）。不合的两处，都是有意的：herdr 的 skill 说第一次不要让对方写文件，我们让结果一律落文件（用户定的，读屏一屏之外读不全）；表里出现一个模型门槛「Opus 5.5 或以上」，是用户的原话，main agent 此前自己定的「规则里不出现模型名」对这一行不成立。
- writing-for-agents：`common.md` 里只留每一轮都要的三句和一个指针，九条在指针后面；每条写要成立的事，不写命令；「不碰 git」这类写成它该做什么（写好先报）。
- prompt-audit（原文 `github.com/anthropics/skills` 的 `skills/claude-api/shared/prompt-audit.md`，2026-12-01 取来整份读过；第一稿这一条只凭设计原则 §4 转述的一句写的，已换掉）。它对这套设计说的：
  - **只有作者知道的留下**（Step 3、保留清单第 1 条）：谁能做给人读的东西和为什么、留在主对话的是什么、做完的判据，都是查不到的背景，留。herdr 的命令、各 harness 的模型名查得到，不进 `references/subagents.md`。
  - **写死的模型名会悄悄过时**（Group 2，*Volatile specifics*、*History narratives*）：支持去掉 `sonnet`、`luna`。「Opus 5.5 或以上」这一处仍然违反这条，留下的理由是它带着用户给的原因（Codex 的文字难读、图没有品味），是质量线而不是配置；这是有意的例外，用户定。
  - **选项菜单冲淡规则，写一个默认加一个出口**（Group 2，*Time-sensitive content*）：和用户说的「没回就按默认的一套」是同一件事。所以表里每种主对话只有一套默认，用户点名是出口，不写成四选一。
  - **一串「不要」**（1c、1e，保留清单第 5 条）：给接手方的那几句（不跑开场、不碰 git、不再派 agent、只写一个文件夹）每一句对应的失误都在现在的模型上重现过，留；各配上正面的说法（代码写好先报、由主对话提交）。
  - **一次事故一条补丁**（1d，*Patch accretion*）和**只帮到一场会话的规则**（Group 2，*The recency trap*）：九条不能写成九个事故的补丁。它们的共同原因是两个：接手方不知道自己的身份和边界；交出去以后主对话该做的没有写成「仍归主对话」。起草时每条从这两个原因写，事故和数字留在这张 issue，不进参考资料。
  - **条目墙把规则和理由拆开**（1c）：行为上的要求写成带「因为」的句子，表只用来放查的东西（那张谁派给谁的表）。
  - **能用代码管住的不靠文字**（1d，*Unenforced instructions*）：第一句话写明身份只有 2 例支持。下一次真实派发如果挡不住 worker 跑开场同步，后手是让 `hww.py sync` 自己认出它是被派出来的（派发时带一个环境变量）然后不做事。现在不做。

### 没做的

没有给派发写脚本；两个项目自己的登记表和范围检查脚本留在项目里。会话标识的登记（崩溃后恢复用）一次都没用上过，不进 `references/subagents.md`，等 herdr 的 integration 装不装定了再看。

## 用户：默认用 harness 自带的 subagent；把混在一起的拆开（2026-12-01）

用户看过上一节的表后：「也不对，我其实现在想不太好怎么具体去用。默认还是和 harness 同一套，用 harness 自带的那个 sub agent。因为他这样是原生的工作最衔接的时候，一般都是用这个。然后除非我指定说subagent用 codex/agy worker 来做。我现在其实觉得，很多东西混在一起，很多问题，搞得很庞大，很难去梳理。你帮我梳理开来」（原话里的「哈勒斯」是语音输入，记作 harness。）

定了的（用户定的）：交给谁不用表。默认是主对话所在 harness 自带的 subagent；只有用户点名时才用 Codex 或 agy 的 worker。这取代 D20261201-2 第 2 点的「几套常用的派法、派之前问一句」和上一节的表。

main agent 据此把这张 issue 拆成互不依赖的四件（没拍板，等用户看）：

1. **交给谁。** 上面这一句，定了。
2. **写死的模型名。** `references/subagents.md` 里的 `sonnet`、`luna` 去掉。
3. **交出去以后，主对话该做的事掉了。** 对自带的 subagent 和 worker 都成立，代价最大：没读那类工作的参考资料、跑之前没提交（D20261201-2 第 1 点已定归主对话）、转述时丢限定。
4. **worker 这条通道。** 只在用户点名 worker 时用到：任务文件、第一句话、怎么知道做完、结果落文件、返工、关 tab，以及 Codex 不做给人读的东西。hc_deduction 和 diffusion 各自的约定文件里已经写了一套。

### 两个词各指一件事（2026-12-01，main agent 提的定义，没拍板）

用户：「我们还可能要区分一下，到底什么时候用 subagent，什么时候用 worker。你懂吧，就是用一个专有名词指代一件事情或者一个东西。不然的话，整一个都混在一起了」

main agent 提的定义，按「怎么启动的」分，不按牌子分：

- **subagent**：主对话用所在 harness 自带的功能派出的 agent。和主对话在同一个 harness 里，结果直接回到主对话。默认用它。
- **worker**：主对话经 herdr 在另一个 tab 里启动的一个独立的 harness 会话。只在用户点名时用，靠终端和文件来往。

两个都管的规则写「subagent 或 worker」，不造第三个词。此前 main agent 写过「worker 是 subagent 的一种」「对 worker 说你是 subagent」，和这个分法冲突，作废。

用户（2026-12-01）对边界的回答：「A 经由herdr去操作的都是worker。但有一个问题就是，我有时候会说你派个 Agent，那 Agent 和这几个的区别是什么？」

- 定了的（用户定的）：经 herdr 操作的都是 worker，同一个牌子的 harness 也算。上面两条定义随之成立。
- 「agent」（main agent 的回答，告诉了用户）：它是总称，main agent、subagent、worker 都是 agent，不是第三种东西。用户说「派个 agent」而没点名时，按默认就是 subagent；点了 Codex、agy、herdr 或 worker 的，是 worker。规则文字里说被派出去的一方时不单用「agent」。

用户（2026-12-01）看过「你说的 / 我理解成 / 我做什么」那张对照后：「可以，我觉得这样是合理的。主对话这边一般都是 main agent、main thread、主对话或者对话框。」

- 定了的（用户采纳了 main agent 的建议）：没点名的「派个 agent」是 subagent；点了 Codex、agy、herdr 或 worker 的是 worker；两个词不混用；有两种读法时 main agent 说一行按哪种理解的就照做。
- 用户说的 main agent、main thread、主对话、对话框，指的都是 main agent。

## 现状（2026-12-01 下午；接着做时先读这一节）

上面各节是讨论的经过。现在成立的只有这些，都只记在这里和决定记录里，`how-we-work/` 一个字没改（用户：「现在还没到直接去改 common 的时候。你先在 issue 里把我们刚才说的那些内容或者名称都整理规范清楚，这样的话，到时候查 issue 一查就清楚了」）：

**词（D20261201-3）**

| 词 | 指什么 |
|---|---|
| main agent | 用户对话的那一方；用户也叫它 main thread、主对话、对话框 |
| subagent | main agent 用所在 harness 自带的功能派出的 |
| worker | main agent 经 Herdr 启动的独立的 harness 会话，同牌子的也算 |
| agent | 总称；没点名的「派个 agent」指 subagent |

**名字的写法（D20261201-4）**：harness 写全称：Claude Code、Antigravity、Codex、Herdr。简称只在指命令时用代码体：`agy`、`codex`、`herdr`。用户口头说的 agy 就是 Antigravity。这一节以上的旧文字不回头改。

**交给谁（D20261201-3）**：默认 subagent；用户点名才用 worker；派之前不问。

**跑实验和提交不挂钩（D20261201-5）**：一次运行不要求对应某个提交，开跑前不用提交；提交照 `how-we-work/common.md` *Git* 的里程碑走。说得清跑的是什么，靠实验自己整理好，那是实验参考管的事。subagent 和 worker 的规矩里不出现「提交」，也不替别的参考资料讲它们管的事。D20261201-2 第 1 点（跑之前的提交归谁）作废。

**此前定的、仍然成立的（D20261201-2 第 3 点）**：终端状态和文件并用。**用户说过的**：给人读的东西由 Claude Code（Opus 5.5 或以上）或 Antigravity 做，Codex 不做；关 worker 先 Ctrl+D 再关 tab。

**写进 `how-we-work/` 的（2026-12-01 傍晚，D20261201-6；已提交，未发布，通用块 `rev 2026-12-01.2`）：**

1. `how-we-work/common.md` *Plain names*：角色写成 subagent (worker)，定义 worker，说明同级；没点名的 agent 是 subagent。
2. `how-we-work/common.md` *Subagents*：四句变两句（交给谁；不再派 agent、不碰 git、提交和记录和同步归 main agent）。「subagent 有什么用」「汇报只是线索」两句删了。
3. `how-we-work/common.md` 开场括号和 *When to read what* 一行写成 subagent (worker)。
4. `how-we-work/references/subagents.md`：去掉 `sonnet`、`luna`，删「What it is for」一条。
5. `how-we-work/references/experiments.md` *Run records*：删「跑之前提交」一条；开头一句去掉 `committed`。

**没有做、也不打算加的：** 「整套设计」一节的九条。任务说明里指明这类工作归哪份参考资料管，`references/subagents.md` 的 *The brief* 本来就有。

**留着的：**

- worker 怎么启动、怎么盯、怎么关：在 Herdr 的 skill 和项目的约定文件里（hc_deduction、diffusion 各有一套）。how-we-work 里只有定义。真用出问题再开新的一张。
- （2026-12-01 晚，D20261201-15）`references/subagents.md` 整份按三原则过了一遍，去掉和通用块重复的句子，五条变三条。
- （2026-12-01 晚，D20261201-7）实验参考里剩下三处和提交挂钩的地方也去掉了：示例的 `repo_commit`、`repo_dirty` 两个字段，「Committed before the run …」和「committed first, so the hash …」。用户：「我不知道为什么你要死扣着这个结果前的提交……我们之前好像讨论过呀，我说我没给你答复吗？」
- （2026-12-01 晚，D20261201-8）`references/subagents.md` 里「A subagent runs on the session's model」删了；「最多 8 个」只留数字：subagent (worker) 合计 8 个，没有「小检查到 10 个」的例外，没有理由那半句（D20261201-9）。
- （2026-12-01 晚，D20261201-10 到 -14）从这张 issue 带出来的另外几处：`references/subagents.md` 去掉「主线优先用用量」；各份参考里不再按当时的用量定规矩，提示不带日期和「见过几次」。原则是用户说的：交付的是整体，不带历史和中间状态。`docs/design-principles.md` 里相反的七处随后同步了（D20261201-16）。
- 三原则过一遍时看到、没动的：`docs/design-principles.md`（上游）§4 的角色仍是三个，§1 仍有 `sonnet`、`luna`。
- 发布后对账：hc_deduction 和 diffusion 约定文件里和这次改动重复或相反的句子（它们写了「跑之前提交」的做法没有，要看）；三个项目各自「subagent 用 Opus」的记忆不受影响。

不再成立的：「整套设计」一节的表和「每种主对话一套默认」；「worker 是 subagent 的一种」。

### 用户对「跑之前提交」和 harness 名字写法的两个问题（2026-12-01 下午，讨论中，没拍板）

用户：「还有一点，为什么跑之前一定要提交呢？这点是从哪里定的？你觉得要保留吗？因为我感觉提交这个东西就直接是交给 commit at milestone，而不是说你一个小任务跑之前都要提交一次，那 commit 不就爆炸了吗？所以你觉得在worker或者sub agent这里提到提交合适吗？我觉得不合适。还有一点就是你对外agy其实指的是antigravity,因为我觉得你现在写的就不统一，有时候写的是简称，有时候写的是全称，然后首字母大写的.你这个也得规范一下：如果都用，要么都用简称（比方说 claude code, agy, codex 都是小写的），要么就是全称 Claude Code, Antigravity, Codex.」（「work」「全程」是语音输入，记作 worker、全称。）

main agent 查到的出处：`how-we-work/references/experiments.md` *Run records*：「Commit before a run whose result will be reported or compared, however small the change (stricter than the block's milestones …)」。它从 how-we-work 第一版（提交 `f928602`）就在，来源是一次事故（一个项目只能把早期一次运行用的模型写成「推测，无书面证据」，见 `docs/how-we-work-sources.md` *Run records*），不是用户的话。D20261201-2 第 1 点的「1A」是在这条规则存在的前提下选了谁来提交，用户没有选过这条规则本身。

main agent 的看法（告诉了用户，没拍板）：目的要留，手段换掉。目的是事后说得出一次要汇报或比较的运行跑的是哪份代码。提交是做到这件事的重办法；运行记录里本来就有 `repo_commit` 和 `repo_dirty`，工作区有没提交的改动时把那份差异存进这次运行的输出文件夹，同样说得清，提交照通用块的里程碑走。这样 subagent 或 worker 的规矩里不用提提交，「不碰 git」和「跑之前先提交」的冲突也就没有了，D20261201-2 第 1 点和「现状」一节第 3 件里的那处停随之取消。两处用提交的哈希证明「先于结果」的地方（开跑前写下什么算数、留出集冻结）是另一件事，次数少，留着。

harness 名字的写法：main agent 建议全称（Claude Code、Antigravity、Codex、Herdr），简称只在指命令时用代码体（`agy`、`codex`、`herdr`）。等用户选。

用户的回答（2026-12-01 下午）：「1. 运行记录存下差异，提交照里程碑走。这句话你说明白点，我根本就好像不太读得懂什么意思。你是在绕还是在用一些很奇怪的词语？然后提交，你觉得要在这里讲吗？没必要在这边提到吧？就这个字眼就不应该出现吧？ 2. 按照你的方案」

- 名字的写法定了（用户采纳了 main agent 的建议）：全称，见「现状」一节和 D20261201-4。
- 「跑之前提交」：main agent 那句话没说清楚，用白话重讲了一遍，等用户看。用户的意思之一已经清楚：subagent 和 worker 的规矩里不出现「提交」这个词。

用户（2026-12-01 下午），在 main agent 用白话重讲「脚本启动时把没提交的改动存成文件」之后：「我不是很懂，为什么跑实验或者运行这一次，一定要把跟提交 commit 提交号相关的内容都弄上？不相关也没关系啊，只要咱们在验证里面做好整理就行了。而且，做好整理是他本分的事情，你又在其他地方指指点点的，这算啥呀？」

main agent 的理解，告诉了用户：(1) 运行和提交不挂钩，连「存差异」这个替代办法也不要；(2) 说得清跑的是什么是实验自己整理的本分，归实验参考；讲派活的地方不去讲它。记作 D20261201-5，「现状」一节已照此改。

用户紧接着：「你解决问题完全就是不根本的，你要从根本去考虑」

main agent 退回去想的（告诉了用户，没拍板）：这一天的三次返工是同一个毛病：把现有的规则当成既定的，两条撞了就再加一个机关去调和（一张默认表、一处等提交的停、一个存差异的脚本），没有先问那条规则该不该在。从根上看，把活交出去只多出三件事：交给谁；接手的一方拿到背景（目标、写在哪、这类工作归哪份参考资料管）；回来的东西 main agent 自己核对。别的（提交、运行记录、收尾、结论怎么说）各有自己的家，谁做都照那里的，讲派活的地方不重讲。照这个看，这张 issue 的结果主要是定两个词、一句默认和删掉几句，不是新写九条。

### 五处改法给用户看之后（2026-12-01 傍晚，讨论中，`how-we-work/` 没动）

用户同意「定两个词和一句默认，删几句，不新写」的方向（「你刚才说的那几点都是OK的，我同意。你看一下怎么解决，怎么去优化.」），并指出 main agent 那句「按……来收」的问法不对：「什么叫做"来收"？让我决定就做决定了吗？」main agent 的理解：方向同意不等于文字定了，具体方案由 main agent 做出来给用户看。

main agent 给了五处改法（`common.md` *Plain names*、*Subagents*、开场括号和 *When to read what* 一行；`references/subagents.md` 删模型名和重复的两句、加一句对 worker 同样成立；`references/experiments.md` 拿掉「跑之前提交」）。用户：

- 「「派个 agent」「让 Codex 做」这种我感觉就用英文就好了，不然的话加个中文很奇怪，而且也不是特殊的中文触发词。」
- 「还有一点，sub agent 这个概念harness本身就理解，你去说明它有什么用，要不要去掉？跟我讨论。」
- 「5 你这个是不是改成了一个负面的论述？Write for agent 包括 prompt audit的要求是正面的描述吧」

main agent 答了三点（例子连同中文短语去掉、只定义 worker；「subagent 有什么用」和「汇报只是线索」两句倾向删；第 5 处整条删掉、理由并进那一节开头一句）。用户：

- 「我觉得在一开始就要讲清楚，subagent 和 worker 就是同级的。我现在感觉你可以把它分开了，导致你的文本利用率不高. 直接subagent (worker)这样不就行了吗？他们本来就是同级的呀.」（「沃克」是语音输入，记作 worker。）
- 「删」（答的是那两句去不去掉。）
- 「runs/<YYYYMMDD-HHMM>.json 这个json要进git吗？评估一下」

main agent 据此的理解：两个词仍各指各的东西（怎么启动的不同），但地位相同、规矩相同；开头说一次，之后写「subagent (worker)」，不逐句写「subagent or a worker」。运行记录进不进 git 的评估（告诉了用户，没拍板）：进，它是小文本，是 `outputs/`（不进 git）被清掉以后唯一留下的凭据，随下一次里程碑提交一起进去，不为它单独提交；`references/experiments.md` 里同一件事说了三处（目录说明、「Git holds …」一段、*Run records* 开头的 `committed`），第三处那个词最容易被读成「跑一次提交一次」，去掉。

## 调研材料放在哪（2026-11-30 分好）

这张 issue 的材料都在 `archive/20261201/20261130-how-we-work-other-harness-as-subagent-reference/`（不入 git），先看里面的 `sources.md`：它列出每个文件是什么。四份纵向报告整份搬进了各自的 issue；五份横向报告按小节摘了和本张有关的部分（`from-agy-*.md`），原件留在 `archive/20261201/20261130-how-we-work-real-use-problems-reference/`。

