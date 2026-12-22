# papers-cool-search：用户明确要 Kimi 总结时，skill 没有可走的路径

- **来源 · 日期**：一个临床 AI 研究项目的前沿文献筛选 · 2026-12-11。
- **问题**：用户说「因为paper cool上面甚至能给你一个总结，你读那个kimi的整理也能很快定位」。SKILL.md 写「only use Kimi summaries if the user explicitly requests them」，但 `papers_cool_fetch.py` 明确不调 Kimi，`references/public-endpoints.md` 又把 `POST /arxiv/kimi`、`/venue/kimi` 列在「Do not call for retrieval」（会触发生成、可能要浏览器状态）。于是用户明确要求时，skill 没说该怎么拿：直接 POST、走用户的 Chrome 点 [Kimi]，还是只取已经生成过的缓存。
- **为什么要紧**：筛几十篇候选时，Kimi 的中文整理比摘要定位快（用户的判断）；没有路径时 agent 要么违背文档直接 POST，要么自己临时驱动浏览器，做法每次不同。
- **方向**（main agent 的推测，没拍板）：给 helper 加一个只读模式，取已生成的 Kimi 结果（若站点有 GET 路径）；没有缓存时写明走用户浏览器点 [Kimi] 的步骤与节流（一次一篇、间隔几秒、标注为「生成的解读，不是论文证据」）。
- **状态**：待处理。
