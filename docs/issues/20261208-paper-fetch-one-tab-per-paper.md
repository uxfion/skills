# paper-fetch：批量下载在一个标签页里来回跳，用户希望一篇论文一个标签页、下完就关

- **来源 · 日期**：一个临床 AI 研究项目，paper-to-zotero 批量导入 28 篇论文（多数是 arXiv 预印本，4 篇 OpenReview 会议版）的第 1 轮下载 · 2026-12-08。
- **背景**：
  - main agent 按技能原文跑 `pf.py fetch --pass 1 <results>/*.json`。批量会话只有一个（SKILL.md：「The bulk run's session is `pf`」），一轮按途径走，每个途径把所有论文过一遍，所以同一个标签页在各篇论文的页面之间连续跳转；只有开了 handoff 的论文才由各自的 paper agent 在自己的会话里处理。
  - 这一轮里 arXiv 论文大多先走了 `publisher` 途径（`https://doi.org/10.48550/arXiv.<id>` 经浏览器打开），日志里 28 次 `publisher`、6 次 `open`；本可直接下载的预印本也在浏览器里逐页打开，跳转更多。
  - 用户在自己的 Chrome 里看到标签页频繁跳转。
- **用户原话**（2026-12-08）：「为什么我看到你在频繁跳，而不是一篇论文一个 tab，然后下载完后关掉？」
- **为什么要紧**：用户在同一台机器上工作，一个标签页在眼前反复换页，既打扰，也看不出哪篇论文到了哪一步；一篇一个标签页、下完即关，状态一目了然，出错的那篇也留在自己的标签页里。
- **方向**（main agent 的推测，没拍板）：
  - 批量下载改成每篇论文一个标签页（或一个会话），该论文下载完成或转交 paper agent 后关闭；
  - arXiv、OpenReview 这类开放来源先走直接下载，不经浏览器；`publisher` 途径不对 `10.48550/arXiv.*` 这类 DOI 走浏览器。
- **又一例**（同一项目，2026-12-18）：paper-to-zotero 导入两篇 arXiv 预印本（没有正式发表版）。`prepare` 已标明要预印本，`fetch.py` 的 `walk`/`candidates` 仍先排出版社和图书馆检索两条途径，两条都会在 `pf` 会话里开浏览器页；subagent 改用 `pf.py fetch --route preprint --session <别的名字>` 才绕开。要预印本的结果，预印本途径应排在最前，且不经浏览器。
- **状态**：待处理。
