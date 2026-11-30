# how-we-work：实验结论说过头，发出去之前没人复查

- **来源 · 日期**：2026-11-30 的真实使用调研（`20261130-how-we-work-real-use-problems.md`），由 main agent 从调研材料里拆出，一个问题一张。
- **性质**：规则清楚而没照做。
- **规则现在怎么写的**：通用块原则 *Review before it counts*、*Look, understand, then trust*；`experiments.md` *What a result may claim*（「A conclusion says what was checked, and stops there」等）。
- **出过的事**：
  - 19 起，全在 Claude Code 主会话：只报好的（漏掉同批 36% 误报）、测试集偏向自己的模型、输入不对等、没训完的模型排第一、查 1 个目录说 46 个、看运行名猜配置（这一起进了 16:00 的组会）。
  - 19 起里发出去之前请复查的是 0 次。同一场会话的对照：5 小时不调复查连出 3 起，调一次 7 分钟拦下 7 处，之后不调又出 1 起。
  - 读没读实验参考资料分不出对错：整份读完 31 秒后照样漏报。
  - 12 起是 Claude Code 的旁路插件（You should know）事后提醒、用户转发才发现的；那个插件用户不在就没有，规则不能指望它。
- **材料在哪**：`20261130-how-we-work-experiment-conclusions-overstated-reference/v4-conclusions/findings.md`。
- **要定的**：不加规则。和「派出去之后」那张的转述丢限定是同一个根；复查在赶时间时被省掉，放在第二步里看有没有位置上的原因。
- **状态**：未处理。怎么改在本仓库的会话里和用户定；改规则文字时把原文和改法给用户看。

## 调研材料放在哪（2026-11-30 分好）

这张 issue 的材料都在 `20261130-how-we-work-experiment-conclusions-overstated-reference/`（不入 git），先看里面的 `sources.md`：它列出每个文件是什么。四份纵向报告整份搬进了各自的 issue；五份横向报告按小节摘了和本张有关的部分（`from-agy-*.md`），原件留在 `20261130-how-we-work-real-use-problems-reference/`。

