# paper-fetch / paper-to-zotero：一次 150 篇批量导入里遇到的 9 个问题

- **来源 · 日期**：一个临床 AI 研究项目，paper-to-zotero 批量导入（22 篇新论文 + 127 篇已有条目补 PDF），由一个不能再派 agent 的 subagent 按两个技能原文跑 · 2026-12-11。与 `20261211-paper-fetch-gate-skipped-while-user-passing.md` 同一次运行。
- **问题**（导入 subagent 交回的 skill notes，main agent 整理，未逐条复现）：
  1. 前一天刚出的 arXiv id：doi.org 在 DataCite 注册前答 404，`pf.py identify` 失败；改用 export.arxiv.org 页面识别会丢掉 arXiv id，条目只能手工改成预印本。
  2. `identify --slug <派生 slug>` 会把这个 slug 钉成引用键（得到 `pombal2026self` 这样的键），之后要手工改回 Zotero 的规则。
  3. IEEE 重复副本：fetch 在页内请求 IEEE 的 stamp 页时，Chrome 自己也下载一份；监视器随后报一个看起来能认领的 `left` handoff，认领后条目上出现重复附件（本次 3 个，已手工移到回收站）。
  4. Nature 补充材料循环：没有订阅的 nature.com 页面上，批量遍历把 ESM 补充材料下载了两遍；之后每有新结果需要，监视器就重新报它们为 `left`（约 15 个 handoff）。
  5. NEJM Catalyst 上 fetch 把作者的利益声明 PDF 当成了论文，只因标题对不上才被检查拦下。
  6. Wiley 经学校代理的 `--start` 两次挂起超过 300 秒，没有记下任何 try。
  7. 几个 arXiv 文件标题、作者都完全匹配却被「held」（SEVerA、MedForge-RSI、Goedel Machine、SGM、VideoEvoHarness、TextGrad）。
  8. `locate` 漏掉了 NeurIPS 论文集页、MICCAI 开放获取、PSB 论文集上存在的开放副本，靠手工找到。
  9. COLM 2026 的录用只写在 arXiv v3 第 1 页，`identify` 的版本查询没找到正式版。
  另：学校 SSO 与代理时而强制登录（ACM、OUP），时而不用（Wiley、ACM、IEEE），行为不一致。
- **为什么要紧**：3、4 会往用户的库里塞重复附件、在 Downloads 里留垃圾；1、2、9 让条目要手工修；5、7、8 让本可拿到的全文漏掉或误收。
- **方向**（main agent 的推测，没拍板）：认领前比对 md5 与条目已有附件；补充材料不进 `left` 循环；新 arXiv id 识别时保留 id、DOI 待注册时先记 arXiv；`--slug` 只作工作目录名，不作引用键；`locate` 加会议论文集与 MICCAI 开放获取。
- **状态**：待处理。

## 补充（同一次运行的第二轮，2026-12-11）

10. 发现系统（Primo）的途径默认以访客身份检索；在页面上「Sign in → 学校身份」登录（无需密码）后，记录才带 LibKey 全文链接。LibKey 的「Download PDF」按钮没有 href，全文地址只能从 Third Iron API 的网络响应里取。
11. 纯 HTTP 的兜底途径（medRxiv）交出页面后 Chrome 仍自己下载了 PDF；标题与正式版不同，监视器把它判为 unmatched，要评判者认领。
12. 学校代理对部分站点答「Host Needed」（acpjournals.org、catalyst.nejm.org），对 ACM、IEEE、OUP、ScienceDirect、Wiley 能自行通过；fetch 对「Host Needed」没有专门的判断。
13. Cell Press 的「mmc2」是正文加补充材料，「mmc1」只是补充材料；fetch 取对了 mmc2，Chrome 另外下载了 mmc1，留在 Downloads 里。

## 补充（第三轮：agent/harness 前沿 71 篇，2026-12-11）

14. 一次对 64 个 id 的 `pf.py identify` 批量运行，所有论文都没带回 arXiv 的 comment 与版本，也没有标为不完整；再跑一次才补全（comment 是发现「Accepted by ICLR 2025」这类录用信息的来源）。
15. 会议页给的摘要不可靠：PMLR 截到 200 字符；ACL Anthology 2026 页面把作者行当摘要；ICLR proceedings 与 Springer 章节不给摘要。只能用预印本或 papers.cool 卡片补。
16. ACL 2026 的 DOI 不带 `v1/`：`10.18653/2026.emnlp-main.475` 在 doi.org 可解析，带 `/v1/` 的形式 404，Crossref 尚无记录。
17. 已满足的论文仍被 fetch 送去发现系统检索（Agent-as-a-Verifier 已有 Accepted-arXiv 文件）。
18. OpenReview 页面打开时下载进 Downloads 的 PDF，监视器判为 unmatched，只能手工归位。
19. identify 对读不了的 OpenReview、MICCAI 页面用 URL 派生出工作名，重新起草后仍沿用（条目引用键不受影响）。
