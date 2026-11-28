"""Exercise the checker's process exit status with tiny, on-disk challenge runs."""
import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path


REPO = Path(__file__).resolve().parents[1]
CHECKER = REPO / "training" / "sft" / "bigreader_check.py"


class BigReaderCheckExitTests(unittest.TestCase):
    def run_check(self, problem=None):
        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary)
            small, big = root / "small", root / "big"
            episode = json.loads((REPO / "fixtures" / "protocol_episode.json").read_text(encoding="utf-8"))
            episodes_text = json.dumps(episode) + "\n"
            answers = [{"id": f"{episode['episode_id']}/{p['probe_id']}/{arm}",
                        "answer": p["gold"], "raw": f"Answer: {p['gold']}"}
                       for p in episode["probes"] for arm in ("scope", "crud")]
            names = [f"challenge_p12_ffeb6a87_sft_s{k}" for k in (0, 1, 2)] + ["challenge_p12_ffeb6a87_gold"]
            for name in names:
                source, target = small / name, big / name
                source.mkdir(parents=True)
                target.mkdir(parents=True)
                config = {"reader_version": 3, "max_new_tokens": 160}
                (source / "run_config.json").write_text(json.dumps(config), encoding="utf-8")
                (target / "run_config.json").write_text(json.dumps({**config, "policy_outputs_from": str(source),
                                                                   "answer_model": "fixture-reader"}), encoding="utf-8")
                for run in (source, target):
                    (run / "episodes.jsonl").write_text(episodes_text, encoding="utf-8")
                    (run / "answers.jsonl").write_text("".join(json.dumps(a) + "\n" for a in answers), encoding="utf-8")
                (target / "answer_agent.json").write_text(json.dumps({"model": "fixture-reader", "adapter": None,
                    "lora_modules": 0, "reader_version": 3, "answer_line_missing": {"scope": 0, "crud": 0}}),
                    encoding="utf-8")
            logs = big / "units"
            logs.mkdir()
            if problem != "missing_log":
                (logs / "slurm-br-c-1.out").write_text("host=fixture job=1 split=challenge mode=fixture\n", encoding="utf-8")
            if problem == "changed_memory_input":
                changed = dict(episode, contrast_group="unexpected-change")
                (big / names[0] / "episodes.jsonl").write_text(json.dumps(changed) + "\n", encoding="utf-8")
            return subprocess.run([sys.executable, "-I", str(CHECKER), "--split", "challenge", str(REPO),
                                   str(big), str(small)], capture_output=True, text=True, encoding="utf-8", timeout=20)

    def test_valid_runs_exit_successfully(self):
        result = self.run_check()
        self.assertEqual(result.returncode, 0, result.stdout + result.stderr)
        self.assertIn("PIPELINE CHECKS PASSED", result.stdout)

    def test_missing_job_log_exits_with_failure(self):
        result = self.run_check("missing_log")
        self.assertIn("PIPELINE CHECKS FAILED", result.stdout, result.stderr)
        self.assertEqual(result.returncode, 1, result.stdout + result.stderr)

    def test_changed_source_episodes_exit_with_failure(self):
        result = self.run_check("changed_memory_input")
        self.assertIn("PIPELINE CHECKS FAILED", result.stdout, result.stderr)
        self.assertEqual(result.returncode, 1, result.stdout + result.stderr)


if __name__ == "__main__":
    unittest.main()
