# paddleocr：检查把 `<placeholder>` 和代码里的尖括号当 HTML 去掉，产生假 missing_text

- **来源 · 日期**：一个临床 AI 研究项目的 RSI 文献精读，paper-read 的读者在三篇论文上各自报告 · 2026-12-11。
- **问题**：`ocr.py` 的检查与 `ocr.py diff` 比对文本时，把提示词里的 `<PLACEHOLDER>`、`<AppName>`、`<memory_item>` 之类占位符，以及代码里成对的 `<` … `>`，当作 HTML 标签剥掉，于是提示词附录和代码清单处报出 `missing_text` / `low_coverage`，实际文字并没丢。三篇都如此：ModularRSI（p21、p22、p24、p28 的 missing_text 与 p22 的 low_coverage，五个都判 ok）、RHO（p13×2、p15、p16、p34×2、p36×2 共九个 ok 里多数是此类）、GEPA（p17、pp.83–86 用实体、p20/p22 保留原样的尖括号，检查两种都看不见）。
- **为什么要紧**：每篇带提示词附录的 agent 论文都会产生一批假发现，读者逐条判 ok 要花时间，也可能把同处的真误读一起放过。
- **方向**（main agent 的推测，没拍板）：比对前只剥真正的 HTML 标签（有限的标签名单，或 Markdown 渲染器认的标签），保留其他尖括号文本；或在代码块与提示框内不剥。
- **状态**：已修（D20261222-29），未发布：比对前只去掉 HTML 自己的标签和注释，其余尖括号当正文；`&lt;` 这类实体也认。`figures.py` 里图注的同类写法没动，没有见过出错。重装后关。
