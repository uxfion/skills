# Agent Skills & Instructions

个人使用的 agent skills 和全局指令，支持 Claude Code、Codex 等 harness。

## 配置当前 harness

把下面这句话发给你的 agent：

> 按 https://github.com/uxfion/skills 的 README 配置我当前的 harness。

| Harness | 本仓库源文件 | 默认全局目标 |
| --- | --- | --- |
| Codex | [agent-instructions/AGENTS.md](agent-instructions/AGENTS.md) | `~/.codex/AGENTS.md` |
| Claude Code | [agent-instructions/CLAUDE.md](agent-instructions/CLAUDE.md) | `~/.claude/CLAUDE.md` |
| Hermes | [agent-instructions/HERMES.md](agent-instructions/HERMES.md) | 复制为 `~/.hermes/skills/agent-instructions/SKILL.md`，并加入 `skills.auto_load` |

将对应文件合并到实际生效的全局指令中，已有的其他内容保留；原文照用，各台机器保持一致。里面提到的工具和 skill，本机缺哪个，就问用户要不要装：工具一般用 GitHub Release 的二进制，skill 按 [Skills](#skills) 装。用户不装，指令也不改。

配置 Claude Code 时，写好全局指令后接着按 [claude-settings.md](agent-instructions/claude-settings.md) 做：共用设置、多账号都在那里。以后改设置、加账号也按它。

Claude Code 的 auto memory 由自身 harness 管理；AGENTS.md 的记忆规则用于补齐缺少该机制的 harness。共享记忆位于各项目的 `.memory/`，全局 Git ignore 应包含 `**/.memory/` 和 `**/.claude/settings.local.json`。

配置只使用表中的源文件和 claude-settings.md 用到的文件；根目录 AGENTS.md 只有 how-we-work 的通用块，本仓库自己的规则在 `docs/rules.md`，`agent-instructions/references/` 是来源存档。

## Skills

- [how-we-work](how-we-work/SKILL.md) — 我和 agent 怎么一起做项目的一套规矩，只在这里一份：通用块由同步脚本写进各科研项目的 `AGENTS.md`（每次会话都在上下文里），每类工作（做实验、写报告等）各有一份到用时才读的参考；项目自己的规矩留在项目里，是原则或各项目都成立的一贯做法才提升进通用。附 `scripts/watch.py`：盯长任务（训练、批处理、下载、worker 的活、模型服务，本机或 ssh 过去的服务器），按任务目录里的一份清单观察，有事件才返回、把 agent 叫回来，等的时候不占任何 agent 的回合。
- [paddleocr](paddleocr/SKILL.md) — 用本机 GPU 上的 PaddleOCR-VL 把文档的 PDF、截图或扫描件（论文、报告、幻灯片等）解析成 Markdown 和记录 JSON（阅读顺序、公式、表格、图、页码标记），对照 PDF 文字层核对，再由子代理核对修正，每处修改连同原因都记在 JSON 里；需先装 `paddleocr` uv tool（[安装](paddleocr/references/install.md)），再装 vllm-serve 可快十到二十倍。
- [paper-fetch](paper-fetch/SKILL.md) — 认出是哪篇论文（DOI、arXiv 号、CSL 元数据、预印本和正式版），再取全文：开放获取、经学校登录的出版商、图书馆发现系统或用户的浏览器，每个 PDF 都核对是不是这篇、标上是哪个版本；paper-to-zotero 导入时调用它，也能单独用。依赖：opencli-usage、opencli-browser（及 OpenCLI 2.x）、poppler；可选 pdf、papers-cool-search。
- [paper-read](paper-read/SKILL.md) — 每篇库里的论文一条论文笔记，存在 Zotero：按问题树一问一问地从 PDF 和结构化包里作答，事实都写出处，用的时候查、改、补，越用越全；整篇精读派一个读论文的 subagent，存回前由脚本检查问题树和引文。也管各项目的论文索引（项目根据哪篇论文做了什么决定）、更正和主题笔记。依赖：paper-to-zotero；缺结构化包时用 paddleocr；核对引文用 poppler 的 `pdftotext`。
- [paper-to-zotero](paper-to-zotero/SKILL.md) — Zotero 里的一切：按题目 / DOI / arXiv 号 / 清单 / bib 导入论文（由 paper-fetch 认论文、取全文），归类、打标签；按 citation key 整理、修字段，笔记取出成 Markdown 再存回，导出 bib，取论文的结构化包和 PDF。依赖：导入和整理里按版本改附件名、查 DOI 要 paper-fetch；缺结构化包时用 paddleocr；存取笔记、导出 bib、改字段不依赖别的 skill。
- [uv-python](uv-python/SKILL.md) — 使用 uv 执行 Python、管理依赖和环境。
- [vllm-serve](vllm-serve/SKILL.md) — 一台 GPU 机器上统一的 vLLM 后端（本机，或 ssh 过去、多人共用的服务器）：一份 vLLM 安装，每个模型一个 profile、一个服务，按需启动、多方共用、空闲自动退出；附共享服务器的部署原则和调优参考；需先装 `vllm` uv tool（[安装](vllm-serve/references/install.md)）。

用 [skills CLI](https://www.skills.sh/docs) 安装，`npx` 可换成 `bunx`：

```bash
npx skills add uxfion/skills --skill uv-python -g   # -g 全局安装，省略则装到当前项目
npx skills add uxfion/skills --list                 # 只查看可用 skills
```

各 skill 的脚本都能直接执行，如 `paddleocr/scripts/ocr.py -h`：首行 shebang 交给 uv，按脚本内声明的依赖运行。skill 文档里怎么调用，见 `docs/design-principles-commands.md`；各 skill 是否照它做，由仓库根目录的约定检查 `uv run tests/check_conventions.py` 查（开发时跑，不随 skill 安装）。

## 更新 Auto memory

上游提示词变化，或要修改任一 harness 的 Auto memory 指令时，按 [Auto memory 更新指南](agent-instructions/auto-memory-update.md) 进行，并同步到其他 harness；日常配置无需读取来源存档。
