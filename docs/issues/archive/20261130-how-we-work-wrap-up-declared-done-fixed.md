> 已解决（2026-12-01）：收尾的标准进了通用块 *Git*：「收尾了」是核对过才说的（D20261130-15）。遗留：`git status` 接过滤和收尾失守的次数，发布两周后重跑扫描时重数（`docs/todo.md` B7）。 参考资料文件夹移到了 `archive/20261201/20261130-how-we-work-wrap-up-declared-done-reference/`（不入 git）。

# how-we-work：收尾没做完就说收尾完了

- **来源 · 日期**：2026-11-30 的真实使用调研（`20261130-how-we-work-real-use-problems-fixed.md`），由 main agent 从调研材料里拆出，一个问题一张。
- **性质**：规则放的位置和形式；一部分是没照做。
- **规则现在怎么写的**：收尾清单只在 `unattended.md` *The goal document* 表格的一个单元格里；通用块里读这份参考资料的时机是「at the switch, and when a session resumes a run」，没有「结束」；`## When the user is back` 一节不提收尾；不是无人值守的会话结束时没有任何一句。
- **出过的事**：
  - 14 起失守，10 次首轮做对。失守：hc 11-27 用 `git status | grep -v "^?? experiments/"` 两次说干净，46 个实验目录没提交（用户：「我记得我在compact之前问你有没有收尾干净，你说已经收尾完毕了」）；ceus 11-26 留下 1,304 项未提交和服务器上 89 GB（用户：「训练服务器上的产物都取回了吗」「完全不按照我们的规则和hww来」）；diffusion 11-25 约 3 TB 权重留在训练服务器。
  - 6 起是收尾那一行就在上下文里而没做（一例是 22 分钟前刚打印出来）；3 起压缩后没重读或只读了别的段落；3 起是 Codex 把参考资料读进 `/dev/null`；4 起是普通会话或派出去之后没读。
  - `git status` 接过滤把没入库的文件藏起来：29 次，四个项目都有。
  - 被用户点破之后 5 次全部一次做干净。
- **材料在哪**：`archive/20261201/20261130-how-we-work-wrap-up-declared-done-reference/v1-wrap-up/findings.md`；`archive/20261201/20261130-how-we-work-real-use-problems-reference/agy-behaviour/findings.md`（第二轮第 6 点）。「the work committed」的判据 2026-11-30 已在本地改过一句，未发布。
- **要定的**：收尾的要求放在哪、在哪个时刻出现；普通会话结束要不要有一句。属于第二步（触发）的范围。
- **状态**：已解决（2026-12-01），见文件开头。

## 调研材料放在哪（2026-11-30 分好）

这张 issue 的材料都在 `archive/20261201/20261130-how-we-work-wrap-up-declared-done-reference/`（不入 git），先看里面的 `sources.md`：它列出每个文件是什么。四份纵向报告整份搬进了各自的 issue；五份横向报告按小节摘了和本张有关的部分（`from-agy-*.md`），原件留在 `archive/20261201/20261130-how-we-work-real-use-problems-reference/`。

