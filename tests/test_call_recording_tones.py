"""Synthetic call-progress tones must be classified by frequency and cadence without ffmpeg."""
import array
import importlib.util
import math
import random
import unittest
from pathlib import Path

SCRIPT = Path(__file__).resolve().parents[1] / "skills/videos/call-recording-analysis/scripts/tones.py"
spec = importlib.util.spec_from_file_location("tones", SCRIPT)
tones = importlib.util.module_from_spec(spec)
spec.loader.exec_module(tones)


def signal(pattern, freqs, total, amplitude=8000):
    """pattern: (on, off) seconds; None = continuous."""
    samples = array.array("h")
    for n in range(int(total * tones.RATE)):
        t = n / tones.RATE
        on = pattern is None or (t % (pattern[0] + pattern[1])) < pattern[0]
        value = sum(math.sin(2 * math.pi * f * t) for f in freqs) / len(freqs) if on else 0.0
        samples.append(int(amplitude * value))
    return samples


def plans(samples):
    return [p["plan"] for p in tones.analyse(samples)["patterns"]]


class CallRecordingTonesTests(unittest.TestCase):
    def test_brazilian_ringback(self):
        self.assertIn("ringback-425", plans(signal((1.0, 4.0), [425], 15)))

    def test_brazilian_busy(self):
        found = plans(signal((0.25, 0.25), [425], 4))
        self.assertIn("busy-425", found)
        self.assertNotIn("ringback-425", found)

    def test_north_american_ringback_is_not_the_local_plan(self):
        found = plans(signal((2.0, 4.0), [440, 480], 14))
        self.assertIn("ringback-440-480", found)
        self.assertNotIn("ringback-425", found)

    def test_short_bursts_are_reported_as_unmatched_with_their_period(self):
        report = tones.analyse(signal((0.4, 4.9), [425], 11))
        unmatched = [p for p in report["patterns"] if p["plan"] == "unmatched"]
        self.assertEqual(1, len(unmatched))
        self.assertEqual([425], unmatched[0]["freqs"])
        self.assertEqual([5.3], unmatched[0]["period_seconds"])
        self.assertNotIn("ringback-425", [p["plan"] for p in report["patterns"]])

    def test_noise_is_non_tonal_audio(self):
        random.seed(1)
        noise = array.array("h", (random.randint(-8000, 8000) for _ in range(tones.RATE * 2)))
        report = tones.analyse(noise)
        self.assertEqual([], report["patterns"])
        self.assertTrue(report["nonTonalAudio"])


if __name__ == "__main__":
    unittest.main()
