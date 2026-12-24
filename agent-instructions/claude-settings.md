# Claude Code 的共用设置

[claude-settings.jsonc](claude-settings.jsonc) 放各台机器、各个账号都一样的设置。只属于某台机器或某个账号的（代理、状态栏、权限模式），留在它自己的 `settings.json`。

## 配置本机

先按 [README](../README.md#配置当前-harness) 写好 `~/.claude/CLAUDE.md`；用 `rec` 切换多个账号的机器，第 2 步会把每个账号链接到它。

1. **装公开版的 Office 三件套**，替下名单里关掉的同步版：

   ```bash
   npx skills add anthropics/skills -g -s docx pptx xlsx -y
   ```

   完成：`npx skills list -g --json` 里，这三个的 `agents` 都包含本机在用的每个 harness。缺的用 `-a` 补装，Hermes 在这里叫 `hermes-agent`。

2. **同步设置。** 把本仓库最新的 [sync-claude.sh](sync-claude.sh) 和 `claude-settings.jsonc` 放进 `~/.claude/`，运行 `bash ~/.claude/sync-claude.sh -n` 预览，再去掉 `-n` 运行。单账号还是多账号，脚本自己分清。

   完成：再预览一次，每行都是“已一致”。带 ⚠️ 的，告诉用户，由用户定。

改了共用设置，装、卸了 skill，或者新加了账号，都重做第 2 步。

## 改设置

改本仓库的 `claude-settings.jsonc`，再到每台机器重做第 2 步。

`/skills` 菜单里的改动只存进当前项目的 `.claude/settings.local.json`，并且盖过这里。要长期用的，写回本仓库的 `claude-settings.jsonc`，再删掉项目里那一项。

## skill 名单（`skillOverrides`）

名字带 `anthropic-skills:` 的，由 claude.ai 账号自动同步，只有 Claude 能用；不带的用 `skills` 装，各 harness 共用。

- **同步来的逐个定去留。** 总开关 `syncClaudeAiSkills` 保持默认，官方的新 skill 才进得来。脚本报“名单里没有”的，先告诉用户它是干什么的，用户定了再写进名单。
- **`off`** 用来关掉同步来的：文件删了会重新下载。
- **`name-only`** 只给 Claude 名字，省下简介占的 context，用在看名字就懂的 skill 上。
- **注释**只写分类和换用谁（GitHub `owner/repo`），其余的原因写在下面。

原因：

- **Office**：公开版比同步版晚几周更新，换来各 harness 做法一致。
- **`skill-creator`**：用来测“有这个 skill 和没有，结果差多少”。2026-12 定名单时，公开版停在 2026-04，所以留同步版。
- **浏览器和电脑**：这三个要桌面版 App 或 Chrome 扩展，用户只用 CLI。
