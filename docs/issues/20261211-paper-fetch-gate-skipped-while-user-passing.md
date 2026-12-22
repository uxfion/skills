# paper-fetch：用户正在过人机验证，agent 已经跳到下一条途径

- **来源 · 日期**：一个临床 AI 研究项目，paper-to-zotero 批量导入（21 篇新论文 + 127 篇已有条目补 PDF），第 1 轮下载 · 2026-12-11。导入由一个 subagent 按 paper-to-zotero 与 paper-fetch 原文跑；它按 paper-to-zotero 的说明不能再派 agent，paper agent 的活由它自己做。
- **背景**：
  - 用户就在电脑前，正在自己的 Chrome 里替 agent 过人机验证页，agent 却在验证页出现后很快离开了那一页。
  - 技能里有两处规定方向相反：SKILL.md 开头说用户在时「a gate waits for them about ten minutes and sees for itself when they are through」（`pf.py wait`，每 10 秒看一次，约十分钟）；而 SKILL.md 讲途径阶梯的一节写「Retry a transient error once; a 403 or a verification page goes straight to the next rung」。没派 paper agent、由一个 agent 自己处理时，后一条更容易被照做，验证页一出现就换途径。
- **用户原话**（2026-12-11）：「我看到有些人机验证的，你不要那么快跳过啊。我正在给你过，你马上就跳过了」
- **为什么要紧**：用户专门留在电脑前过验证，是为了让这批论文在这一轮拿到；agent 先走，用户白过了一次，那篇论文还要等下一轮，或最后一轮再叫用户一次。
- **方向**（main agent 的推测，没拍板）：
  - 验证页（challenge、CAPTCHA、登录）一律先走 `pf.py wait`，等满它的时间再换途径；「straight to the next rung」只用于脚本请求被拒（403、429），不用于在用户 Chrome 里打开的验证页；
  - 等的时候不开新标签、不在浏览器里做别的事；
  - 在 SKILL.md 的 *The bulk run* / paper agent 一节里写明：调用方不派 paper agent、自己处理 handoff 时，验证页的等法不变。
- **当下的补救**：给那个 subagent 发了指令：验证页留着、每 15 秒看一次、最多 10 分钟，等用户过；本轮已跳过的验证页回头各再等一次。
- **状态**：已修（D20261222-29），未发布：*Reaching a page* 写明，用户 Chrome 里的验证页是要等的关卡，自己处理页面时也一样；只有脚本请求被拒才马上换途径。重装后在一次有人在场的导入里看到照做，再关。
