# /// script
# requires-python = ">=3.11"
# dependencies = []
# ///
"""End-to-end tests of watch.py: each case writes a spec, runs the command as an agent would, and reads what it
printed and recorded. A host is reached through a stand-in `ssh` first on PATH, which runs the remote program in a
local shell; a host named in the file $FAKE_SSH_DOWN fails as an unreachable one does. Times are short and real.

  uv run how-we-work/tests/test_watch.py
"""
import http.server
import json
import os
import shutil
import socket
import struct
import subprocess
import sys
import tempfile
import threading
import time
import unittest
from pathlib import Path

SCRIPT = Path(__file__).resolve().parents[1] / "scripts" / "watch.py"
FAKE_SSH = """#!/bin/sh
# a stand-in ssh: skips its options, fails for a host listed in $FAKE_SSH_DOWN, runs the rest here
while [ $# -gt 0 ]; do case "$1" in -o) shift 2;; -*) shift;; *) break;; esac; done
host=$1; shift
if [ -n "$FAKE_SSH_DOWN" ] && grep -qx "$host" "$FAKE_SSH_DOWN" 2>/dev/null; then
  echo "ssh: connect to host $host port 22: No route to host" >&2; exit 255
fi
case "$*" in tail*) [ -e "$FAKE_SSH_SLOW_TAIL" ] && sleep 5;; esac
if [ -e "$FAKE_SSH_CUT" ]; then sh -c "$*" | head -n 1; exit 0; fi
exec sh -c "$*"
"""


class Case(unittest.TestCase):
    def setUp(self):
        self.tmp = Path(tempfile.mkdtemp())
        self.addCleanup(shutil.rmtree, self.tmp)
        bin_ = self.tmp / "bin"
        bin_.mkdir()
        (bin_ / "ssh").write_text(FAKE_SSH)
        (bin_ / "ssh").chmod(0o755)
        self.down = self.tmp / "down"
        self.slow, self.cut = self.tmp / "slow-tail", self.tmp / "cut"
        self.env = {**os.environ, "PATH": f"{bin_}:{os.environ['PATH']}", "FAKE_SSH_DOWN": str(self.down),
                    "FAKE_SSH_SLOW_TAIL": str(self.slow), "FAKE_SSH_CUT": str(self.cut)}
        self.env.pop("CODEX_THREAD_ID", None)  # Keep test events out of the caller's live session.
        self.procs = []

    def tearDown(self):
        for p in self.procs:
            if p.poll() is None:
                p.kill()
                p.wait()
            for pipe in (p.stdout, p.stderr):
                if pipe:
                    pipe.close()

    def spec(self, items, name="watch.json", **top):
        path = self.tmp / name
        path.write_text(json.dumps({"interval": 0.1, **top, "watch": items}))
        return path

    def run_watch(self, *args, timeout=10):
        return subprocess.run([sys.executable, str(SCRIPT), *map(str, args)], capture_output=True, text=True,
                              env=self.env, timeout=timeout)

    def wait(self, *specs, timeout=10):
        """watch.py wait: (exit status, events printed), or (None, []) when it was still waiting at the timeout."""
        try:
            done = self.run_watch("wait", *specs, timeout=timeout)
        except subprocess.TimeoutExpired:
            return None, []
        return done.returncode, [json.loads(line) for line in done.stdout.splitlines()]

    def background(self, *specs):
        p = subprocess.Popen([sys.executable, str(SCRIPT), "wait", *map(str, specs)], stdout=subprocess.PIPE,
                             stderr=subprocess.PIPE, text=True, env=self.env)
        self.procs.append(p)
        return p

    def sleeper(self):
        p = subprocess.Popen(["sleep", "60"])
        self.procs.append(p)
        return p


class Appears(Case):
    def test_a_marker_there_before_the_first_wait_is_reported(self):
        (self.tmp / "DONE").write_text("all 3 units\n")
        status, events = self.wait(self.spec([{"name": "done", "appears": "DONE"}]))
        self.assertEqual(status, 1)
        self.assertEqual([(e["code"], e["name"], e["count"]) for e in events], [("appeared", "done", 1)])
        self.assertEqual(events[0]["tail"], ["all 3 units"])

    def test_reported_once_and_again_when_written_anew(self):
        spec = self.spec([{"name": "failed", "appears": "FAILED"}])
        (self.tmp / "FAILED").write_text("step 2\n")
        self.assertEqual(self.wait(spec)[0], 1)
        self.assertEqual(self.wait(spec, timeout=1.5), (None, []), "the same file is not reported twice")
        os.utime(self.tmp / "FAILED", (time.time() + 5, time.time() + 5))
        status, events = self.wait(spec)
        self.assertEqual((status, events[0]["code"]), (1, "appeared"), "written again after a repair")

    def test_many_files_make_one_record_with_a_count(self):
        (self.tmp / "errors").mkdir()
        for i in range(40):
            (self.tmp / "errors" / f"e{i}.txt").write_text("x\n")
        status, events = self.wait(self.spec([{"name": "errors", "appears": "errors/*"}]))
        self.assertEqual(len(events), 1)
        self.assertEqual(events[0]["count"], 40)
        self.assertLessEqual(len(events[0]["paths"]), 5)
        self.assertNotIn("tail", events[0])


class Stalls(Case):
    def test_silent_while_the_files_change_then_reported_with_the_newest_tail(self):
        log = self.tmp / "train.log"
        log.write_text("step 0\n")
        p = self.background(self.spec([{"name": "train", "stalls": ["*.log"], "quiet": 0.8}]))
        for i in range(1, 12):   # 2.2 s of progress, well past the quiet time
            time.sleep(0.2)
            with log.open("a") as fh:
                fh.write(f"step {i}\n")
        self.assertIsNone(p.poll(), "a job that advances is never a stall")
        out, _ = p.communicate(timeout=5)
        event = json.loads(out.splitlines()[0])
        self.assertEqual((p.returncode, event["code"]), (1, "stalled"))
        self.assertEqual(event["tail"][-1], "step 11")

    def test_still_stalled_is_reported_again_after_each_quiet_time(self):
        (self.tmp / "train.log").write_text("step 0\n")
        spec = self.spec([{"name": "train", "stalls": "train.log", "quiet": 0.6}])
        self.assertEqual(self.wait(spec)[1][0]["code"], "stalled")
        start = time.monotonic()
        self.assertEqual(self.wait(spec)[1][0]["code"], "stalled")
        self.assertGreater(time.monotonic() - start, 0.4, "a whole quiet time again, not at once")

    def test_a_new_wait_keeps_the_stall_clock(self):
        (self.tmp / "train.log").write_text("step 0\n")
        spec = self.spec([{"name": "train", "stalls": "train.log", "quiet": 600}])
        self.assertEqual(self.wait(spec, timeout=1), (None, []))
        path = self.tmp / "watch.state.json"
        state = json.loads(path.read_text())
        state["train"]["since"] -= 601   # as if that wait had begun ten minutes ago
        path.write_text(json.dumps(state))
        status, events = self.wait(spec, timeout=5)
        self.assertEqual((status, events[0]["code"]), (1, "stalled"), "the clock went on from the first wait")


class Exits(Case):
    def test_a_dead_process_is_reported(self):
        p = self.sleeper()
        pidfile = self.tmp / "job.pid"
        pidfile.write_text(f"{p.pid}\n")
        w = self.background(self.spec([{"name": "job", "exits": "job.pid"}]))
        time.sleep(0.5)
        self.assertIsNone(w.poll())
        p.kill()
        p.wait()
        out, _ = w.communicate(timeout=5)
        self.assertEqual(json.loads(out.splitlines()[0])["code"], "exited")

    @unittest.skipUnless(Path("/proc/self/stat").exists(), "a process's state is read from /proc")
    def test_a_process_that_ended_and_was_not_reaped_is_gone_here_and_on_a_host(self):
        p = self.sleeper()
        p.kill()                            # not waited for: it stays a zombie, which a signal 0 still reaches
        deadline = time.monotonic() + 5
        while Path(f"/proc/{p.pid}/stat").read_text().rpartition(")")[2].split()[0] != "Z" and time.monotonic() < deadline:
            time.sleep(0.02)
        for host in ({}, {"host": "h1"}):
            with self.subTest(**host):
                status, events = self.wait(self.spec([{"name": "job", "exits": p.pid, **host}], name=f"z{len(host)}.json"), timeout=3)
                self.assertEqual([e["code"] for e in events], ["exited"])

    def test_one_failure_wakes_once(self):
        """A unit writes FAILED and its process ends: only the marker is reported, not the exit nor a stall."""
        p = self.sleeper()
        (self.tmp / "unit.log").write_text("step 1\n")
        until = ["DONE", "FAILED"]
        spec = self.spec([{"name": "failed", "appears": "FAILED"},
                          {"name": "driver", "exits": p.pid, "until": until},
                          {"name": "progress", "stalls": "unit.log", "quiet": 0.3, "until": until}])
        (self.tmp / "FAILED").write_text("step 2: CUDA out of memory\n")
        p.kill()
        p.wait()
        status, events = self.wait(spec)
        self.assertEqual([e["code"] for e in events], ["appeared"])
        self.assertEqual(self.wait(spec, timeout=1.5), (None, []))

    def test_a_clean_finish_is_not_an_exit(self):
        p = self.sleeper()
        spec = self.spec([{"name": "driver", "exits": p.pid, "until": "DONE"}])
        (self.tmp / "DONE").write_text("")
        p.kill()
        p.wait()
        self.assertEqual(self.wait(spec, timeout=1.5), (None, []))


class Grows(Case):
    def test_lines_written_before_the_first_wait_count(self):
        """A subagent launches, the main agent arms minutes later: what the ledger got meanwhile is not lost."""
        (self.tmp / "stops.jsonl").write_text('{"card": 1}\n')
        status, events = self.wait(self.spec([{"name": "stops", "grows": "stops.jsonl"}]))
        self.assertEqual([(e["code"], e["count"]) for e in events], [("grew", 1)])

    def test_after_skips_old_history(self):
        ledger = self.tmp / "stops.jsonl"
        ledger.write_text('{"card": 1}\n{"card": 2}\n')
        p = self.background(self.spec([{"name": "stops", "grows": "stops.jsonl", "after": 2}]))
        time.sleep(0.6)
        self.assertIsNone(p.poll(), "the lines it found are not news")
        with ledger.open("a") as fh:
            fh.write('{"card": 3}\n')
        out, _ = p.communicate(timeout=5)
        event = json.loads(out.splitlines()[0])
        self.assertEqual((event["code"], event["count"], event["tail"]), ("grew", 1, ['{"card": 3}']))


class Check(Case):
    def test_exit_0_fires_1_is_quiet_other_is_broken_every_time(self):
        spec = self.spec([{"name": "enough", "check": "[ -e flag ]"}])
        self.assertEqual(self.wait(spec, timeout=1.2), (None, []))
        (self.tmp / "flag").write_text("")
        self.assertEqual(self.wait(spec)[1][0]["code"], "fired")
        self.assertEqual(self.wait(spec, timeout=1.2), (None, []), "still true: not news")
        broken = self.spec([{"name": "typo", "check": "echo oops >&2; exit 3"}], name="broken.json")
        for _ in range(2):   # what the watcher cannot see is said on every wait
            status, events = self.wait(broken)
            self.assertEqual((events[0]["code"], events[0]["tail"]), ("broken", ["oops"]))

    def test_a_counter_reports_each_new_step_through_a_program_beside_the_spec(self):
        """Every 3 receipts, as an adapter the agent writes: it looks once, prints what it found, keeps no state."""
        (self.tmp / "receipts").mkdir()
        (self.tmp / "every3.sh").write_text('n=$(ls receipts | wc -l); s=$((n / 3 * 3)); [ "$s" -gt 0 ] && echo "$s receipts"\n')
        spec = self.spec([{"name": "every 3", "check": "sh every3.sh"}])
        for i in range(3):
            (self.tmp / "receipts" / f"{i}.json").write_text("{}")
        self.assertEqual(self.wait(spec)[1][0]["tail"], ["3 receipts"])
        (self.tmp / "receipts" / "3.json").write_text("{}")
        self.assertEqual(self.wait(spec, timeout=1.2), (None, []), "4 is the same step as 3")
        for i in (4, 5):
            (self.tmp / "receipts" / f"{i}.json").write_text("{}")
        self.assertEqual(self.wait(spec)[1][0]["tail"], ["6 receipts"])

    def test_a_deadline(self):
        spec = self.spec([{"name": "deadline", "check": f'[ $(date +%s) -ge {int(time.time()) + 2} ] && echo "past the deadline"'}])
        start = time.monotonic()
        status, events = self.wait(spec)
        self.assertEqual(events[0]["tail"], ["past the deadline"])
        self.assertGreater(time.monotonic() - start, 0.5)

    def test_a_hung_check_is_broken_not_a_hung_round(self):
        status, events = self.wait(self.spec([{"name": "hang", "check": "sleep 30"}], timeout=0.5), timeout=10)
        self.assertEqual(events[0]["code"], "broken")


class Free(Case):
    def test_under_the_floor_and_a_missing_path(self):
        status, events = self.wait(self.spec([{"name": "disk", "free": ".", "below": 10**9},
                                              {"name": "gone", "free": "/no/such/path", "below": 1}]))
        self.assertEqual(sorted(e["code"] for e in events), ["broken", "low_space"])


class Gpus(Case):
    """nvidia-smi is a stand-in that prints the file `smi`: index, percent busy, MiB used, MiB in all. The minutes before
    a round are written into the state file, as a wait that had looked every minute would have left them."""

    def setUp(self):
        super().setUp()
        self.smi = self.tmp / "smi"
        for name, text in (("nvidia-smi", f'cat "{self.smi}" 2>/dev/null || {{ echo "NVML: Driver mismatch" >&2; exit 18; }}'),
                           ("sleep", ":")):
            stub = self.tmp / "bin" / name
            stub.write_text(f"#!/bin/sh\n{text}\n")
            stub.chmod(0o755)

    def cards(self, **now):
        self.smi.write_text("".join(f"{k[1:]}, {busy}, {used}, 1000\n" for k, (busy, used) in now.items()))

    def before(self, name="cards", said=None, ago=0, **minutes):
        """c0=[(minutes, busy, memory), ...] oldest first, the last ending `ago` minutes back."""
        looks = {}
        for card, spans in minutes.items():
            t = time.time() - 60 * (ago + sum(n for n, _, _ in spans))
            looks[card[1:]] = rows = []
            for n, busy, memory in spans:
                for _ in range(n):
                    rows.append([t, busy, busy, memory])
                    t += 60
        (self.tmp / "watch.state.json").write_text(json.dumps({name: {"looks": looks, "said": said or {}}}))

    def lines(self, spec):
        status, events = self.wait(spec, timeout=1.5)
        self.assertTrue(status is None or [e["code"] for e in events] == ["cards"], events)
        return events[0]["tail"] if events else []

    def test_an_empty_card_and_one_that_only_holds_memory_here_and_on_a_host(self):
        for where in ({}, {"host": "h1"}):
            spec = self.spec([{"name": "cards", "gpus": [0, 1, 2], **where}])
            self.cards(c0=(0, 10), c1=(0, 700), c2=(97, 900))
            self.before(c0=[(5, 98, 80), (12, 0, 1)], c1=[(12, 3, 70)], c2=[(12, 97, 90)])
            first, second = self.lines(spec)
            self.assertRegex(first, r"^card 0 empty: nothing computed for 1[23] min, 1 % .*\(reminder 1 of 3\)$")
            self.assertRegex(second, r"^card 1 idle, memory held: .* 70 % of its memory held")

    def test_a_short_gap_between_two_jobs_is_quiet(self):
        self.cards(c0=(0, 10))
        self.before(c0=[(30, 98, 80), (6, 0, 1)])
        self.assertEqual(self.lines(self.spec([{"name": "cards", "gpus": "all"}])), [])

    def test_three_reminders_fifteen_minutes_apart_then_silence(self):
        spec = self.spec([{"name": "cards", "gpus": [0]}])
        self.cards(c0=(0, 10))
        for since, times, expected in ((0, 0, 1), (5, 1, 0), (16, 1, 1), (31, 2, 1), (59, 3, 0)):
            now = time.time()
            said = {"0 empty": {"first": now - 60 * since, "last": now - 60, "times": times}} if times else {}
            self.before(c0=[(30, 0, 1)], said=said)
            self.assertEqual(len(self.lines(spec)), expected, f"{since} min after the first, {times} given")

    def test_an_underfed_card_but_not_a_job_that_has_just_started(self):
        spec = self.spec([{"name": "cards", "gpus": [0, 1, 2]}])
        self.cards(c0=(27, 400), c1=(97, 900), c2=(0, 900))
        self.before(c0=[(32, 27, 40)], c1=[(18, 0, 1), (13, 97, 90)], c2=[(28, 96, 90), (4, 0, 90)])
        only, = self.lines(spec)
        self.assertRegex(only, r"^card 0 underfed: 27 % busy over 30 min, 40 % of its memory held")

    def test_what_a_card_did_while_nobody_looked_is_not_guessed(self):
        self.cards(c0=(0, 10))
        self.before(c0=[(12, 0, 1)], ago=20)
        self.assertEqual(self.lines(self.spec([{"name": "cards", "gpus": [0]}])), [])

    def test_memory_is_reported_only_where_asked_for(self):
        self.cards(c0=(97, 200))
        for extra, expected in (({}, 0), ({"memory": 35}, 1)):
            self.before(c0=[(32, 97, 20)])
            self.assertEqual(len(self.lines(self.spec([{"name": "cards", "gpus": [0], **extra}]))), expected)

    def test_a_card_gone_and_a_driver_that_does_not_answer(self):
        spec = self.spec([{"name": "cards", "gpus": [0, 3]}])
        self.cards(c0=(97, 900))
        self.assertIn("card 3 nvidia-smi no longer lists it", self.lines(spec)[0])
        done = self.run_watch("items", spec)
        self.assertEqual((done.returncode, json.loads(done.stdout)["detail"]), (1, "nvidia-smi lists no card 3"))
        self.smi.unlink()
        for where in ({}, {"host": "h1"}):
            status, events = self.wait(self.spec([{"name": "cards", "gpus": [0], **where}], name="dead.json"))
            self.assertEqual((events[0]["code"], events[0]["tail"]), ("broken", ["NVML: Driver mismatch"]))

    def test_until_ends_it_and_the_form_is_checked(self):
        self.cards(c0=(0, 10))
        self.before(c0=[(12, 0, 1)])
        (self.tmp / "ENDED").write_text("")
        self.assertEqual(self.lines(self.spec([{"name": "cards", "gpus": [0], "until": "ENDED"}])), [])
        for item in ({"gpus": []}, {"gpus": "0"}, {"gpus": [0, 0]}, {"gpus": [0], "memory": 0}, {"free": ".", "below": 1, "memory": 5}):
            self.assertEqual(self.run_watch("items", self.spec([{"name": "x", **item}], name="bad.json")).returncode, 2, item)


class Guard(Case):
    """Bark is a local server that keeps what it is sent; HOME holds its settings and the harness's session files."""

    def setUp(self):
        super().setUp()
        self.pushes, self.answer = [], 200
        case = self

        class Bark(http.server.BaseHTTPRequestHandler):
            def do_POST(self):
                case.pushes.append(json.loads(self.rfile.read(int(self.headers["Content-Length"]))))
                self.send_response(case.answer)
                self.end_headers()

            def log_message(self, *_):
                pass

        self.server = http.server.ThreadingHTTPServer(("127.0.0.1", 0), Bark)
        threading.Thread(target=self.server.serve_forever, daemon=True).start()
        self.addCleanup(self.server.server_close)
        self.addCleanup(self.server.shutdown)
        self.config = self.tmp / ".config" / "bark" / "config.json"
        self.config.parent.mkdir(parents=True)
        self.config.write_text(json.dumps({"server_url": f"http://127.0.0.1:{self.server.server_port}/",
                                           "device_key": "SECRET"}))
        self.root = self.tmp / "project"
        (self.root / ".git").mkdir(parents=True)
        self.doc = self.root / "run.md"
        self.doc.write_text("状态：进行中（2026-12-24 23:00）\n")
        self.session = self.tmp / ".claude" / "projects" / "-any-name" / "s1.jsonl"
        self.session.parent.mkdir(parents=True)
        self.session.write_text("{}\n")
        for name in ("CODEX_HOME", "CLAUDE_CONFIG_DIR", "NOTIFY_SOCKET"):
            self.env.pop(name, None)
        self.env = {**self.env, "HOME": str(self.tmp), "CLAUDE_CODE_SESSION_ID": "s1", "no_proxy": "*"}

    def guard(self, *args):
        p = subprocess.Popen([sys.executable, str(SCRIPT), "guard", "--here", "--after=1", "--every=0.1", *args,
                              str(self.doc)], stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True, env=self.env)
        self.procs.append(p)
        return p

    def titles(self):
        return [x["title"].partition("：")[2] for x in self.pushes]

    def until(self, n, seconds=5):
        end = time.time() + seconds
        while len(self.pushes) < n and time.time() < end:
            time.sleep(0.05)
        return self.titles()

    def test_one_push_each_time_it_stands_still_and_the_end_of_the_run_ends_it(self):
        p = self.guard()
        self.assertEqual(self.until(2), ["无人值守开始", "无人值守停住了"])
        time.sleep(1.5)
        self.assertEqual(len(self.pushes), 2, "the same standstill is told once")
        sub = self.session.parent / "s1" / "subagents" / "a.jsonl"
        sub.parent.mkdir(parents=True)
        for _ in range(8):
            sub.write_text("{}\n")   # a subagent at work is a sign of life
            time.sleep(0.2)
        self.assertEqual(len(self.pushes), 2)
        self.assertEqual(self.until(3)[2], "无人值守停住了")
        self.doc.write_text("状态：已结束（2026-12-25 09:00；用户：「我在线了」）\n")
        self.assertEqual(p.wait(timeout=3), 0)

    def test_a_wait_is_a_sign_of_life_until_its_event_stands_unanswered(self):
        spec = self.root / "w.json"
        spec.write_text(json.dumps({"interval": 0.1, "watch": [{"name": "done", "appears": "DONE"}]}))
        waiting = self.background(spec)
        self.guard("--no-test")
        time.sleep(2)
        self.assertEqual(self.pushes, [])
        (self.root / "w.events.jsonl").write_text('{"code": "grew"}\n')   # a relay's wait: told, and waiting again
        self.assertIsNone(waiting.poll())
        self.assertEqual(self.until(1), ["无人值守停住了"])

    def test_a_codex_session_of_another_project_is_no_sign(self):
        folder = self.tmp / ".codex" / "sessions" / "2026" / "12" / "24"
        folder.mkdir(parents=True)
        rollout = lambda name, cwd: (folder / f"rollout-{name}.jsonl").write_text(
            json.dumps({"type": "session_meta", "payload": {"cwd": str(cwd)}}) + "\n")
        del self.env["CLAUDE_CODE_SESSION_ID"]
        self.env["CODEX_THREAD_ID"] = "t1"
        rollout("other", self.tmp / "elsewhere")
        self.assertEqual(json.loads(self.guard().communicate(timeout=5)[1])["code"], "no_sessions")
        rollout("ours", self.root / "sub")
        self.guard("--no-test")
        end = time.time() + 2
        while time.time() < end:
            rollout("other", self.tmp / "elsewhere")
            time.sleep(0.1)
        self.assertEqual(self.titles(), ["无人值守停住了"])

    def test_what_cannot_be_guarded_is_refused_and_the_key_stays_out_of_sight(self):
        self.answer = 500
        out, err = self.guard().communicate(timeout=5)
        self.assertEqual((json.loads(err)["code"], json.loads(err)["detail"]), ("push_failed", "http 500"))
        self.assertNotIn("SECRET", out + err)
        self.config.write_text("{}")
        self.assertEqual(json.loads(self.guard().communicate(timeout=5)[1])["code"], "no_bark")
        self.doc.write_text("状态：已结束\n")
        done = self.run_watch("guard", self.doc)
        self.assertEqual((done.returncode, json.loads(done.stderr)["code"]), (2, "not_on"))

    def test_the_service_gets_a_call_it_can_run_and_a_second_start_replaces_the_first(self):
        log = self.tmp / "log"
        for name, text in (("systemd-run", 'while [ "${1#--}" != "$1" ]; do shift; done; exec "$@" >/dev/null 2>&1 &'),
                           ("systemctl", f'echo "$2" >> "{log}"; [ -e "{self.tmp}/on" ]')):
            (self.tmp / "bin" / name).write_text(f"#!/bin/sh\n{text}\n")
            (self.tmp / "bin" / name).chmod(0o755)
        done = self.run_watch("guard", "--every=0.1", self.doc)
        line = json.loads(done.stdout)
        self.assertEqual((done.returncode, line["code"]), (0, "guarding"), done.stderr)
        self.assertRegex(line["unit"], r"^watch-guard-project-[0-9a-f]{8}$")
        self.assertEqual(self.until(1), ["无人值守开始"])
        (self.tmp / "on").write_text("")
        self.assertEqual(self.run_watch("guard", "--every=0.1", self.doc).returncode, 0)
        self.doc.write_text("状态：已结束\n")
        time.sleep(0.8)
        self.assertEqual((log.read_text().split(), len(self.pushes)), (["is-active", "is-active", "stop"], 1))


class Codex(Case):
    """The command runs under a shell copied to the name codex, as it does in a Codex session; an app server and a
    `codex queue` stand in for the two ways into it."""

    def setUp(self):
        super().setUp()
        self.shell = self.tmp / "shell" / "codex"
        self.shell.parent.mkdir()
        shutil.copy(os.path.realpath("/bin/sh"), self.shell)
        self.queued = self.tmp / "queued"
        stub = self.tmp / "bin" / "codex"
        stub.write_text(f'#!/bin/sh\nprintf "%s\\n" "$*" >> "{self.queued}"\n')
        stub.chmod(0o755)
        self.home = Path(tempfile.mkdtemp(dir="/tmp"))   # a socket's path may hold 107 bytes
        self.addCleanup(shutil.rmtree, self.home)
        self.env.update(CODEX_THREAD_ID="t1", CODEX_HOME=str(self.home))
        self.calls = []

    def serve(self, loaded):
        folder = self.home / "app-server-control"
        folder.mkdir()
        listener = socket.socket(socket.AF_UNIX)
        listener.bind(str(folder / "app-server-control.sock"))
        listener.listen()
        self.addCleanup(listener.close)

        def run():
            conn, _ = listener.accept()
            with conn, conn.makefile("rb") as f:
                while f.readline().strip():
                    pass
                conn.sendall(b"HTTP/1.1 101 Switching Protocols\r\nupgrade: websocket\r\n\r\n")
                while head := f.read(2):
                    size = head[1] & 127
                    size = struct.unpack(">H", f.read(2))[0] if size == 126 else size
                    mask, data = f.read(4), f.read(size)
                    message = json.loads(bytes(b ^ mask[i % 4] for i, b in enumerate(data)))
                    self.calls.append(message)
                    if "id" not in message:
                        continue
                    ok = message["method"] == "initialize" or message["params"]["threadId"] in loaded
                    for reply in ({"method": "thread/status/changed", "params": {"pad": "x" * 200}},
                                  {"id": message["id"], **({"result": {}} if ok else {"error": {"code": -32600}})}):
                        body = json.dumps(reply).encode()
                        size = bytes([len(body)]) if len(body) < 126 else struct.pack(">BH", 126, len(body))
                        conn.sendall(b"\x81" + size + body)

        threading.Thread(target=run, daemon=True).start()

    def under_codex(self):
        (self.tmp / "train.log").write_text("SCORES\n")
        spec = self.spec([{"name": "ends", "appears": "train.log"}])
        done = subprocess.run([self.shell, "-c", f'"{sys.executable}" "{SCRIPT}" wait "{spec}"; exit $?'],
                              capture_output=True, text=True, env=self.env, timeout=10)
        self.assertEqual((done.returncode, json.loads(done.stdout)["code"]), (1, "appeared"), done.stderr)
        return json.loads(done.stderr.splitlines()[-1])["delivered"]

    def test_the_events_go_into_the_session_as_a_tools_output(self):
        self.serve(loaded=["t1"])
        self.assertEqual(self.under_codex(), "into the session")
        self.assertEqual([c["method"] for c in self.calls], ["initialize", "initialized", "turn/start"])
        params = self.calls[-1]["params"]
        self.assertEqual((params["threadId"], params["input"], params["toolOutput"]["name"]), ("t1", [], "watch"))
        self.assertIn('"code": "appeared"', params["toolOutput"]["output"])
        self.assertNotIn("SCORES", params["toolOutput"]["output"])
        self.assertFalse(self.queued.exists())

    def test_a_session_not_on_the_server_and_no_server_get_one_queued_message(self):
        for n, start in ((1, lambda: None), (2, lambda: self.serve(loaded=["other"]))):
            start()
            (self.tmp / "watch.state.json").unlink(missing_ok=True)
            self.assertEqual(self.under_codex(), "queued for after its turn")
            self.assertEqual(self.queued.read_text().count("queue --thread t1 --message From a monitor"), n)

    def test_under_claude_code_nothing_is_sent_whatever_the_environment_holds(self):
        claude = self.shell.with_name("claude")
        self.shell.rename(claude)
        self.shell = claude
        with self.assertRaises(KeyError):
            self.under_codex()
        self.assertFalse(self.queued.exists())


class Remote(Case):
    def test_items_on_a_host_one_ssh_globs_expanded_there(self):
        root = self.tmp / "remote root"   # a space: the literal parts are quoted, the globs expand
        (root / "logs").mkdir(parents=True)
        (root / "logs" / "a.log").write_text("epoch 1\n")
        p = self.sleeper()
        (root / "run.pid").write_text(f"{p.pid} extra\n")
        spec = self.spec([{"name": "done", "host": "h1", "appears": f"{root}/DONE*"},
                          {"name": "driver", "host": "h1", "exits": f"{root}/run.pid", "until": f"{root}/DONE*"},
                          {"name": "logs", "host": "h1", "stalls": f"{root}/logs/*.log", "quiet": 30},
                          {"name": "disk", "host": "h1", "free": str(root), "below": 0.001}])
        done = self.run_watch("items", spec)
        lines = {x["name"]: x for x in map(json.loads, done.stdout.splitlines())}
        self.assertEqual(done.returncode, 0, done.stdout)
        self.assertEqual((lines["driver"]["pid"], lines["driver"]["alive"]), (p.pid, True))
        self.assertEqual(lines["logs"]["sig"][0], 1)
        (root / "DONE_ALL").write_text("3 of 3\n")
        p.kill()
        p.wait()
        status, events = self.wait(spec)
        self.assertEqual([(e["code"], e["host"]) for e in events], [("appeared", "h1")])
        self.assertEqual(events[0]["tail"], ["3 of 3"])

    def test_a_check_that_reads_stdin_leaves_the_probe_whole_and_grows_on_a_host(self):
        root = self.tmp / "r"
        root.mkdir()
        (root / "stops.jsonl").write_text('{"card": 1}\n')
        spec = self.spec([{"name": "card taken", "host": "h1", "check": f"cat >/dev/null; [ -e {root}/taken ]"},
                          {"name": "stops", "host": "h1", "grows": f"{root}/stops.jsonl", "after": 1},
                          {"name": "done", "host": "h1", "appears": f"{root}/DONE"}]
                         # a probe longer than a shell's read buffer: what follows the check is still unread
                         + [{"name": f"unit {i}", "host": "h1", "appears": f"{root}/units/{i}/DONE"} for i in range(150)])
        p = self.background(spec)
        time.sleep(0.6)
        self.assertIsNone(p.poll(), p.stderr.read() if p.poll() is not None else "")
        (root / "taken").write_text("")
        with (root / "stops.jsonl").open("a") as fh:
            fh.write('{"card": 2}\n')
        (root / "DONE").write_text("")
        out, _ = p.communicate(timeout=5)
        codes = sorted(json.loads(x)["code"] for x in out.splitlines())
        self.assertEqual(codes, ["appeared", "fired", "grew"], "every item after the check was still probed")

    def test_a_card_taken_names_whose_pids_and_a_check_says_the_same_here_and_there(self):
        root = self.tmp / "r"
        root.mkdir()
        (root / "mine.pids").write_text("100\n")
        (root / "card0.pids").write_text("100\n")
        taken = f"cd {root} && p=$(grep -v -x -f mine.pids card0.pids) && echo \"$p\"; echo checked >&2; [ -n \"$p\" ]"
        spec = self.spec([{"name": "card 0 taken", "host": "h1", "check": taken}])
        p = self.background(spec)
        time.sleep(0.5)
        self.assertIsNone(p.poll())
        (root / "card0.pids").write_text("100\n4711\n4712\n")
        out, _ = p.communicate(timeout=5)
        event = json.loads(out.splitlines()[0])
        self.assertEqual((event["code"], event["tail"]), ("fired", ["4711", "4712"]))
        here = self.spec([{"name": "card 0 taken", "check": taken}], name="here.json")
        self.assertEqual(self.wait(here)[1][0]["tail"], event["tail"], "the same lines on both sides")
        (root / "card0.pids").write_text("100\n4711\n4712\n4800\n")
        self.assertEqual(self.wait(spec)[1][0]["tail"], ["4711", "4712", "4800"], "a new pid is a new finding")

    def test_a_reply_cut_short_is_a_failed_round_not_nothing_yet(self):
        root = self.tmp / "r"
        root.mkdir()
        (root / "DONE").write_text("")
        spec = self.spec([{"name": "a", "host": "h3", "free": str(root), "below": 0.001},
                          {"name": "done", "host": "h3", "appears": f"{root}/DONE"}], interval=0.2)
        self.cut.write_text("")
        status, events = self.wait(spec)
        self.assertEqual([e["code"] for e in events], ["unreachable"])
        self.cut.unlink()
        status, events = self.wait(spec)
        self.assertEqual([e["code"] for e in events], ["appeared"], "the marker was not lost to the cut rounds")

    def test_a_wait_killed_while_reading_a_tail_loses_no_event(self):
        root = self.tmp / "r"
        root.mkdir()
        spec = self.spec([{"name": "failed", "host": "h1", "appears": f"{root}/FAILED"}])
        self.slow.write_text("")
        p = self.background(spec)
        time.sleep(0.4)
        (root / "FAILED").write_text("step 2\n")
        time.sleep(1.0)   # the event is found; its tail is being read
        p.kill()
        p.wait()
        self.slow.unlink()
        status, events = self.wait(spec)
        self.assertEqual([(e["code"], e["tail"]) for e in events], [("appeared", ["step 2"])])

    def test_one_blip_is_quiet_three_rounds_down_is_unreachable(self):
        spec = self.spec([{"name": "done", "host": "h2", "appears": "/nonexistent/DONE"}], interval=0.3)
        p = self.background(spec)
        self.down.write_text("h2\n")
        time.sleep(0.35)
        self.down.write_text("")
        time.sleep(1.2)
        self.assertIsNone(p.poll(), "one failed round is not a host down")
        self.down.write_text("h2\n")
        out, _ = p.communicate(timeout=5)
        event = json.loads(out.splitlines()[0])
        self.assertEqual((event["code"], event["name"]), ("unreachable", "h2"))
        done = self.run_watch("items", spec)
        self.assertEqual((done.returncode, json.loads(done.stdout)["code"]), (1, "not_answering"))


class Records(Case):
    def test_every_event_is_in_the_events_file_and_a_second_wait_is_refused(self):
        spec = self.spec([{"name": "done", "appears": "DONE"}])
        p = self.background(spec)
        time.sleep(0.4)
        held = self.run_watch("wait", spec)
        self.assertEqual((held.returncode, json.loads(held.stderr.splitlines()[-1])["code"]), (2, "held"))
        (self.tmp / "DONE").write_text("")
        out, err = p.communicate(timeout=5)
        printed = [json.loads(x) for x in out.splitlines()]
        recorded = [json.loads(x) for x in (self.tmp / "watch.events.jsonl").read_text().splitlines()]
        self.assertEqual(printed, recorded)
        self.assertEqual(json.loads(err.splitlines()[-1]), {"summary": {"appeared": 1}})

    def test_several_specs_one_wait(self):
        a = self.spec([{"name": "a", "appears": "A"}], name="a.json")
        b = self.spec([{"name": "b", "appears": "B"}], name="b.json", interval=5)
        (self.tmp / "B").write_text("")
        status, events = self.wait(a, b)
        self.assertEqual([(e["spec"].endswith("b.json"), e["name"]) for e in events], [(True, "b")])
        self.assertTrue((self.tmp / "b.events.jsonl").read_text())
        self.assertFalse((self.tmp / "a.events.jsonl").read_text())


class Edited(Case):
    def test_items_added_to_a_spec_that_is_waited_on_count_from_the_next_round(self):
        spec = self.spec([{"name": "first", "appears": "DONE1"}])
        p = self.background(spec)
        time.sleep(0.5)
        spec.write_text('{"interval": 0.1, "watch": [{"name": "fir')   # caught half written
        time.sleep(0.15)
        self.spec([{"name": "first", "appears": "DONE1"}, {"name": "second", "appears": "DONE2"}])
        time.sleep(0.4)
        self.assertIsNone(p.poll(), "an edit is no event")
        (self.tmp / "DONE2").write_text("")
        out, _ = p.communicate(timeout=5)
        self.assertEqual([json.loads(x)["name"] for x in out.splitlines()], ["second"])

    def test_a_spec_that_stays_broken_or_goes_is_said_and_the_old_items_still_count(self):
        for ruin in (lambda spec: spec.write_text("{"), lambda spec: spec.unlink()):
            spec = self.spec([{"name": "first", "appears": "DONE"}])
            p = self.background(spec)
            time.sleep(0.4)
            ruin(spec)
            out, _ = p.communicate(timeout=5)
            event = json.loads(out)
            self.assertEqual((event["code"], event["name"]), ("broken", "the spec itself"))


class Items(Case):
    def test_what_would_never_report_does_not_answer(self):
        p = self.sleeper()
        spec = self.spec([{"name": "alive", "exits": p.pid},
                          {"name": "nopid", "exits": "missing.pid"},
                          {"name": "nologs", "stalls": "logs/*.log", "quiet": 60},
                          {"name": "notyet", "appears": "DONE"},
                          {"name": "finished", "exits": "missing.pid", "until": "here"}])
        (self.tmp / "here").write_text("")
        done = self.run_watch("items", spec)
        codes = {x["name"]: x["code"] for x in map(json.loads, done.stdout.splitlines())}
        self.assertEqual(codes, {"alive": "ok", "nopid": "not_answering", "nologs": "not_answering",
                                 "notyet": "ok", "finished": "ok"})
        self.assertEqual(done.returncode, 1)
        self.assertEqual(json.loads(done.stderr.splitlines()[-1]), {"summary": {"not_answering": 2}})

    def test_a_spec_out_of_form_is_exit_2(self):
        for items, word in (([{"name": "x", "stalls": "a.log"}], "quiet"),
                            ([{"name": "x", "appears": "A", "stall_seconds": 3}], "unknown"),
                            ([{"name": "x", "appears": "A"}, {"name": "x", "grows": "B"}], "two items")):
            done = self.run_watch("items", self.spec(items))
            last = json.loads(done.stderr.splitlines()[-1])
            self.assertEqual((done.returncode, last["code"]), (2, "bad_spec"))
            self.assertIn(word, last["detail"])
        done = self.run_watch("wait", self.tmp / "nothing.json")
        self.assertEqual(json.loads(done.stderr.splitlines()[-1])["code"], "file_not_found")


if __name__ == "__main__":
    unittest.main()
