"""Opt-in integration tests using the installed CLIs and a disposable tmux server."""
import datetime
import fcntl
import importlib.machinery
import importlib.util
import json
import os
from pathlib import Path
import shlex
import subprocess
import sys
import tempfile
import time
import unittest
from unittest.mock import patch


ROOT = Path(__file__).resolve().parents[1]
SHIM = ROOT / "agent-auto-stop"
NOTIFY = Path.home() / ".local/bin/agent-notify"
TIMER = Path.home() / ".local/bin/agent-timer"
RULE = "agent-auto-stop-qualification"
MESSAGE = "# Isolated test — ✓\n\n- multiline Markdown\n\tcode: $(literal)\n"
RECEIVER = r"""
import os
from pathlib import Path
import sys
import tty

tty.setraw(0)
rule = "─" * 40

def draw(draft):
    body = draft.replace("\n", "\r\n  ") if draft else "\x1b[2mAsk anything\x1b[0m"
    os.write(1, ("\x1b[?2004h\x1b[2J\x1b[H" + rule + "\r\n› " + body
                 + "\r\n" + rule + "\r\n\x1b[2;3H").encode())

draft = ""
draw(draft)
with Path(sys.argv[1]).open("wb", buffering=0) as log:
    while True:
        data = os.read(0, 4096)
        log.write(data)
        if data == b"\r":
            draft = ""
        else:
            draft += data.decode().replace("\x1b[200~", "").replace("\x1b[201~", "")
        draw(draft)
"""


@unittest.skipUnless(os.environ.get("AGENT_AUTO_STOP_LIVE_TEST") == "1",
                     "requires an explicitly enabled disposable host tmux test")
class Integration(unittest.TestCase):
    def setUp(self):
        self.addCleanup(os.umask, os.umask(0o077))
        self.root = Path(self.enterContext(tempfile.TemporaryDirectory(prefix="auto-stop-test-")))
        self.socket = self.root / "tmux.sock"
        self.env = {"PATH": "/usr/bin:/bin", "HOME": str(Path.home()), "LANG": "C.UTF-8"}
        self.state = self.root / "notify-state"
        self.watcher_env = {**self.env, "XDG_STATE_HOME": str(self.state)}
        self.log_dir = self.root / "logs"
        self.received = self.root / "received"
        self.other = self.root / "other"
        self.receiver = self.root / "receiver.py"
        self.receiver.write_text(RECEIVER, encoding="utf-8")
        (self.root / "codex").symlink_to("/usr/bin/python3")
        self.receiver_command = shlex.join(map(str, (
            self.root / "codex", self.receiver, self.received)))
        self.tmux("-f", "/dev/null", "new-session", "-d", "-s", "fixture",
                  "-x", "180", "-y", "70", self.receiver_command)
        self.addCleanup(self.tmux, "kill-server", check=False)
        other_command = shlex.join(map(str, (self.root / "codex", self.receiver, self.other)))
        self.tmux("split-window", "-d", "-h", "-t", "fixture:0.0", other_command)
        self.target = self.tmux("display-message", "-p", "-t", "fixture:0.0", "#{pane_id}").stdout.strip()
        self.wait_for(lambda: self.received.exists() and self.other.exists())
        self.message = self.root / "test.md"
        self.message.write_bytes(MESSAGE.replace("\n", "\r\n").encode())
        self.binding = self.root / "binding.json"
        self.bind(self.target)
        self.config = self.root / "notify.json"
        self.codex_home = self.root / "codex-home"
        self.rollout = self.codex_home / "sessions/rollout-fixture.jsonl"
        self.rollout.parent.mkdir(parents=True)
        self.meta = {"source": "cli", "creator_account_id": "fixture-account",
                     "creator_user_id": "fixture-user"}
        self.rollout.write_text(json.dumps({"type": "session_meta", "payload": self.meta}) + "\n")
        self.reset = int(time.time()) + 3600
        self.state.joinpath("agent-notify").mkdir(parents=True, mode=0o700)
        self.state.joinpath("agent-notify/codex-installed").write_text(str(time.time() - 30))
        self.make_config()

    def command(self, *args, check=True, env=None, input=None):
        result = subprocess.run(list(map(str, args)), env=env or self.env, cwd="/",
                                capture_output=True, text=True, input=input, timeout=20)
        if check:
            self.assertEqual(result.returncode, 0, result.stdout + result.stderr)
        return result

    def tmux(self, *args, **options):
        return self.command("/usr/bin/tmux", "-u", "-S", self.socket, *args, **options)

    def bind(self, pane, check=True, document=None, binding=None):
        return self.command(SHIM, "bind", binding or self.binding,
                            "--timer", TIMER, "--socket", self.socket, "--pane", pane,
                            "--document", document or self.message, "--log-dir", self.log_dir,
                            "--rule", RULE, "--timer-state-home", self.root / "timer-state",
                            check=check)

    def deliver(self, *, manual=True, binding=None, input=None):
        options = ["--manual"] if manual else []
        return self.command(SHIM, "deliver", binding or self.binding, *options, check=False, input=input)

    def make_config(self, pushover=None):
        config = {
            "usage": {
                "commands": {"shim": {"argv": [str(SHIM), "deliver", str(self.binding)],
                                      "timeout_seconds": 45}},
                "rules": [{"id": RULE, "agent": "codex", "window": "weekly",
                           "bucket": "codex", "remaining": [3], "actions": ["pushover", "shim"]}],
            },
        }
        if pushover:
            config["pushover"] = pushover
        self.config.write_text(json.dumps(config))
        self.config.chmod(0o600)

    @staticmethod
    def wait_for(predicate, timeout=12):
        deadline = time.monotonic() + timeout
        while time.monotonic() < deadline:
            result = predicate()
            if result:
                return result
            time.sleep(0.15)
        raise AssertionError("timed out waiting for isolated test evidence")

    def start_watcher(self):
        watcher = subprocess.Popen(
            [str(NOTIFY), "--config", str(self.config), "watch-codex",
             "--codex-home", str(self.codex_home)], env=self.watcher_env, cwd="/",
            stdin=subprocess.DEVNULL, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
        self.addCleanup(self.stop_watcher, watcher)
        return watcher

    @staticmethod
    def stop_watcher(watcher):
        if watcher.poll() is None:
            watcher.terminate()
            watcher.wait(timeout=5)

    def observation(self, used, minutes=10080):
        row = {"timestamp": datetime.datetime.now(datetime.timezone.utc).isoformat(),
               "type": "event_msg", "payload": {"type": "token_count", "rate_limits": {
                   "limit_id": "codex", "secondary": {
                       "used_percent": used, "window_minutes": minutes, "resets_at": self.reset},
               }}}
        with self.rollout.open("a") as log:
            log.write(json.dumps(row) + "\n")
        return row

    def report(self):
        result = self.command(NOTIFY, "--config", self.config, "usage",
                              env=self.watcher_env, check=False)
        return json.loads(result.stdout) if result.returncode == 0 else {}

    def wait_meter(self, remaining, reported_reset=None):
        def cached():
            return next((w for w in self.report().get("windows", [])
                         if w["window"] == "weekly" and w["remaining_percent"] == remaining
                         and (reported_reset is None or w["reset_at"] == reported_reset)), None)

        self.wait_for(cached)

    def wait_outcomes(self, count):
        def finished():
            rows = self.report().get("action_outcomes", [])
            if len(rows) == count and all(r["status"] not in ("running", "pending") for r in rows):
                return rows

        return self.wait_for(finished)

    def assert_bytes(self, count):
        injected = ("\x1b[200~" + MESSAGE.removesuffix("\n") + "\x1b[201~\r").encode()
        self.wait_for(lambda: self.received.read_bytes() == injected * count)
        self.assertEqual(self.other.read_bytes(), b"")

    def test_manual_exact_bytes_full_document_and_guarded_refusals(self):
        result = self.deliver()
        self.assertEqual(result.returncode, 0, result.stdout + result.stderr)
        payload = json.loads(result.stdout)
        self.assertEqual(payload["application_acceptance"], "unverified")
        self.assertTrue(Path(payload["log"]).is_file())
        self.assert_bytes(1)
        # Use a harmless document of comparable size on the same guarded path.
        full_text = (ROOT / "stop-and-compact.md").read_text()
        long_message = self.root / "long.md"
        long_message.write_text(full_text.replace("Pause and save a recovery checkpoint",
                                                  "Disposable receiver test fixture"))
        long_binding = self.root / "long-binding.json"
        self.bind(self.target, document=long_message, binding=long_binding)
        previous = self.received.read_bytes()
        long_result = self.deliver(binding=long_binding)
        self.assertEqual(long_result.returncode, 0, long_result.stdout + long_result.stderr)
        wire = b"\x1b[200~" + long_message.read_bytes().removesuffix(b"\n") + b"\x1b[201~\r"
        self.wait_for(lambda: self.received.read_bytes() == previous + wire)
        self.assertEqual(self.other.read_bytes(), b"")
        missing = self.bind("%9999", check=False, binding=self.root / "bad.json")
        self.assertEqual(missing.returncode, 10, missing.stdout)
        self.tmux("send-keys", "-l", "-t", self.target, "draft")
        self.wait_for(lambda: self.received.read_bytes().endswith(b"draft"))
        refusal = self.deliver()
        self.assertEqual(refusal.returncode, 4, refusal.stdout)
        self.assertEqual(json.loads(refusal.stdout)["timer_stage"], "UNSAFE_INPUT_STATE")
        self.assertEqual(self.received.read_bytes(), previous + wire + b"draft")
        self.tmux("respawn-pane", "-k", "-t", self.target, self.receiver_command)
        stale = self.deliver()
        self.assertEqual(stale.returncode, 10, stale.stdout)
        self.assertEqual(json.loads(stale.stdout)["stage"], "refused")

    def test_watcher_threshold_replay_reset_and_pushover_failure(self):
        watcher = self.start_watcher()
        self.observation(96)
        self.observation(99, minutes=300)
        self.wait_meter(4)
        self.assertEqual(self.report()["action_outcomes"], [])
        anchor = self.reset
        self.reset = anchor + 1
        self.observation(96)
        self.wait_meter(4, reported_reset=self.reset)
        self.reset = anchor
        self.observation(97)
        rows = self.wait_outcomes(2)
        self.assertEqual({r["lane"]: r["status"] for r in rows},
                         {"command": "completed", "pushover": "delivery_unconfirmed"})
        self.assert_bytes(1)
        self.observation(98)
        self.wait_meter(2)
        self.assertEqual(len(self.report()["action_outcomes"]), 2)
        self.stop_watcher(watcher)
        self.start_watcher()
        self.observation(99)
        self.wait_meter(1)
        self.assertEqual(len(self.report()["action_outcomes"]), 2)
        self.reset += 3600
        self.observation(96)
        self.wait_meter(4)
        self.observation(98)  # Jump over the threshold in the new period.
        self.wait_outcomes(4)
        self.assert_bytes(2)
        self.tmux("kill-pane", "-t", self.target)
        self.reset += 3600
        # The updated watcher needs a real usage drop to establish an early reset.
        self.observation(96)
        self.wait_meter(4)
        self.observation(97)
        final_rows = self.wait_outcomes(6)[:2]
        self.assertEqual({r["lane"]: (r["status"], r["exit_code"]) for r in final_rows},
                         {"command": ("failed", 10), "pushover": ("delivery_unconfirmed", None)})
        self.assert_bytes(2)

    def test_mock_pushover_acceptance_with_failed_real_command(self):
        # Simulated valid credentials and a patched transport. No provider traffic.
        self.make_config({"token": "a" * 30, "user": "b" * 30})
        self.binding.unlink()
        loader = importlib.machinery.SourceFileLoader("auto_stop_notify_fixture", str(NOTIFY))
        spec = importlib.util.spec_from_loader(loader.name, loader)
        module = importlib.util.module_from_spec(spec)
        with patch.dict(sys.modules, {loader.name: module}), patch.dict(os.environ, self.watcher_env):
            loader.exec_module(module)
            record = self.observation(97)
            observations = list(module.codex_usage(self.meta, record))
            settings = module.usage_settings(module.load_config(self.config))
            with module.usage_db() as db:
                self.assertTrue(module.record_usage(db, observations, settings, self.config, time.time()))
                module.kick_usage_workers(db, self.config, ("command",))
            # Keep the patched Pushover worker in this process while the command
            # worker runs the unmodified installed CLI in a detached process.
            fd = os.open(self.root / "mock-pushover.lock", os.O_CREAT | os.O_RDWR, 0o600)
            fcntl.flock(fd, fcntl.LOCK_EX)
            with patch.object(module, "push") as push:
                module.run_usage_worker(self.config, "pushover", fd)
                push.assert_called_once()
                self.assertIn("3% remaining", push.call_args.args[2])
            rows = self.wait_outcomes(2)
        self.assertEqual({r["lane"]: (r["status"], r["exit_code"]) for r in rows},
                         {"command": ("failed", 11), "pushover": ("accepted", None)})
        self.assertEqual(self.received.read_bytes(), b"")
        self.assertEqual(self.other.read_bytes(), b"")

    def test_event_age_refuses_without_typing(self):
        event = {"schema": 1, "type": "usage_threshold", "agent": "codex",
                 "window": "weekly", "bucket": "codex", "matches": [{"rule": RULE}],
                 "observed_at": time.time() - 90, "reset_at": self.reset}
        result = self.deliver(manual=False, input=json.dumps(event) + "\n")
        self.assertEqual(result.returncode, 10, result.stdout)
        self.assertIn("timestamp", result.stdout)
        self.assertEqual(self.received.read_bytes(), b"")


if __name__ == "__main__":
    unittest.main()
