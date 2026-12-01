> 已解决（2026-12-01）：`references/training-servers.md` 的 GPU 一段：停了先查原因，被别人杀第二次就让卡并记录，几个 agent 由 main agent 分卡（D20261130-13）。白天占卡和空闲释放时间留在各项目的 `docs/servers.md`。 参考资料文件夹移到了 `archive/20261201/20261130-how-we-work-shared-server-etiquette-reference/`（不入 git）。

# how-we-work：共享训练服务器上的规矩

- **来源 · 日期**：2026-11-30 的真实使用调研（`20261130-how-we-work-real-use-problems-fixed.md`），由 main agent 从调研材料里拆出，一个问题一张。
- **性质**：规则没有；多半是项目自己的事。
- **规则现在怎么写的**：`training-servers.md` *GPUs* 只说了别人的任务优先、空卡多看几次。
- **出过的事**：
  - 同一个项目的多个 agent 抢同一张卡，一夜两次（diffusion 11-25）。
  - 别人用 sudo 杀了我们的服务，worker 2 分钟后自己又拉起来（hc 11-27）。用户：「要是别人主动kill我们的任务，就说明他的急需使用卡，我们就要主动让出来给他」「如果遇到kill了你都要记录一下」。
  - 白天占卡、把空闲释放时间从 10 分钟改成 10 小时，都被用户纠正。
- **材料在哪**：`archive/20261201/20261130-how-we-work-real-use-problems-reference/agy-claude-code/findings.md`（P8）；`archive/20261201/20261130-how-we-work-real-use-problems-reference/agy-records/findings.md`（P6）。
- **要定的**：哪几条算通用（被 kill 就让、多个 agent 分卡），哪几条留在项目的 servers 文件。
- **状态**：已解决（2026-12-01），见文件开头。

## 调研材料放在哪（2026-11-30 分好）

这张 issue 的材料都在 `archive/20261201/20261130-how-we-work-shared-server-etiquette-reference/`（不入 git），先看里面的 `sources.md`：它列出每个文件是什么。四份纵向报告整份搬进了各自的 issue；五份横向报告按小节摘了和本张有关的部分（`from-agy-*.md`），原件留在 `archive/20261201/20261130-how-we-work-real-use-problems-reference/`。

