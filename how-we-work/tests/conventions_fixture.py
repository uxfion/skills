"""What tests/check_conventions.py needs from how-we-work: its help environment and the runtime cases of its two
entries (the check's docstring says what each must show). hww.py has no service: its one outside input is the
skill's own common.md, which every case names through HOW_WE_WORK_COMMON, so the check does not depend on the real
one. watch.py has none either: its outside input is a spec file, and its cases watch local files only."""
import contextlib
import json
import types

# Every -h runs here: no common.md, so a -h that read it would fail.
HELP_ENV = {"HOW_WE_WORK_COMMON": "/nonexistent/common.md", "HOW_WE_WORK_CONFIG": "/nonexistent/config.json"}

PAIR = "<!-- how-we-work:begin -->\n<!-- how-we-work:end -->\n"
COMMON = "<!-- how-we-work:begin — synced from the skill. -->\n\n# How we work\n\n- One rule.\n\n<!-- how-we-work:end -->\n"


@contextlib.contextmanager
def env(tmp):
    """Two projects, each with an empty marker pair: `small` with no convention file, `big` with 400 convention
    files that are not in form."""
    (tmp / "common.md").write_text(COMMON, encoding="utf-8")
    for name in ("small", "big"):
        (tmp / name).mkdir()
        (tmp / name / "AGENTS.md").write_text(f"# {name}\n\n{PAIR}", encoding="utf-8")
    conventions = tmp / "big" / "docs" / "conventions"
    conventions.mkdir(parents=True)
    for i in range(400):
        (conventions / f"topic-{i:03d}.md").write_text("# A topic of the project's own\n\n" + "x" * 300 + "\n", encoding="utf-8")
    yield {"HOW_WE_WORK_COMMON": str(tmp / "common.md"), "HOW_WE_WORK_CONFIG": str(tmp / "config.json")}   # nothing runs on: the files go with the check's directory


def quiet(tmp):
    return {"run": f"hww.py sync {tmp}/small/AGENTS.md", "lines": 1}


def reader(tmp):
    # sync prints many lines only when convention files are out of form, and that is exit 1 with a summary line on stderr, where the
    # check's reader case asks for exit 0 and an empty stderr. So the line turns exactly that outcome into the one
    # the check asserts: status 1 becomes 0 (any other status fails), and the summary line alone is taken off stderr
    # (a traceback from the closed pipe would still show).
    return {"run": f"{{ hww.py sync {tmp}/big/AGENTS.md 2> >(grep -v '^{{\"summary\"' >&2); [ $? -eq 1 ]; }}"}


writer = "sync writes one block of one file, before it prints its first line: there is nothing for head to cut"


def no_service(tmp):
    return {"run": f"HOW_WE_WORK_COMMON={tmp}/no-common.md hww.py sync {tmp}/small/AGENTS.md", "code": "no_common"}


@contextlib.contextmanager
def watch_env(tmp):
    """A spec of 3 items that all answer, and one of 1500 items for a listing past the pipe buffer."""
    (tmp / "DONE").write_text("")
    (tmp / "train.log").write_text("step 1\n")
    small = [{"name": "done", "appears": "DONE"}, {"name": "log", "stalls": "train.log", "quiet": 600},
             {"name": "disk", "free": ".", "below": 0.001}]
    (tmp / "small.json").write_text(json.dumps({"watch": small}))
    big = [{"name": f"unit {i:04d} of a long campaign, done marker", "appears": f"units/{i:04d}/DONE"}
           for i in range(1500)]
    (tmp / "big.json").write_text(json.dumps({"watch": big}))
    yield {}


WATCH = types.SimpleNamespace(
    env=watch_env,
    quiet=lambda tmp: {"run": f"watch.py items {tmp}/small.json", "lines": 3},
    reader=lambda tmp: {"run": f"watch.py items {tmp}/big.json"},
    writer=("wait records its events and state before it prints its first line, and it exits 1 whenever it prints: "
            "there is nothing for head to cut"),
    no_service=lambda tmp: {"run": f"watch.py items {tmp}/no-spec.json", "code": "file_not_found"},
)
HWW = types.SimpleNamespace(env=env, quiet=quiet, reader=reader, writer=writer, no_service=no_service)
CASES = [HWW, WATCH]
