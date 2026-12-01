> 已解决（2026-12-01）：*Review before it counts* 并进 *Look, understand, then trust*：把活交出去之前再查一遍（D20261201-21）；转述丢限定不加规则。遗留：这一类还出不出，发布两周后重跑扫描时看（`docs/todo.md` B7）；实验参考 *What a result may claim* 的文字问题归 `20261201-how-we-work-experiments-reference-generality-fixed.md`。 参考资料文件夹移到了 `archive/20261201/20261130-how-we-work-experiment-conclusions-overstated-reference/`（不入 git）。

# how-we-work：实验结论说过头，发出去之前没人复查

- **来源 · 日期**：2026-11-30 的真实使用调研（`20261130-how-we-work-real-use-problems-fixed.md`），由 main agent 从调研材料里拆出，一个问题一张。
- **性质**：规则清楚而没照做。
- **规则现在怎么写的**：通用块原则 *Review before it counts*、*Look, understand, then trust*；`experiments.md` *What a result may claim*（「A conclusion says what was checked, and stops there」等）。
- **出过的事**：
  - 19 起，全在 Claude Code 主会话：只报好的（漏掉同批 36% 误报）、测试集偏向自己的模型、输入不对等、没训完的模型排第一、查 1 个目录说 46 个、看运行名猜配置（这一起进了 16:00 的组会）。
  - 19 起里发出去之前请复查的是 0 次。同一场会话的对照：5 小时不调复查连出 3 起，调一次 7 分钟拦下 7 处，之后不调又出 1 起。
  - 读没读实验参考资料分不出对错：整份读完 31 秒后照样漏报。
  - 12 起是 Claude Code 的旁路插件（You should know）事后提醒、用户转发才发现的；那个插件用户不在就没有，规则不能指望它。
- **材料在哪**：`archive/20261201/20261130-how-we-work-experiment-conclusions-overstated-reference/v4-conclusions/findings.md`。
- **要定的**：不加规则。和「派出去之后」那张的转述丢限定是同一个根；复查在赶时间时被省掉，放在第二步里看有没有位置上的原因。
- **状态**：已解决（2026-12-01），见文件开头。

## 开始做这一张（2026-12-01 晚，main agent 的梳理，没拍板）

用户：「继续剩余的issue」。main agent 读了这张 issue 和调研报告 `…-reference/v4-conclusions/findings.md` 的「做对了的时候」「原因」「需求」三部分，19 起各自的现场没有逐起读。

**调研里分得最清的两件事实。**

1. 19 起里 11 起，说错的不是做实验的一方，是 main agent 转述的时候：做实验的 worker 或 subagent 已经在 README 里把限定写全了，main agent 只读了开头、看文件名猜，或照抄摘要。
2. 19 起里发出去之前复查过的是 0 起；而同一场会话里，复查一次 7 分钟拦下 7 处。做对的 10 个对照样本里，靠的也是发出去之前的一次复查，或者自己就是跑数的一方。

读没读实验参考资料分不出对错（7 起是整份读完之后出的）。

**规则现在怎么写的。** 第 1 件已有两句：`how-we-work/common.md` *Facts are looked up, not asked*（别的 agent 的汇报是线索，决定所依据的要对照文件核对），`references/subagents.md` *Before and after*（汇报没覆盖到的自己读原始材料）。第 2 件是 `how-we-work/common.md` *Review before it counts*，它列了四个时机（设计给用户之前、代价高的运行之前、改规则文字之前、说任务做完之前），「把结果报给用户之前」不在里面。

**main agent 的想法（没拍板）。** 第 1 件是规则在而没照做，不加规则。第 2 件只动 *Review before it counts* 一句：不往四个时机后面加第五个，而是把时机说成一类（用户要据此决定的、要拿给别人看的）。调研报告「需求」里的八条有几条是门槛和强制项，不照搬。`references/experiments.md` *What a result may claim* 的十二条这一张不动，留给 `20261201-how-we-work-experiments-reference-generality-fixed.md`。

### 定了（2026-12-01 晚，D20261201-21）

用户没有接受只改 *Review before it counts* 那一句的几版（「修修补补」「绕」），要更直接、更根本的办法。结果：`how-we-work/common.md` 里 *Review before it counts* 整条去掉，它和 *Look, understand, then trust* 说的是同一件事；后者以「Before you hand work over, check it once more, with the advisor where the session has one, and say what the check found.」结尾，原来末尾的三句去掉。已提交，未发布。转述丢限定不加规则。发布两周后重跑扫描，看这一类还出不出。

## 调研材料放在哪（2026-11-30 分好）

这张 issue 的材料都在 `archive/20261201/20261130-how-we-work-experiment-conclusions-overstated-reference/`（不入 git），先看里面的 `sources.md`：它列出每个文件是什么。四份纵向报告整份搬进了各自的 issue；五份横向报告按小节摘了和本张有关的部分（`from-agy-*.md`），原件留在 `archive/20261201/20261130-how-we-work-real-use-problems-reference/`。

