---
name: uv-python
description: Use uv exclusively for all Python package management, environment setup, and script execution. Trigger whenever the user installs/removes Python packages, runs Python scripts, manages dependencies, creates Python projects, or mentions python/python3/pip/pip3/poetry/conda/pip-tools/virtualenv. Also trigger when running any temporary/inline/quick-check/throwaway Python snippets (e.g. `python -c`).
---

# Use Python with uv

Use `uv` exclusively. Never use pip, pip3, pip-tools, poetry, virtualenv or conda for dependency management. Never invoke `python` or `python3` directly, including `python -c`.

## Choosing the Right Approach

| Scenario | Approach |
|----------|----------|
| Working in a directory with `pyproject.toml` | **Project** — use `uv add`, `uv run` |
| Reusable script that needs specific packages | **Standalone Script** — use PEP 723 inline metadata |
| Quick throwaway code, no file needed | **One-Off Code** — pipe to `uv run --no-project -` |

## Project (has `pyproject.toml`)

Dependencies change through `uv add` and `uv remove`, never by hand, and everything runs through `uv run`.

## Standalone Script (reusable script outside a project)

Use PEP 723 inline metadata to declare dependencies inside the script:

```python
# /// script
# requires-python = ">=3.12"
# dependencies = [
#     "requests",
# ]
# ///
```

- Add dep via CLI: `uv add <package> --script <script>.py`
- Remove dep via CLI: `uv remove <package> --script <script>.py`
- Run: `uv run --no-project <script>.py`

## One-Off Code (no file saved, temporary execution)

Use instead of `python -c "code"`:

```bash
echo 'print("hello")' | uv run --no-project -
```

For multi-line code, use a heredoc:

```bash
uv run --no-project - <<'PY'
<script>
PY
```
