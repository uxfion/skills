#!/usr/bin/env -S uv run --quiet --script
# /// script
# requires-python = ">=3.11"
# dependencies = []
# ///
"""watch: waits on long jobs, here or on a host reached over ssh, and returns when one has something for an agent.

While a long job runs, no agent's turn is spent on it: `watch.py wait`, run as a background command of the main
agent, returns only on an event, and its return is what calls the agent back (where the harness does not call an
agent back when a background command ends, the project keeps a relay that delivers what wait printed). A wait in a
subagent's session keeps that subagent alive: a subagent that launches a job writes its spec, sees `items` answer,
hands the spec's path back and ends.

The script makes only the observations that need no judgement. The rest is the agent's, per job: what the job leaves
to be seen (its driver writes a done marker, a failure marker with the failing step and its log's last lines, a pid
file, a log that grows while it advances; a judgement such as a diverging loss becomes a marker the job writes, or an
output the plan names for a look); which items, a quiet time longer than the job's longest normal silence, and an
until on each item that a finished or failed unit makes meaningless, so that one failure wakes the agent once; anything only
this job needs, as a check command; and what to do with an event.

The flow: write the spec beside the job and name its path in the job's README; run `items` until every item answers;
before relying on the route back for the first time in a session, send one test event through it (`wait -h`); wait;
on return (exit 1, which a harness may label as failed), read each record, in what wait printed or in X.events.jsonl,
act, and wait again over the specs of the jobs still running (a finished job's spec is
left out: nothing else ends a wait). After a restart or a compaction, read each X.events.jsonl first.

A spec is a JSON file in the project, in the directory of the job it watches (also when the job runs on a host):
{"interval": 60, "timeout": 60, "watch": [ITEM, ...]}. Each item has a "name" (unique in its spec), an optional
"host" (an SSH alias; none means this machine) and one of the keys below; its paths, its until and its check are on
that host. A local path that is not absolute is relative to the spec's directory; on a host, write paths absolute.
Paths may hold the globs *, ? and [...].

  "appears": PATH          each new file that matches (a DONE or FAILED marker, an errors/ folder, an output the
                           plan names for a look, a worker's result file); a file already there at the first wait,
                           and a file written again, count as new
  "grows": PATH, "after": N
                           new lines in an append-only file, past its first N (default 0: every line counts, those
                           written before the first wait included; give N for a ledger with old history)
  "stalls": PATH | [PATH, ...], "quiet": SECONDS
                           the matching files unchanged for SECONDS (a file added, grown or touched is a change,
                           read over all of them each round); a change starts the count again, and so does a
                           report: a job that stays still is reported after each SECONDS
  "exits": PID | PIDFILE   the process is gone (a pid file is read again each round)
  "free": PATH, "below": GIB
                           free space on PATH's disk under GIB
  "check": COMMAND         a shell command (run by sh on "host" in the login's home directory, or here in the
                           spec's directory): exit 0 with stdout other than the stdout last reported is an event,
                           its last 20 lines the event's tail (stderr is shown only when the check is broken), so a
                           check that prints what it found (the hundreds of a count, the pid on a card) reports
                           each new finding; 1 is quiet; any other status or a timeout means the check is broken

Cards that stand idle, though every marker reads finished, as such a check (a mean over 20 seconds; no state kept):
  nvidia-smi dmon -s u -c 20 | awk '!/^#/{s[$1]+=$2;n[$1]++} END{for(g in s) if(s[g]/n[g]<10) print "card "g" idle"}' | sort | grep .

A condition longer than a line, or one only this job has, goes into a small program beside the spec that "check"
calls: it looks once, prints what it found, exits 0 or 1, and keeps no state of its own (the watcher remembers what it
reported). On a host the program has to be there; one that needs both sides runs here and calls ssh itself. A
program that must run all the time is a driver of the job: detached, with a pid file, and watched by an "exits" item.

Any item may carry "until": PATH | [PATH, ...]: once one of them exists the item is silent, from that round on. It
belongs on items a finished job makes meaningless (its log stops, its process exits, its card and disk are let go),
not on the items that report the end or a failure: those would miss a last failure written with the end marker.

"interval" (seconds, default 60) is the time between rounds; with several specs one round covers them all at the
smallest interval. "timeout" (seconds, default 60) bounds each check and each ssh round (a round is given it once
more for each check it runs); a timeout counts as a failure.

An event about the job is reported once: a new file (by path and time), new lines, a stall (again after each further
quiet time), a pid gone (again for another pid), space falling under the floor (again after it rose), a check that
exits 0 with new output (again, with the same output, after it was 1). What the watcher cannot see is reported on every wait until it can:
a host that failed three rounds in a row (unreachable), a check that is broken, a path that does not exist (broken).
Beside each spec X.json: X.events.jsonl, every event appended before it is printed, and X.state.json, what was
reported and when each stalls item last changed, so that a new wait goes on where the last one stopped.

Exit codes, every word: 0 done (stderr empty); 1 something is yours to act on: stdout's lines say what, and stderr
ends with {"summary": ...}; 2 the command cannot go on (a spec it cannot read or that breaks the form above, a spec
another wait holds, an error of its own): stderr's last line is {code, hint, ...}.

Examples:
  watch.py items runs/watch.json
  watch.py wait runs/watch.json ../other-line/runs/watch.json    # as a background command of the main agent
"""
import argparse
import contextlib
import fcntl
import glob
import json
import math
import os
import re
import shlex
import subprocess
import sys
import time
from datetime import datetime, timedelta, timezone
from pathlib import Path

SELF = Path(__file__).name
# word: (script, what it does). Both words run here, in watch.py.
WORDS = {
    "wait": (None, "wait until a round sees events in the specs; print and record them, then exit 1"),
    "items": (None, "look once: each item's present state, and whether it answers; writes nothing"),
}
OK, ACT, CANNOT = 0, 1, 2
KINDS = ("appears", "grows", "stalls", "exits", "free", "check")
KEYS = {"name", "host", "until", "quiet", "below", "after", *KINDS}
CHECK_LINES = 20   # the output of a check kept: what identifies its finding, and the event's tail
FAILS_BEFORE_UNREACHABLE = 3
END = "END-OF-PROBE"   # the probe's last line: a reply without it was cut short, and counts as a failed round
TAIL_LINES, TAIL_BYTES, PATHS_SHOWN = 20, 4096, 5
HINTS = {
    "appeared": "Read the file: act on what it says, then wait again.",
    "grew": "Read the new lines: act on them, then wait again.",
    "stalled": "Nothing changed for the quiet time: look at the job (the tail is its newest file) before deciding.",
    "exited": "The process is gone and its until has not appeared: read its log, find why, then decide.",
    "low_space": "Free space before the job fills the disk, or stop what fills it.",
    "fired": "The check's condition holds: act on it.",
    "broken": "This item cannot be seen: fix the spec or the path, then wait again.",
    "unreachable": "Nothing on this host can be seen: try it yourself; if it stays down, report it.",
}


class Stop(Exception):
    """The command cannot go on: main() prints its line as stderr's last and exits 2."""

    def __init__(self, code, hint, **extra):
        super().__init__(code)
        self.line = {"code": code, **extra, "hint": hint}


# write and emit: copied from hww.py beside it, at 2beba28; the two entries share no module.
def write(text):
    """Text to stdout. Once the reader has closed the pipe, stdout goes to /dev/null and the work goes on."""
    try:
        sys.stdout.write(text)
        sys.stdout.flush()
    except BrokenPipeError:
        try:
            fd = os.open(os.devnull, os.O_WRONLY)
            os.dup2(fd, sys.stdout.fileno())
            os.close(fd)
        except (OSError, ValueError):
            pass


def emit(obj, stream=None):
    """One JSON line: to stdout (write), or to `stream`."""
    text = json.dumps(obj, ensure_ascii=False) + "\n"
    if stream is None:
        write(text)
    else:
        stream.write(text)
        stream.flush()


class Parser(argparse.ArgumentParser):
    def error(self, message):
        """A usage error: the usage line, then {code: usage, hint} as stderr's last line; exit 2."""
        self.print_usage(sys.stderr)
        emit({"code": "usage", "detail": message, "hint": f"See {self.prog} -h."}, sys.stderr)
        raise SystemExit(CANNOT)


# The events file is a record: its times are on the user's clock, Beijing time, whatever the machine's clock says (the
# common block, *Records*).
BEIJING = timezone(timedelta(hours=8))


def now():
    return datetime.now(BEIJING).isoformat(timespec="seconds")


def listed(value):
    return [value] if isinstance(value, str) else list(value)


# ---------------------------------------------------------------- the spec

class Spec:
    """One spec file: its items, its interval and timeout, and the two files beside it."""

    def __init__(self, path):
        self.path = Path(path).resolve()
        self.shown = str(path)
        if not self.path.is_file():
            raise Stop("file_not_found", "Name a spec file (watch.py -h has the form).", spec=self.shown)
        try:
            data = json.loads(self.path.read_text(encoding="utf-8"))
        except (OSError, UnicodeDecodeError, json.JSONDecodeError) as e:
            raise Stop("bad_spec", "The spec is not readable JSON.", spec=self.shown, detail=str(e))
        self.dir = self.path.parent
        stem = self.path.name[:-5] if self.path.name.endswith(".json") else self.path.name
        self.state_path = self.dir / f"{stem}.state.json"
        self.events_path = self.dir / f"{stem}.events.jsonl"
        self.interval = self.number(data, "interval", 60)
        self.timeout = self.number(data, "timeout", 60)
        items = data.get("watch") if isinstance(data, dict) else None
        if not isinstance(items, list) or not items:
            self.bad('the spec needs "watch": a list of items')
        if set(data) - {"interval", "timeout", "watch"}:
            self.bad(f"unknown keys at the top: {sorted(set(data) - {'interval', 'timeout', 'watch'})}")
        self.items, names = [], set()
        for n, item in enumerate(items):
            self.items.append(self.item(item, n))
            if item["name"] in names:
                self.bad(f"two items are named {item['name']!r}")
            names.add(item["name"])

    def bad(self, detail):
        raise Stop("bad_spec", "Fix the spec: watch.py -h has the form.", spec=self.shown, detail=detail)

    def number(self, data, key, default):
        value = data.get(key, default) if isinstance(data, dict) else default
        if isinstance(value, bool) or not isinstance(value, (int, float)) or value <= 0:
            self.bad(f'"{key}" must be a number of seconds above 0')
        return float(value)

    def item(self, item, n):
        if not isinstance(item, dict) or not isinstance(item.get("name"), str) or not item["name"]:
            self.bad(f"item {n} needs a name")
        name = item["name"]
        kinds = [k for k in KINDS if k in item]
        if len(kinds) != 1:
            self.bad(f"{name}: one of {', '.join(KINDS)}, found {kinds or 'none'}")
        if set(item) - KEYS:
            self.bad(f"{name}: unknown keys {sorted(set(item) - KEYS)}")
        kind, value = kinds[0], item[kinds[0]]
        texts = lambda v: isinstance(v, str) and v or isinstance(v, list) and v and all(isinstance(x, str) and x for x in v)
        if kind == "stalls":
            if not texts(value):
                self.bad(f"{name}: stalls takes a path or a list of paths")
            if not isinstance(item.get("quiet"), (int, float)) or isinstance(item.get("quiet"), bool) or item["quiet"] <= 0:
                self.bad(f'{name}: stalls needs "quiet", seconds above 0')
        elif kind == "free":
            if not isinstance(value, str) or not value:
                self.bad(f"{name}: free takes a path")
            if not isinstance(item.get("below"), (int, float)) or isinstance(item.get("below"), bool):
                self.bad(f'{name}: free needs "below", in GiB')
        elif kind == "exits":
            if isinstance(value, bool) or not (isinstance(value, int) and value > 0 or isinstance(value, str) and value):
                self.bad(f"{name}: exits takes a pid or a pid file")
        elif not isinstance(value, str) or not value:
            self.bad(f"{name}: {kind} takes one {'command' if kind == 'check' else 'path'}")
        if "quiet" in item and kind != "stalls" or "below" in item and kind != "free" or "after" in item and kind != "grows":
            self.bad(f"{name}: quiet goes with stalls, below with free, after with grows")
        if "after" in item and (isinstance(item["after"], bool) or not isinstance(item["after"], int) or item["after"] < 0):
            self.bad(f"{name}: after is a number of lines")
        if "until" in item and not texts(item["until"]):
            self.bad(f"{name}: until takes a path or a list of paths")
        if "host" in item and (not isinstance(item["host"], str) or not item["host"]):
            self.bad(f"{name}: host is an SSH alias")
        return {**item, "kind": kind, "value": value}

    def local(self, path):
        """A local path: relative ones are relative to the spec's directory."""
        return path if os.path.isabs(path) else str(self.dir / path)


# ---------------------------------------------------------------- looking: the facts of one round

def facts_local(spec, item):
    """{"facts" of the item's kind, "until": bool} on this machine. A check runs here in the spec's directory."""
    kind, value = item["kind"], item["value"]
    out = {}
    if kind == "appears":
        out["files"] = [(p, int(st.st_mtime)) for p in glob.glob(spec.local(value)) if (st := stat(p))]
    elif kind == "grows":
        path = spec.local(value)
        try:
            with open(path, "rb") as fh:
                out["lines"] = sum(chunk.count(b"\n") for chunk in iter(lambda: fh.read(1 << 20), b""))
        except OSError:
            out["lines"] = None
    elif kind == "stalls":
        stats = [(st.st_size, int(st.st_mtime), p) for v in listed(value) for p in glob.glob(spec.local(v))
                 if (st := stat(p))]
        out["sig"] = [len(stats), sum(s for s, _, _ in stats), max((m for _, m, _ in stats), default=0)]
        out["newest"] = max(stats, key=lambda x: x[1])[2] if stats else None
    elif kind == "exits":
        pid = value if isinstance(value, int) else read_pid(spec.local(value))
        out["pid"], out["alive"] = pid, bool(pid) and alive(pid)
    elif kind == "free":
        path = spec.local(value)
        try:
            vfs = os.statvfs(path)
            out["gib"] = vfs.f_bavail * vfs.f_frsize / 2**30   # what df calls available
        except OSError:
            out["gib"] = None
    elif kind == "check":
        try:
            done = subprocess.run(["sh", "-c", value], cwd=spec.dir, stdin=subprocess.DEVNULL, capture_output=True,
                                  text=True, timeout=spec.timeout)
            out["status"] = done.returncode
            out["out"], out["err"] = done.stdout.splitlines()[-CHECK_LINES:], done.stderr.splitlines()[-3:]
        except subprocess.TimeoutExpired:
            out["status"], out["out"], out["err"] = "timeout", [], []
    out["until"] = any(glob.glob(spec.local(u)) for u in listed(item.get("until", [])))
    return out


def stat(path):
    """A regular file's stat, or None (gone since the glob, or not a file)."""
    try:
        st = os.stat(path)
    except OSError:
        return None
    return st if os.path.isfile(path) else None


def read_pid(path):
    try:
        first = Path(path).read_text().split()
        return int(first[0]) if first else None
    except (OSError, ValueError):
        return None


def alive(pid):
    """Running, that is: a process that ended and whose parent has not reaped it (a zombie) is gone, though a signal 0
    still reaches it. The parent may be the shell that waits for this very script. Without /proc, the signal decides."""
    try:
        os.kill(pid, 0)
    except ProcessLookupError:
        return False
    except PermissionError:
        pass
    try:
        with open(f"/proc/{pid}/stat", encoding="utf-8", errors="replace") as fh:
            return fh.read().rpartition(")")[2].split()[0] not in ("Z", "X")
    except (OSError, IndexError):
        return True


def remote_glob(pattern):
    """A path for the remote shell: its literal parts quoted, its globs left to expand there."""
    parts = re.split(r"(\*|\?|\[[^\]/]*\])", pattern)
    return "".join(p if i % 2 else (shlex.quote(p) if p else "") for i, p in enumerate(parts))


def probe_script(items):
    """One POSIX sh program that reports every item of one host, a tab-separated line per fact, the item's own facts
    before its until (a clean finish then never reads as a dead process)."""
    lines = []
    for i, (_, item) in enumerate(items):
        kind, value = item["kind"], item["value"]
        if kind == "appears":
            lines.append(f'for f in {remote_glob(value)}; do [ -f "$f" ] && printf "A\\t{i}\\t%s\\t%s\\n" '
                         f'"$(stat -c %Y -- "$f")" "$f"; done')
        elif kind == "grows":
            q = shlex.quote(value)
            lines.append(f'if [ -f {q} ]; then printf "G\\t{i}\\t%s\\n" "$(wc -l < {q})"; else printf "G\\t{i}\\t-\\n"; fi')
        elif kind == "stalls":
            globs = " ".join(remote_glob(v) for v in listed(value))
            lines.append(f'for f in {globs}; do [ -f "$f" ] && stat -c "%s %Y %n" -- "$f"; done | awk -v i={i} '
                         "'{c++; s+=$1; if ($2>=m) {m=$2; n=$0; sub(/^[0-9]+ [0-9]+ /, \"\", n)}} "
                         "END {printf \"S\\t%d\\t%d\\t%d\\t%d\\t%s\\n\", i, c, s, m, n}'")
        elif kind == "exits":
            pid = str(value) if isinstance(value, int) else f'$(head -n 1 {shlex.quote(value)} 2>/dev/null | awk "{{print \\$1}}")'
            lines.append(f'p={pid}; if [ -n "$p" ] && kill -0 "$p" 2>/dev/null; then a=1; else a=0; fi; '
                         'case "$(sed "s/.*) //" "/proc/$p/stat" 2>/dev/null)" in Z*|X*) a=0;; esac; '
                         f'printf "P\\t{i}\\t%s\\t%s\\n" "$p" "$a"')
        elif kind == "free":
            q = shlex.quote(value)
            lines.append(f'k=$(df -Pk {q} 2>/dev/null | awk "NR==2 {{print \\$4}}"); printf "F\\t{i}\\t%s\\n" "${{k:--}}"')
        elif kind == "check":
            seconds = max(1, math.ceil(item.get("_timeout", 60)))
            # stdout into o, stderr into e, without a file on the host: fd 3 is the probe's output, fd 4 e's pipe
            run = f"timeout {seconds} sh -c {shlex.quote(value)} </dev/null 2>&4 4>&-"
            each = "while IFS= read -r l; do printf '%s\\t" + str(i) + "\\t%s\\n' {k} \"$l\"; done"
            lines.append("{ e=$( { o=$(" + run + "); r=$?; "
                         f"[ -n \"$o\" ] && printf '%s\\n' \"$o\" | tail -n {CHECK_LINES} | " + each.format(k="O") + "; "
                         f"printf 'C\\t{i}\\t%s\\n' \"$r\"; }} 4>&1 >&3 3>&- ); "
                         "[ -n \"$e\" ] && printf '%s\\n' \"$e\" | tail -n 3 | " + each.format(k="E") + "; } 3>&1")
        if item.get("until"):
            globs = " ".join(remote_glob(u) for u in listed(item["until"]))
            lines.append(f'u=0; for f in {globs}; do [ -e "$f" ] && u=1; done; printf "U\\t{i}\\t%s\\n" "$u"')
    lines.append(f"printf '{END}\\n'; exit 0")
    return "\n".join(lines) + "\n"


def facts_remote(host, items, timeout):
    """({index: facts}, None) for one host's items, by one ssh; (None, why) when the host could not be read. The round
    is given the timeout once, and once more for each check in it."""
    timeout *= 1 + sum(item["kind"] == "check" for _, item in items)
    try:
        done = subprocess.run(["ssh", "-o", "BatchMode=yes", "-o", f"ConnectTimeout={int(min(timeout, 15))}", host,
                               "sh", "-s"], input=probe_script(items), capture_output=True, text=True, timeout=timeout)
    except subprocess.TimeoutExpired:
        return None, "timed out"
    if done.returncode != 0:
        return None, (done.stderr.strip().splitlines() or [f"ssh exit {done.returncode}"])[-1]
    if END not in done.stdout.splitlines():
        return None, "the probe's reply was cut short"
    out = {i: {"until": False} for i in range(len(items))}
    for i, (_, item) in enumerate(items):
        if item["kind"] == "appears":
            out[i]["files"] = []
        elif item["kind"] == "check":
            out[i].update(out=[], err=[])
    for line in done.stdout.splitlines():
        f = line.split("\t", 2) if line[:2] in ("O\t", "E\t") else line.split("\t")
        if len(f) < 3 or not f[1].isdigit() or int(f[1]) >= len(items):
            continue
        i, d = int(f[1]), out[int(f[1])]
        if f[0] == "A" and len(f) >= 4 and f[2].isdigit():
            d["files"].append((f[3], int(f[2])))
        elif f[0] == "G":
            d["lines"] = int(f[2]) if f[2].strip().isdigit() else None
        elif f[0] == "S" and len(f) >= 6:
            d["sig"] = [int(f[2]), int(f[3]), int(f[4])]
            d["newest"] = f[5] or None
        elif f[0] == "P" and len(f) >= 4:
            d["pid"] = int(f[2]) if f[2].isdigit() else None
            d["alive"] = f[3] == "1"
        elif f[0] == "F":
            d["gib"] = int(f[2]) / 2**20 if f[2].isdigit() else None
        elif f[0] == "C":
            status = int(f[2]) if f[2].isdigit() else -1
            d["status"] = "timeout" if status == 124 else status
        elif f[0] in ("O", "E"):
            d.setdefault("out" if f[0] == "O" else "err", []).append(f[2])
        elif f[0] == "U":
            d["until"] = f[2] == "1"
    return out, None


def tail(host, path, spec, timeout):
    """The last lines of a text file, here or on the host; [] when it cannot be read."""
    if not path:
        return []
    try:
        if host:
            done = subprocess.run(["ssh", "-o", "BatchMode=yes", "-o", f"ConnectTimeout={int(min(timeout, 15))}", host,
                                   f"tail -c {TAIL_BYTES} -- {shlex.quote(path)}"], stdin=subprocess.DEVNULL,
                                  capture_output=True, timeout=timeout)
            data = done.stdout if done.returncode == 0 else b""
        else:
            with open(spec.local(path), "rb") as fh:
                fh.seek(max(0, os.fstat(fh.fileno()).st_size - TAIL_BYTES))
                data = fh.read()
    except (OSError, subprocess.TimeoutExpired):
        return []
    if b"\0" in data:
        return []
    return data.decode("utf-8", "replace").splitlines()[-TAIL_LINES:]


def look(specs, fails):
    """Every item's facts for one round: {(spec index, item index): facts}, and the hosts that could not be read this
    round with why. `fails` counts each host's failed rounds in a row."""
    facts, down = {}, {}
    by_host = {}
    for s, spec in enumerate(specs):
        for n, item in enumerate(spec.items):
            if "host" in item:
                by_host.setdefault(item["host"], []).append(((s, n), {**item, "_timeout": spec.timeout}))
            else:
                facts[(s, n)] = facts_local(spec, item)
    for host, items in by_host.items():
        timeout = max(specs[s].timeout for (s, _), _ in items)
        got, why = facts_remote(host, items, timeout)
        if got is None:
            fails[host] = fails.get(host, 0) + 1
            down[host] = why
            continue
        fails[host] = 0
        for i, (key, _) in enumerate(items):
            facts[key] = got[i]
    return facts, down


# ---------------------------------------------------------------- judging: facts against state, into events

def load_state(spec):
    if not spec.state_path.exists():
        return {}
    try:
        state = json.loads(spec.state_path.read_text(encoding="utf-8"))
        return state if isinstance(state, dict) else {}
    except (OSError, json.JSONDecodeError) as e:
        raise Stop("bad_state", "Move the state file aside (the next wait starts fresh) or repair it.",
                   spec=spec.shown, state=str(spec.state_path), detail=str(e))


def judge(spec, item, f, st, t):
    """The event this item's facts make against its state, or None; `st` is the item's state, updated in place."""
    kind = item["kind"]
    base = {"spec": spec.shown, "name": item["name"], "host": item.get("host", "local"), "at": now()}
    if kind == "appears":
        seen = set(st.get("seen", []))
        new = [(p, m) for p, m in f["files"] if f"{p}|{m}" not in seen]
        if f["until"] or not new:
            return None
        st["seen"] = sorted(seen | {f"{p}|{m}" for p, m in new})
        new.sort(key=lambda x: -x[1])
        return {"code": "appeared", **base, "count": len(new), "paths": [p for p, _ in new[:PATHS_SHOWN]],
                "_tail": new[0][0] if len(new) == 1 else None}
    if kind == "grows":
        if f["lines"] is None:
            return {"code": "broken", **base, "detail": f"no file {item['value']}"} if not f["until"] else None
        before, st["lines"] = st.get("lines", item.get("after", 0)), f["lines"]
        if f["until"] or f["lines"] <= before:
            return None
        return {"code": "grew", **base, "count": f["lines"] - before, "path": item["value"],
                "_tail": item["value"], "_last": min(f["lines"] - before, TAIL_LINES)}
    if kind == "stalls":
        if f["until"]:
            st.clear()
            return None
        if st.get("sig") != f["sig"]:
            st.update(sig=f["sig"], since=t)
            return None
        quiet = t - st.get("since", t)
        if quiet < item["quiet"]:
            return None
        st["since"] = t   # the count starts again at the report
        detail = f"no change for {quiet / 60:.0f} min" + ("" if f["sig"][0] else "; no file matches")
        return {"code": "stalled", **base, "detail": detail, "path": f["newest"], "_tail": f["newest"]}
    if kind == "exits":
        if f["alive"] or f["until"]:
            return None
        key = str(f["pid"] or "none")
        if st.get("reported") == key:
            return None
        st["reported"] = key
        detail = f"pid {f['pid']} is gone" if f["pid"] else f"no pid in {item['value']}"
        return {"code": "exited", **base, "detail": detail}
    if kind == "free":
        if f["gib"] is None:
            return {"code": "broken", **base, "detail": f"no path {item['value']}"} if not f["until"] else None
        low = f["gib"] < item["below"]
        was, st["low"] = st.get("low", False), low
        if f["until"] or not low or was:
            return None
        return {"code": "low_space", **base, "detail": f"{f['gib']:.1f} GiB free under {item['value']}, floor "
                                                         f"{item['below']} GiB"}
    if kind == "check":
        if f["until"]:
            return None
        if f["status"] not in (0, 1):
            return {"code": "broken", **base, "detail": f"the check exits {f['status']}", "tail": f.get("err", [])}
        if f["status"] == 1:
            st.pop("reported", None)
            return None
        if st.get("reported") == f["out"]:
            return None
        st["reported"] = f["out"]
        return {"code": "fired", **base, "tail": f["out"]}
    return None


def finish(event, spec, item):
    """The record as printed: the tail read, the hint added, private fields dropped."""
    path = event.pop("_tail", None)
    last = event.pop("_last", None)
    if path:
        lines = tail(item.get("host"), path, spec, spec.timeout)
        event["tail"] = lines[-last:] if last else lines
    event["hint"] = HINTS[event["code"]]
    return event


def round_events(specs, states, fails, t):
    """One round: look, judge every item, and the events found, each with its spec. A host that failed this round is
    unreachable once it has failed FAILS_BEFORE_UNREACHABLE rounds in a row; its items keep their state meanwhile."""
    facts, down = look(specs, fails)
    events = []
    for s, spec in enumerate(specs):
        hosts_down = set()
        for n, item in enumerate(spec.items):
            f = facts.get((s, n))
            if f is None:
                host = item["host"]
                if fails.get(host, 0) >= FAILS_BEFORE_UNREACHABLE and host not in hosts_down:
                    hosts_down.add(host)
                    events.append((spec, item, {"code": "unreachable", "spec": spec.shown, "name": host, "host": host,
                                                "at": now(), "detail": f"{fails[host]} rounds in a row: {down[host]}"}))
                continue
            event = judge(spec, item, f, states[s].setdefault(item["name"], {}), t)
            if event:
                events.append((spec, item, event))
    return events


# ---------------------------------------------------------------- the words

def specs_of(paths):
    specs, seen = [], set()
    for p in paths:
        spec = Spec(p)
        if spec.path not in seen:
            seen.add(spec.path)
            specs.append(spec)
    return specs


def save(spec, state):
    tmp = spec.state_path.with_name(spec.state_path.name + ".tmp")
    tmp.write_text(json.dumps(state, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    os.replace(tmp, spec.state_path)


WAIT = """wait until a round sees events in the specs; print and record them, then exit 1

Each event is one JSON line, its code one of appeared, grew, stalled, exited, low_space, fired, broken, unreachable
(watch.py -h says when each comes), with spec, name, host, at, hint, and where it applies count, paths or path,
detail, and tail (the file's last lines). Two waits on one spec at once: the second exits 2.

Exit codes: 1 events printed (stderr ends with {"summary": ...}); 2 a spec it cannot read or that breaks the form,
a spec another wait holds, an error of its own (stderr's last line {code, hint, ...}). It never exits 0.

Examples:
  watch.py wait runs/watch.json
  # a test event before relying on the route back: a spec {"watch": [{"name": "test", "appears": "TEST"}]},
  # waited on in the background, then: touch TEST
"""


def wait(argv):
    first, _, rest = WAIT.strip().partition("\n")
    p = Parser(prog=f"{SELF} wait", description=first, epilog=rest.strip(),
               formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("specs", metavar="SPEC", nargs="+", help="spec files (watch.py -h has the form)")
    args = p.parse_intermixed_args(argv)
    specs = specs_of(args.specs)
    with contextlib.ExitStack() as stack:
        for spec in specs:
            fh = stack.enter_context(open(spec.events_path, "a", encoding="utf-8"))
            try:
                fcntl.flock(fh, fcntl.LOCK_EX | fcntl.LOCK_NB)
            except BlockingIOError:
                raise Stop("held", "Another wait holds this spec. If it is not a background command of this session, "
                                   "it calls nobody back: stop it (ps shows its command) and wait again.",
                           spec=spec.shown)
            spec.events = fh
        states = [load_state(spec) for spec in specs]
        interval = min(spec.interval for spec in specs)
        fails = {}
        while True:
            t = time.time()
            events = round_events(specs, states, fails, t)
            # recorded before acknowledged, acknowledged before printed: a wait killed at any point loses no event
            done = [(spec, finish(event, spec, item)) for spec, item, event in events]
            for spec, event in done:
                spec.events.write(json.dumps(event, ensure_ascii=False) + "\n")
                spec.events.flush()
            for spec, state in zip(specs, states):
                save(spec, state)
            if done:
                for _, event in done:
                    emit(event)
                counts = {}
                for _, event in done:
                    counts[event["code"]] = counts.get(event["code"], 0) + 1
                emit({"summary": counts}, sys.stderr)
                return ACT
            time.sleep(max(0.0, interval - (time.time() - t)))


ITEMS = """look once: each item's present state, and whether it answers; writes nothing

Use it after writing a spec and before relying on it: an item that does not answer would never report. One JSON line
per item: code ok or not_answering, spec, name, host, kind, until (whether it exists), and the item's present facts
(files, lines, files and newest for stalls, pid and alive, gib, status). Not answering: its host cannot be read, a
pid gone or a pid file without a pid while its until is absent, a stalls item that matches no file, a grows file or
a free path that does not exist, a check that exits other than 0 or 1. An appears item with no file yet answers.

Exit codes: 0 every item answers; 1 some do not (stderr ends with {"summary": ...}); 2 a spec it cannot read or that
breaks the form (stderr's last line {code, hint, ...}).

Examples:
  watch.py items runs/watch.json
  watch.py items runs/watch.json | jq -r 'select(.code == "not_answering") | .name'
"""


def items(argv):
    first, _, rest = ITEMS.strip().partition("\n")
    p = Parser(prog=f"{SELF} items", description=first, epilog=rest.strip(),
               formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("specs", metavar="SPEC", nargs="+", help="spec files (watch.py -h has the form)")
    args = p.parse_intermixed_args(argv)
    specs = specs_of(args.specs)
    facts, down = look(specs, {})
    bad = 0
    for s, spec in enumerate(specs):
        for n, item in enumerate(spec.items):
            line = {"code": "ok", "spec": spec.shown, "name": item["name"], "host": item.get("host", "local"),
                    "kind": item["kind"]}
            f = facts.get((s, n))
            if f is None:
                line.update(code="not_answering", detail=down.get(item.get("host"), ""),
                            hint="Reach the host by its alias yourself; fix the alias or the host first.")
            else:
                line["until"] = f["until"]
                shown = {k: v for k, v in f.items() if k not in ("until", "err")}
                if "files" in shown:
                    shown["files"] = len(shown["files"])
                if shown.get("gib") is not None:
                    shown["gib"] = round(shown["gib"], 1)
                line.update(shown)
                why = silent_why(item, f)
                if why:
                    line.update(code="not_answering", detail=why, hint="Fix the spec, the path or the job's start.")
            bad += line["code"] != "ok"
            emit(line)
    if bad:
        emit({"summary": {"not_answering": bad}}, sys.stderr)
        return ACT
    return OK


def silent_why(item, f):
    """Why an item would never report, or None."""
    kind = item["kind"]
    if f["until"]:
        return None
    if kind == "exits" and not f["alive"]:
        return f"pid {f['pid']} is gone" if f["pid"] else f"no pid in {item['value']}"
    if kind == "stalls" and not f["sig"][0]:
        return "no file matches"
    if kind == "grows" and f["lines"] is None:
        return f"no file {item['value']}"
    if kind == "free" and f["gib"] is None:
        return f"no path {item['value']}"
    if kind == "check" and f["status"] not in (0, 1):
        return f"the check exits {f['status']}" + (f": {' / '.join(f['err'])}" if f.get("err") else "")
    return None


WORD_RUNS = {"wait": wait, "items": items}


def listing():
    width = max(map(len, WORDS)) + 2
    first, _, rest = __doc__.strip().partition("\n")
    words = "\n".join(f"  {word:<{width}}{text}" for word, (_, text) in WORDS.items())
    return f"usage: {SELF} WORD [options] [operands]   ({SELF} WORD -h for each)\n\n{first}\n\nwords:\n{words}\n\n{rest.strip()}\n"


def main(argv=None):
    argv = list(sys.argv[1:] if argv is None else argv)
    word = argv[0] if argv else None
    if word in ("-h", "--help"):
        write(listing())
        return OK
    if word not in WORDS:
        sys.stderr.write(listing())
        emit({"code": "usage", "detail": f"no word {word!r}" if word else "name a word", "hint": f"See {SELF} -h."},
             sys.stderr)
        return CANNOT
    try:
        return WORD_RUNS[word](argv[1:])
    except Stop as stop:
        emit(stop.line, sys.stderr)
        return CANNOT
    except KeyboardInterrupt:
        emit({"code": "interrupted", "hint": "Stopped by a signal: wait again when you want it back."}, sys.stderr)
        return CANNOT
    except Exception as e:   # an error of its own is said, never a silent end
        emit({"code": "crashed", "detail": f"{type(e).__name__}: {e}",
              "hint": "An error in watch.py itself: report it with the spec; wait again meanwhile."}, sys.stderr)
        return CANNOT


if __name__ == "__main__":
    sys.exit(main())
