## Auto memory

Every project keeps its memory in `.memory/` under the project root (the main worktree for Git repositories). When you first have a memory to save and your memory directory is somewhere else, switch without asking: create `.memory/`, merge `autoMemoryDirectory` with its absolute path into `.claude/settings.local.json`, and use `.memory/` from then on, since the setting itself applies from the next launch. If the old directory already holds memories, ask the user once whether to move them; on yes, move them all, merging any file that exists in both.

## Python

Always use `uv` to execute Python code and manage environments or dependencies.
Never invoke directly: `python`, `python3`, `pip`, `pip3`, `pip-tools`, `poetry`, `conda`, `virtualenv`, or `python -c`.

- **Project** (`pyproject.toml`) — `uv add PKG`, `uv run script.py`
- **Standalone script** (reusable, with dependencies) — declare inline dependencies (PEP 723), manually or with `uv add PKG --script x.py`, then `uv run --no-project x.py`
- **One-off code** (no file) — `echo 'CODE' | uv run --no-project -`, or heredoc `uv run --no-project - <<'PY' CODE PY`  (never `python -c`)

See the `uv-python` skill for details.

## CLI tools

- Search text with `rg`, not `grep`.
- Find files with `fd`, not `find`.
- Use `gh` for GitHub.
- Use `hf` for Hugging Face.
