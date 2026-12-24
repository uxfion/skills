#!/usr/bin/env -S uv run --quiet --script
# /// script
# requires-python = ">=3.11"
# dependencies = []
# ///
"""watch: waits on long jobs, here or on a host reached over ssh, and returns when one has something for an agent.

While a long job runs, no agent's turn is spent on it: `watch.py wait`, run as a background command of the main agent,
returns only on an event, and that calls the agent back. It is run the same way in Claude Code, which calls the agent
back when a background command ends, and in Codex, which does not: there wait hands the events to the session itself.
In another harness that does neither the project keeps a relay: one message to the session, then it ends, since one
that loops piles up messages behind a long turn. A wait in a subagent's session keeps that subagent alive: a subagent
that launches a job writes its spec, sees `items` answer, hands the spec's path back and ends.

The script makes only the observations that need no judgement. The rest is the agent's, per job: what the job leaves
to be seen (its driver writes a done marker, a failure marker with the failing step and its log's last lines, a pid
file, a log that grows while it advances; a judgement such as a diverging loss becomes a marker the job writes, or an
output the plan names for a look); which items, a quiet time longer than the job's longest normal silence, and an
until on each item that a finished or failed unit makes meaningless, so that one failure wakes the agent once; anything only
this job needs, as a check command; and what to do with an event.

The flow: write the spec beside the job and name its path in the job's README; run `items` until every item answers;
before relying on the route back for the first time in a session, send one test event through it (`wait -h`); wait; on
return (exit 1, which a harness may label as failed), read each record, in what wait printed or in X.events.jsonl,
act, and wait again over the specs of the jobs still running (a finished job's spec is left out: nothing else ends a
wait). A new job joins at any time: a spec of its own under a second wait, or its items added to a spec that is waited
on, which is read again each round. After a restart or a compaction, read each X.events.jsonl first.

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
  "gpus": [INDEX, ...] | "all"
                           cards that need a look, by nvidia-smi: under 20 % busy for 10 minutes, empty or with its
                           memory still held (a hung job, a server without work); under 50 % busy on average over 30
                           minutes (underfed); no longer listed. The same finding comes three times at most, 15
                           minutes apart. With "memory": PERCENT also a card that computes with less than that of its
                           memory in use over 30 minutes. Name every card the project may use now, those without a
                           job too: every marker can read finished while a card stands empty
  "check": COMMAND         a shell command (run by sh on "host" in the login's home directory, or here in the
                           spec's directory): exit 0 with stdout other than the stdout last reported is an event,
                           its last 20 lines the event's tail (stderr is shown only when the check is broken), so a
                           check that prints what it found (the hundreds of a count, the pid on a card) reports
                           each new finding; 1 is quiet; any other status or a timeout means the check is broken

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
exits 0 with new output (again, with the same output, after it was 1); a card three times at most (gone for an hour,
it starts again). What the watcher cannot see is reported on every wait until it can: a host that failed three rounds
in a row (unreachable), a check that is broken, a path that does not exist, nvidia-smi without an answer three rounds
in a row (broken).
Beside each spec X.json: X.events.jsonl, every event appended before it is printed, and X.state.json, what was
reported, when each stalls item last changed and how busy the cards were, so that a new wait goes on where the last
one stopped.

Exit codes, every word: 0 done (stderr empty); 1 something is yours to act on: stdout's lines say what, and stderr
ends with {"summary": ...}; 2 the command cannot go on (a spec it cannot read or that breaks the form above, a spec
another wait holds, an error of its own): stderr's last line is {code, hint, ...}.

A training run on a host, whose driver writes DONE or FAILED_<step>, run.pid and logs, and the project's cards:
  {"watch": [
    {"name": "run ended", "host": "gpu1", "appears": "/data/proj/exp1/DONE"},
    {"name": "a step failed", "host": "gpu1", "appears": "/data/proj/exp1/FAILED_*"},
    {"name": "driver", "host": "gpu1", "exits": "/data/proj/exp1/run.pid", "until": "/data/proj/exp1/DONE"},
    {"name": "log", "host": "gpu1", "stalls": "/data/proj/exp1/logs/*.log", "quiet": 2400, "until": "/data/proj/exp1/DONE"}]}
  {"watch": [{"name": "cards", "host": "gpu1", "gpus": [0, 1]}, {"name": "local card", "gpus": "all"}]}

Examples:
  watch.py items runs/watch.json
  watch.py wait runs/watch.json ../other-line/runs/watch.json    # as a background command of the main agent
"""
import argparse
import base64
import contextlib
import fcntl
import functools
import glob
import hashlib
import json
import math
import os
import re
import shlex
import shutil
import socket
import struct
import subprocess
import sys
import time
from datetime import datetime, timedelta, timezone
from pathlib import Path

SELF = Path(__file__).name
# word: (script, what it does). All of them run here, in watch.py.
WORDS = {
    "wait": (None, "wait until a round sees events in the specs; print and record them, then exit 1"),
    "items": (None, "look once: each item's present state, and whether it answers; writes nothing"),
    "guard": (None, "push to the user's phone when an unattended run stands still; runs outside the session"),
}
OK, ACT, CANNOT = 0, 1, 2
KINDS = ("appears", "grows", "stalls", "exits", "free", "gpus", "check")
KEYS = {"name", "host", "until", "quiet", "below", "after", "memory", *KINDS}
CHECK_LINES = 20   # the output of a check kept: what identifies its finding, and the event's tail
FAILS_BEFORE_UNREACHABLE = 3
END = "END-OF-PROBE"   # the probe's last line: a reply without it was cut short, and counts as a failed round
TAIL_LINES, TAIL_BYTES, PATHS_SHOWN = 20, 4096, 5
IDLE_UTIL, IDLE_FOR, EMPTY_MEMORY = 20, 600, 30   # percent, seconds, percent
FED_UTIL, FED_OVER = 50, 1800
LOOKED_AWAY = 300   # a card not seen for this long: what it did meanwhile is unknown, and its count starts again
REMINDERS, REMIND_EVERY, FORGET_AFTER = 3, 900, 3600   # a finding gone for FORGET_AFTER starts again at one
# three looks a second apart, since one falls easily between two batches; a driver that hangs ends the first look
GPU_LOOKS = ("for s in 1 2 3; do timeout 15 nvidia-smi --query-gpu=index,utilization.gpu,memory.used,memory.total "
             "--format=csv,noheader,nounits || exit 1; [ $s = 3 ] || sleep 1; done")
HINTS = {
    "appeared": "Read the file: act on what it says, then wait again.",
    "grew": "Read the new lines: act on them, then wait again.",
    "stalled": "Nothing changed for the quiet time: look at the job (the tail is its newest file) before deciding.",
    "exited": "The process is gone and its until has not appeared: read its log, find why, then decide.",
    "low_space": "Free space before the job fills the disk, or stop what fills it.",
    "fired": "The check's condition holds: act on it.",
    "cards": "Empty: give it the queue's next run. Memory held: a hung job, or a server without work; look at its "
             "process. Underfed: a larger batch, more loader workers, or a second job beside it. Another person's job: "
             "leave it.",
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
        self.unread = None
        try:
            self.changed = os.stat(self.path).st_mtime_ns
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
        elif kind == "gpus":
            if value != "all" and not (isinstance(value, list) and value and len(set(map(str, value))) == len(value)
                                       and all(isinstance(x, int) and not isinstance(x, bool) and x >= 0 for x in value)):
                self.bad(f'{name}: gpus takes a list of card indices, or "all"')
            if "memory" in item and (isinstance(item["memory"], bool) or not isinstance(item["memory"], (int, float))
                                     or not 0 < item["memory"] <= 100):
                self.bad(f"{name}: memory is a percentage")
        elif not isinstance(value, str) or not value:
            self.bad(f"{name}: {kind} takes one {'command' if kind == 'check' else 'path'}")
        if "quiet" in item and kind != "stalls" or "below" in item and kind != "free" or "after" in item and kind != "grows" \
                or "memory" in item and kind != "gpus":
            self.bad(f"{name}: quiet goes with stalls, below with free, after with grows, memory with gpus")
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
    elif kind == "gpus":
        try:
            done = subprocess.run(["sh", "-c", GPU_LOOKS], stdin=subprocess.DEVNULL, stdout=subprocess.PIPE,
                                  stderr=subprocess.STDOUT, text=True, timeout=spec.timeout)
            read_cards(out, done.stdout.splitlines())
        except subprocess.TimeoutExpired:
            read_cards(out, ["timed out"])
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


def read_cards(out, lines):
    """GPU_LOOKS' lines into out["cards"], {index: [(percent busy, percent of memory used), ...]}, and out["err"],
    the last line that is no card's: why there is none."""
    out["cards"], out["err"] = {}, []
    for line in lines:
        try:
            index, busy, used, total = (float(x) for x in line.split(","))
            out["cards"].setdefault(int(index), []).append((busy, 100 * used / total))
        except (ValueError, ZeroDivisionError):
            out["err"] = [line] if line.strip() else out["err"]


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
        elif kind == "gpus":
            lines.append(f"( {GPU_LOOKS} ) 2>&1 </dev/null | while IFS= read -r l; do printf 'N\\t{i}\\t%s\\n' \"$l\"; done")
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
        elif item["kind"] == "gpus":
            read_cards(out[i], [line.split("\t", 2)[2] for line in done.stdout.splitlines() if line.startswith(f"N\t{i}\t")])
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
    if kind == "gpus":
        if f["until"]:
            st.clear()
            return None
        st["failed"] = 0 if f["cards"] else st.get("failed", 0) + 1
        if st["failed"]:   # one look that fails is no news, as with a host
            return {"code": "broken", **base, "detail": "nvidia-smi shows no card", "tail": f["err"]} \
                if st["failed"] >= FAILS_BEFORE_UNREACHABLE else None
        lines = cards_to_look_at(item, f["cards"], st, t, max(LOOKED_AWAY, 3 * spec.interval))
        return {"code": "cards", **base, "tail": lines} if lines else None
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


def cards_to_look_at(item, cards, st, t, looked_away):
    """A line for each card whose finding is due for a reminder; `st` keeps the cards' looks and what was said."""
    found, looks = {}, st.setdefault("looks", {})
    mean = lambda xs: sum(xs) / len(xs)
    for card in sorted(cards) if item["value"] == "all" else item["value"]:
        if card not in cards:
            found[card, "missing"] = "nvidia-smi no longer lists it"
            continue
        past = looks.get(str(card), [])
        if past and t - past[-1][0] > looked_away:
            past = []
        busy, memory = zip(*cards[card])
        past = [p for p in past if t - p[0] <= FED_OVER + looked_away] + [[t, max(busy), mean(busy), max(memory)]]
        looks[str(card)] = past
        seen, held = t - past[0][0], past[-1][3]
        lately = [p for p in past if t - p[0] <= IDLE_FOR]
        longer = [p for p in past if t - p[0] <= FED_OVER]
        if seen >= IDLE_FOR and all(p[1] < IDLE_UTIL for p in lately):
            since = next((p[0] for p in reversed(past) if p[1] >= IDLE_UTIL), past[0][0])
            kind = "empty" if held < EMPTY_MEMORY else "idle, memory held"
            found[card, kind] = f"{kind}: nothing computed for {(t - since) / 60:.0f} min, {held:.0f} % of its memory held"
        # the last minutes count on their own too: a job that has just started is not blamed for the wait before it
        elif seen >= FED_OVER and mean([p[2] for p in longer]) < FED_UTIL and mean([p[2] for p in lately]) < FED_UTIL:
            found[card, "underfed"] = f"underfed: {mean([p[2] for p in longer]):.0f} % busy over {FED_OVER / 60:.0f} min, " \
                                      f"{held:.0f} % of its memory held"
        elif seen >= FED_OVER and mean([p[3] for p in longer]) < item.get("memory", 0):
            found[card, "memory"] = f"room left: {mean([p[3] for p in longer]):.0f} % of its memory held over " \
                                    f"{FED_OVER / 60:.0f} min, {mean([p[2] for p in longer]):.0f} % busy"
    said = st["said"] = {k: v for k, v in st.get("said", {}).items() if t - v["last"] <= FORGET_AFTER}
    lines = []
    for (card, kind), text in found.items():
        record = said.setdefault(f"{card} {kind}", {"first": t, "times": 0})
        record["last"] = t
        if record["times"] < REMINDERS and t >= record["first"] + record["times"] * REMIND_EVERY:
            record["times"] += 1
            lines.append(f"card {card} {text} (reminder {record['times']} of {REMINDERS})")
    return lines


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

Each event is one JSON line, its code one of appeared, grew, stalled, exited, low_space, cards, fired, broken,
unreachable (watch.py -h says when each comes), with spec, name, host, at, hint, and where it applies count, paths or
path, detail, and tail (the file's last lines). Two waits on one spec at once: the second exits 2.

In Codex (CODEX_THREAD_ID) the events, without their tails, also go into the session as a tool's output: into the turn
that runs, or a new one. A session that is not on Codex's local server (one started with -c, say) gets them as a
queued message, read after its turn. The summary says which: delivered.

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
    began = time.time()
    try:
        events = wait_for(specs)
    except Exception as e:
        if time.time() - began > 60:   # before that the agent still sees the command end
            to_codex(f"`watch.py wait` ended by an error, and nothing is watched now: {type(e).__name__}: {e}")
        raise
    counts = {}
    for event in events:
        emit(event)
        counts[event["code"]] = counts.get(event["code"], 0) + 1
    again = shlex.join([SELF, "wait", *(spec.shown for spec in specs)])
    way = to_codex("\n".join([
        f"From a monitor, not from the user. Act on each event (its tail is in X.events.jsonl beside the spec), then run "
        f"`{again}` in the background again, without the specs of finished jobs.",
        *(json.dumps({k: v for k, v in event.items() if k != "tail"}, ensure_ascii=False) for event in events)]))
    emit({"summary": counts, **({"delivered": way} if way else {})}, sys.stderr)
    return ACT


def to_codex(text):
    """Hands the text to the Codex session this command runs in, and says how; None outside Codex."""
    thread = os.environ.get("CODEX_THREAD_ID")
    if not thread or harness() == "claude":
        return None
    try:
        codex_turn(thread, text)
        return "into the session"
    except Exception:   # not on the local server, or a server that speaks otherwise: the documented command is left
        pass
    for attempt in range(3):
        time.sleep(3 * attempt)
        try:
            done = subprocess.run(["codex", "queue", "--thread", thread, "--message", text], stdin=subprocess.DEVNULL,
                                  capture_output=True, text=True, timeout=60)
            if done.returncode == 0:
                return "queued for after its turn"
            why = (done.stderr.strip().splitlines() or [f"exit {done.returncode}"])[-1]
        except (OSError, subprocess.TimeoutExpired) as e:
            why = type(e).__name__
    return f"not delivered: {why}"


def harness():
    """The nearest of the processes above this one that is a harness: one may have been started from the other, and
    then its environment holds the variables of both."""
    pid = os.getppid()
    while pid > 1:
        try:
            name = Path(f"/proc/{pid}/comm").read_text().strip()
            if name in ("claude", "codex"):
                return name
            pid = int(Path(f"/proc/{pid}/stat").read_text().rpartition(")")[2].split()[1])
        except (OSError, ValueError, IndexError):
            break
    return None


def codex_turn(thread, text):
    """turn/start with a tool's output, on Codex's local app server (learn.chatgpt.com/docs/app-server.md): JSON-RPC in
    WebSocket frames over its Unix socket. An idle session starts a turn on it, a busy one takes it into its turn."""
    home = os.environ.get("CODEX_HOME") or Path.home() / ".codex"
    with socket.socket(socket.AF_UNIX) as s:
        s.settimeout(20)
        s.connect(os.path.realpath(Path(home, "app-server-control", "app-server-control.sock")))
        s.sendall(b"GET / HTTP/1.1\r\nHost: localhost\r\nUpgrade: websocket\r\nConnection: Upgrade\r\n"
                  b"Sec-WebSocket-Version: 13\r\nSec-WebSocket-Key: " + base64.b64encode(os.urandom(16)) + b"\r\n\r\n")
        with s.makefile("rb") as replies:
            if b" 101 " not in replies.readline():
                raise ValueError("no websocket")
            while replies.readline().strip():
                pass

            def send(message):
                data, mask = json.dumps(message).encode(), os.urandom(4)
                size = struct.pack(">BH", 0xFE, len(data)) if len(data) < 65536 else struct.pack(">BQ", 0xFF, len(data))
                s.sendall(b"\x81" + size + mask + bytes(b ^ mask[i % 4] for i, b in enumerate(data)))

            def receive():
                data = b""
                while True:
                    first, size = struct.unpack(">BB", replies.read(2))
                    size = struct.unpack(">H", replies.read(2))[0] if size == 126 else \
                        struct.unpack(">Q", replies.read(8))[0] if size == 127 else size
                    part = replies.read(size)
                    if first & 15 < 3:   # text and its continuations; pings are left alone, the exchange is short
                        data += part
                        if first & 128:
                            return json.loads(data)

            def call(number, method, params):
                send({"id": number, "method": method, "params": params})
                while (reply := receive()).get("id") != number or "method" in reply:
                    pass
                return reply["result"]   # an error has none: the thread is not loaded here

            call(1, "initialize", {"clientInfo": {"name": "watch", "title": "watch.py", "version": "1"}})
            send({"method": "initialized"})
            call(2, "turn/start", {"threadId": thread, "input": [], "toolOutput": {"name": "watch", "output": text}})


def wait_for(specs):
    """The events of the first round that has any, recorded and acknowledged."""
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
        fails = {}
        while True:
            t = time.time()
            specs = [reread(spec) for spec in specs]
            events = round_events(specs, states, fails, t)
            events += [(spec, {}, {"code": "broken", "spec": spec.shown, "name": "the spec itself", "host": "local",
                                   "at": now(), "detail": spec.unread["detail"]})
                       for spec in specs if spec.unread and spec.unread["rounds"] == FAILS_BEFORE_UNREACHABLE]
            # recorded before acknowledged, acknowledged before printed: a wait killed at any point loses no event
            done = [(spec, finish(event, spec, item)) for spec, item, event in events]
            for spec, event in done:
                spec.events.write(json.dumps(event, ensure_ascii=False) + "\n")
                spec.events.flush()
            for spec, state in zip(specs, states):
                save(spec, state)
            if done:
                return [event for _, event in done]
            time.sleep(max(0.0, min(spec.interval for spec in specs) - (time.time() - t)))


def reread(spec):
    """The spec as its file is now, so that a job is added to a wait by adding its items. One that cannot be read, half
    written perhaps, leaves the last good one at work, and is an event once it stays so."""
    try:
        changed = os.stat(spec.path).st_mtime_ns
        if changed == spec.changed:
            return spec
        new = Spec(spec.path)
        new.shown, new.events = spec.shown, spec.events
        return new
    except (OSError, Stop) as e:
        why = e.line.get("detail") or e.line["hint"] if isinstance(e, Stop) else type(e).__name__
        spec.unread = {"rounds": (spec.unread or {"rounds": 0})["rounds"] + 1, "detail": why}
        return spec


ITEMS = """look once: each item's present state, and whether it answers; writes nothing

Use it after writing a spec and before relying on it: an item that does not answer would never report. One JSON line
per item: code ok or not_answering, spec, name, host, kind, until (whether it exists), and the item's present facts
(files, lines, files and newest for stalls, pid and alive, gib, status). Not answering: its host cannot be read, a pid
gone or a pid file without a pid while its until is absent, a stalls item that matches no file, a grows file or a free
path that does not exist, a check that exits other than 0 or 1, a card nvidia-smi does not list. An appears item with
no file yet answers.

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
                if "cards" in shown:   # the last of the three looks
                    shown["cards"] = {c: f"{x[-1][0]:.0f} % busy, {x[-1][1]:.0f} % of memory" for c, x in f["cards"].items()}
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
    if kind == "gpus" and not f["cards"]:
        return "nvidia-smi shows no card" + (f": {f['err'][0]}" if f["err"] else "")
    if kind == "gpus" and item["value"] != "all" and (gone := [c for c in item["value"] if c not in f["cards"]]):
        return f"nvidia-smi lists no card {', '.join(map(str, gone))}"
    if kind == "check" and f["status"] not in (0, 1):
        return f"the check exits {f['status']}" + (f": {' / '.join(f['err'])}" if f.get("err") else "")
    return None


GUARD = """push to the user's phone when an unattended run stands still; runs outside the session

RUN is the run's document (docs/goals/), whose first line says 进行中 while the run is on. A session that is killed
takes its waits with it, and a turn that fails on the service or the login may have no turn after it: nothing inside
the session can tell the user. The guard is a systemd user service of its own. Every minute it looks for a sign of
life: the harness's session files of this project change (the agent or a subagent works), or a `watch.py wait` on a
spec of this project runs and the agent has moved since its last event. After 30 minutes without one it pushes once
through Bark (~/.config/bark/config.json: server_url, device_key), and again only when the run has moved in between.

Start it when the run starts, and again in the session that takes the run up: the new guard replaces the old one. The
first start pushes a message too, and fails where that push does. It ends by itself once the document's first line no
longer says 进行中, and with the machine. Each push leaves a line in `journalctl --user -u UNIT`.

Exit codes: 0 the guard is on (one line: code guarding, unit, sessions, hint); 2 there is no guard (stderr's last line
{code, hint, ...}).

Examples:
  watch.py guard docs/goals/20261224-main-line.md
  watch.py guard --sessions "$HOME/.other-harness/sessions/*.db*" docs/goals/20261224-main-line.md
"""


def guard(argv):
    first, _, rest = GUARD.strip().partition("\n")
    p = Parser(prog=f"{SELF} guard", description=first, epilog=rest.strip(),
               formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("run", metavar="RUN", help="the run's document")
    p.add_argument("--sessions", metavar="GLOB", action="append",
                   help="files that change while the agent works; Claude Code's and Codex's are found without it")
    p.add_argument("--after", metavar="SECONDS", type=float, default=1800, help="how long without a sign (default 1800)")
    p.add_argument("--every", metavar="SECONDS", type=float, default=60, help="time between looks (default 60)")
    p.add_argument("--here", action="store_true", help="guard in this process, as the service does")
    p.add_argument("--no-test", action="store_true", help="push nothing at the start")
    args = p.parse_intermixed_args(argv)
    doc = Path(args.run).resolve()
    if not run_is_on(doc):
        raise Stop("not_on", "Start it on the document of a run that is on: its first line says 进行中.", run=args.run)
    root = next((d for d in doc.parents if (d / ".git").exists()), doc.parent)
    sessions = [os.path.abspath(g) for g in args.sessions or sessions_here()]
    if not last_moved(sessions, root):
        raise Stop("no_sessions", "Name the files this harness writes while the agent works: --sessions GLOB.",
                   sessions=sessions)
    bark()
    if args.here:
        return stand_guard(doc, root, sessions, args)
    if not shutil.which("systemd-run"):
        raise Stop("no_systemd", "Without a service manager a guard would die with the session: go on without one, and "
                                 "tell the user.")
    unit = f"watch-guard-{re.sub(r'[^A-Za-z0-9]+', '-', root.name)}-{hashlib.sha256(str(root).encode()).hexdigest()[:8]}"
    on = subprocess.run(["systemctl", "--user", "is-active", "--quiet", unit]).returncode == 0
    if on:
        subprocess.run(["systemctl", "--user", "stop", unit])
    # the interpreter itself: the environment uv made for this call may be gone while the guard still runs
    done = subprocess.run(["systemd-run", "--user", "--collect", "--quiet", "--service-type=notify", f"--unit={unit}",
                           os.path.realpath(sys.executable), str(Path(__file__).resolve()), "guard", "--here",
                           *(["--no-test"] if on else []), f"--after={args.after}", f"--every={args.every}",
                           *(f"--sessions={g}" for g in sessions), str(doc)], capture_output=True, text=True)
    if done.returncode != 0:
        raise Stop("not_started", "No guard is on. Most likely its first push failed: the same call with --here says why.",
                   unit=unit, detail=(done.stderr.strip().splitlines() or [""])[-1])
    emit({"code": "guarding", "run": args.run, "unit": unit, "sessions": sessions,
          "hint": f"It ends with the run; systemctl --user stop {unit} ends it now."})
    return OK


def stand_guard(doc, root, sessions, args):
    if not args.no_test and (why := push(f"{root.name}：无人值守开始", "要是停住了没人接，会推到这里。")):
        raise Stop("push_failed", "Repair the Bark settings or the connection, then start the guard again.", detail=why)
    if address := os.environ.get("NOTIFY_SOCKET"):   # tells systemd-run that the start is done
        with socket.socket(socket.AF_UNIX, socket.SOCK_DGRAM) as s:
            s.sendto(b"READY=1", "\0" + address[1:] if address[0] == "@" else address)
    alive_at = looked = seen = time.time()
    told = None   # the standstill the user knows of, by when it began
    while True:
        time.sleep(args.every)
        t = time.time()
        on = run_is_on(doc)
        if on is False or on is None and t - seen > args.after:   # a file being saved or synced is unreadable for a moment
            return OK
        seen = seen if on is None else t
        moved = last_moved(sessions, root)
        if t - looked > args.every + LOOKED_AWAY or waited_for(root, moved):   # the machine slept, or a wait is on
            alive_at = t
        alive_at, looked = max(alive_at, moved), t
        if t - alive_at >= args.after and told != alive_at:
            since = datetime.fromtimestamp(alive_at, BEIJING).strftime("%H:%M")
            why = push(f"{root.name}：无人值守停住了",
                       f"{since} 起没有动静，也没有监控在等。打开会话看一眼，说一声「继续」。")
            told = told if why else alive_at   # one that failed is tried again at the next look
            emit({"code": "push_failed" if why else "pushed", "at": now(), "since": since, "detail": why})


def run_is_on(doc):
    """Whether the document's first line says so; None when it cannot be read."""
    try:
        with open(doc, encoding="utf-8") as fh:
            line = fh.readline().strip()
    except (OSError, UnicodeDecodeError):
        return None
    return "进行中" in line if line else None


def sessions_here():
    """Globs of the session files of the harness this command was called from."""
    out, env = [], os.environ
    if sid := env.get("CLAUDE_CODE_SESSION_ID"):
        home = Path(env.get("CLAUDE_CONFIG_DIR") or Path.home() / ".claude")
        out += [f"{glob.escape(str(f.parent))}/**/*.jsonl" for f in home.glob(f"projects/*/{sid}.jsonl")]
    if env.get("CODEX_THREAD_ID"):
        home = env.get("CODEX_HOME") or str(Path.home() / ".codex")
        out.append(f"{glob.escape(home)}/sessions/**/rollout-*.jsonl")
    return out


def last_moved(sessions, root):
    """When a session file of this project last changed, or 0."""
    newest = 0
    for f in (f for g in sessions for f in glob.iglob(g, recursive=True)):
        try:
            changed = os.stat(f).st_mtime
            if changed > newest and (not os.path.basename(f).startswith("rollout-") or rollout_of(f, root)):
                newest = changed
        except (OSError, ValueError, KeyError, TypeError):   # gone, or its first line is not written yet
            continue
    return newest


@functools.lru_cache(maxsize=None)
def rollout_of(path, root):
    """Codex keeps the sessions of all projects together; the first line of each names its directory."""
    with open(path, encoding="utf-8") as fh:
        return Path(json.loads(fh.readline())["payload"]["cwd"]).resolve().is_relative_to(root)


def waited_for(root, moved):
    """Whether a wait on this project's specs runs whose last event the agent has answered: the wait of a relay that
    loops is there again at once, whether or not the agent took up what it delivered."""
    for proc in Path("/proc").glob("[0-9]*"):
        try:
            argv, cwd = (proc / "cmdline").read_bytes().decode("utf-8", "replace").split("\0"), os.readlink(proc / "cwd")
        except OSError:
            continue
        at = next((i for i, a in enumerate(argv[:-1]) if os.path.basename(a) == SELF and argv[i + 1] == "wait"), None)
        specs = [Path(cwd, a) for a in argv[at + 2:] if a and a[0] != "-"] if at is not None else []
        if any(p.resolve().is_relative_to(root) for p in specs):
            files = [stat(f"{str(p).removesuffix('.json')}.events.jsonl") for p in specs]
            events = [st.st_mtime for st in files if st and st.st_size]   # empty: made when the wait began
            if max(events, default=0) <= moved:
                return True
    return False


def bark():
    path = Path.home() / ".config" / "bark" / "config.json"
    try:
        settings = json.loads(path.read_text(encoding="utf-8"))
        return settings["server_url"].rstrip("/") + "/push", settings["device_key"]
    except (OSError, ValueError, KeyError, TypeError, AttributeError) as e:
        raise Stop("no_bark", f"{path} needs server_url and device_key: ask the user for them.", detail=type(e).__name__)


def push(title, body):
    """None once Bark took it, else why not, in words that hold neither the key nor the request."""
    import urllib.error, urllib.request   # here, since it takes 0.1 s, and every other call goes without it
    try:
        url, key = bark()
        data = json.dumps({"device_key": key, "title": title, "body": body, "group": "how-we-work"}).encode()
        request = urllib.request.Request(url, data=data, headers={"Content-Type": "application/json; charset=utf-8"})
        with urllib.request.urlopen(request, timeout=20):
            return None
    except urllib.error.HTTPError as e:
        return f"http {e.code}"
    except Stop as e:
        return e.line["code"]
    except Exception as e:
        return type(getattr(e, "reason", e)).__name__


WORD_RUNS = {"wait": wait, "items": items, "guard": guard}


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
