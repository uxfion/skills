# how-we-work：汇报页和汇报参考资料

- **来源 · 日期**：2026-11-30 的真实使用调研（`20261130-how-we-work-real-use-problems.md`），由 main agent 从调研材料里拆出，一个问题一张。
- **性质**：11-14 之前是规则不对，之后是没照做加两处规则问题。
- **规则现在怎么写的**：`reports.md`（2026-11-14 照三份满意的页面重写）。
- **出过的事**：
  - 接入后 12 份给人看的交付，11 份被打回；11-14 重写之后的 5 份全部返工（ceus 11-26 一场约 15 轮）。
  - 被夸的和作废的差在：先定「问题、答案、主图」再填结果，还是边跑边堆；谁执笔；交付前有没有真渲染、看图。
  - 读全了也违反：ceus 11-26 开头读全 260 行、没压缩，仍违反 8 条明文，连说 11 次「本机没有浏览器」（只试过一条命令）。那场离开会 15 分钟。
  - 三个项目连续三天被追问同一件事，规则没说到：图里和表里看不出哪个是我们的、哪个是最新的模型；没跑的组合被省掉，读起来像最新的最差（「哪个是我们目前最新模型，你要标出来的」「那如果没跑的，你就加上，数据可以空着」）。
  - 一部分返工是模型效果弱（改动只有 15/255 灰阶），不是呈现的事。
- **材料在哪**：`20261130-how-we-work-report-pages-rework-reference/v2-reports/findings.md`。示例表格样式、「folder is a package」各有单独的 issue。
- **要定的**：「标出我们的和最新的、没跑的留空」要不要进规则；其余不加。
- **状态**：规则文字的三处已改，未发布（2026-11-30，D20261130-10）：示例表格改成三线表，「The folder is a package」改名并写明交路径不交压缩包，加了「我们的和最新的标出来，没跑的留空」。其余的返工（读全了仍违反明文、执笔交给了 worker、交付前没渲染）不加规则：执笔归谁属于派活那张；大版本发布后看下一次真实的组会页。随发布关闭；那时在对账里清掉 ceus 约定文件里的旧句「Package the whole date folder」。

## 归到这一张的相关问题（2026-11-30 合并）

用户：「有些问题如果是同一个问题,或者比较类似的，你可以归纳在一起」。下面几个问题和本张是同一件事的不同面，原来各开了一张，现在并进来，各占一小节。

### 汇报参考资料的示例表格样式和正文相反

- **性质**：规则原文写错。
- **规则现在怎么写的**：`reports.md` 正文写「On a page, a table is drawn as in a paper」，同一份文件的示例页样式却是 `th, td { @apply border border-gray-200 … }` 加 `th { @apply bg-gray-50 … }`：四边格线、灰底表头（本仓库 148–149 行，已安装版 150–151 行）。
- **出过的事**：
  - diffusion 2026-11-25：读全 `reports.md` 30 分钟后做的总表照抄了示例样式，用户：「你这个表G1完全不行啊，我们说过，你报告数据表格展示的时候尽量用论文的风格。你现在这种风格很难受」。
  - hc_deduction 2026-11-27：初版同样照抄，用户：「论文风格的」。
  - 两次都是读到了规则，照的是示例。
- **材料在哪**：`20261130-how-we-work-report-pages-rework-reference/v2-reports/findings.md`（案例 9、12，原因 3）；main agent 核过原文和 diffusion 的页面。
- **要定的**：示例那两行怎么写。

### 汇报参考资料「The folder is a package」被读成打压缩包

- **性质**：规则原文容易读歪。
- **规则现在怎么写的**：`reports.md` *The folder is a package*：「The folder can be handed to someone as it is」；同一份后面写「Then give the user the path」。
- **出过的事**：
  - ceus 2026-11-26：Codex 打了 6.12 GB 的 `reports/2026-11-26.zip`。用户：「我也不会打开压缩包去看，我都是直接打开对应的 HTML 的」「你不是给我个地址路径就行了吗？」。当时 ceus 自己的约定里还有一句旧的「Package the whole date folder」。
- **材料在哪**：`20261130-how-we-work-report-pages-rework-reference/v2-reports/findings.md`（案例 10，原因 3 矛盾 B）。
- **要定的**：那个小节标题和那一句的说法；ceus 的旧约定另行清理。

## 调研材料放在哪（2026-11-30 分好）

这张 issue 的材料都在 `20261130-how-we-work-report-pages-rework-reference/`（不入 git），先看里面的 `sources.md`：它列出每个文件是什么。四份纵向报告整份搬进了各自的 issue；五份横向报告按小节摘了和本张有关的部分（`from-agy-*.md`），原件留在 `20261130-how-we-work-real-use-problems-reference/`。

