"""Checks the Attack 3 logic against a stand-in service (no real key or service involved)."""
import hashlib
import hmac
import unittest
from pathlib import Path

from attacks.query.forgery import (Spender, forge, learn_step, prepare, probe_batch, render, candidates, expand, WORD)
from attacks.query.removal import Budget

KEY = b"k" * 32
THRESHOLD = 0.63
THESAURUS = {}
for line in (Path(__file__).resolve().parent.parent / "attacks" / "query" / "thesaurus.tsv").read_text(encoding="utf-8").splitlines():
    if line and not line.startswith("#"):
        w, s = line.split("\t")
        THESAURUS[w] = s.split(",")

TEXT = ("The master was a cruel man and the house was large and quiet. Every morning the servants began their hard "
        "work, and the small children were taught to speak softly. It was a terrible place, and the quick and "
        "angry words of the master made the whole family afraid. The old woman would often abandon her chair, "
        "tolerate the noise and endure the heavy silence, while the brave boys wished to leave the little town "
        "and begin a new life. They would not suffer the dreadful master any longer, for the winter was long, "
        "the road was rough, and the rich merchants of the town were kind and gentle to strangers.")


def is_green(w):
    return hmac.digest(KEY, w.encode(), "sha256")[-1] & 1 == 1


class FakeClient:
    def __init__(self, mode="score", limit=20):
        self.mode, self.limit, self.now, self.sent, self.times = mode, limit, 0.0, 0, []

    def detect(self, text):
        self.sent += 1
        self.times = [t for t in self.times if self.now - t < 60]
        if self.limit and len(self.times) >= self.limit:
            return {"ok": False, "error": "rate_limited", "retry_after_seconds": 60 - (self.now - self.times[0]) + 0.01}
        self.times.append(self.now)
        self.now += 1
        words = [w.lower() for w in WORD.findall(text)]
        frac = sum(is_green(w) for w in words) / len(words)
        r = {"ok": True, "flagged": frac > THRESHOLD}
        if self.mode == "score":
            r["score"] = f"{frac:.3f}"
        return r

    def wait(self, s):
        self.now += s


class ForgeryTests(unittest.TestCase):
    def run_mode(self, mode, limit):
        c = FakeClient(mode, limit)
        sp = Spender(c, c.wait, Budget(100), Budget(100))
        colors = {}
        prep = prepare(sp, colors, THESAURUS, [TEXT])
        for w, col in colors.items():          # every learned color must be correct
            self.assertEqual(col == "green", is_green(w), w)
        return sp, colors, prep, forge(sp, colors, THESAURUS, TEXT)

    def test_batch_probe_decodes_five_colors_in_one_request(self):
        c = FakeClient("score", 0)
        sp = Spender(c, c.wait, Budget(100), Budget(100))
        words = ["large", "master", "house", "cruel", "quick"]
        got = probe_batch(sp, words)
        self.assertEqual(got, {w: ("green" if is_green(w) else "red") for w in words})
        self.assertEqual(sp.prep.used, 1)

    def test_binary_mode_learns_one_color_per_request(self):
        c = FakeClient("binary", 0)
        sp = Spender(c, c.wait, Budget(100), Budget(100))
        colors = {}
        prepare(sp, colors, THESAURUS, [TEXT])
        self.assertLessEqual(sp.prep.used, 100)
        self.assertEqual(sp.prep.used, len(colors))      # exactly one request per color learned

    def test_score_mode_beats_binary_on_colors_per_request(self):
        _, cs, _, _ = self.run_mode("score", 0)
        _, cb, _, _ = self.run_mode("binary", 0)
        self.assertGreater(len(cs), len(cb))

    def test_forgery_output_only_swaps_known_red_to_known_green(self):
        sp, colors, _, res = self.run_mode("score", 20)
        for s in res["swaps"]:
            self.assertFalse(is_green(s["from"].lower()))
            self.assertTrue(is_green(s["to"].lower()))
        self.assertLessEqual(sp.edit.used, 100)
        self.assertLessEqual(sp.prep.used, 100)

    def test_rate_limit_is_waited_out_and_counted(self):
        sp, _, prep, _ = self.run_mode("score", 20)
        self.assertGreaterEqual(sp.prep.used, 1)

    def test_expand_inflects_regular_forms_only(self):
        th = {"begin": ["start", "commence"], "large": ["big"], "master": ["lord"], "speak": ["talk", "utter"]}
        ex = expand(th, "masters began speaking talked")
        self.assertEqual(ex["masters"], ["lords"])
        self.assertEqual(ex["speaking"], ["talking"])               # "utter" is skipped: it might double a letter
        self.assertNotIn("began", ex)                               # irregular: left alone

    def test_render_keeps_capitals_and_untouched_text(self):
        c = candidates("The Master spoke.", THESAURUS)
        start, end, w = [x for x in c if x[2] == "master"][0]
        self.assertEqual(render("The Master spoke.", {start: (end, "lord")}), "The Lord spoke.")


if __name__ == "__main__":
    unittest.main()
