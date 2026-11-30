#!/usr/bin/env python3
"""Purpose: Measure call-progress tones (frequency, on/off cadence), silence and non-tonal audio in a call
recording or screen recording, and match them against known tone plans. No network or model calls.
Usage: python3 tones.py <media-file> [--start SECONDS] [--duration SECONDS] [--out report.json]
Last modified: 2026-11-30
"""
from __future__ import annotations

import argparse
import array
import json
import math
import subprocess
import sys
from pathlib import Path

RATE = 8000
FRAME = 800  # 100 ms: 10 Hz resolution separates 440+480 Hz
SILENCE_DBFS = -45.0
TONAL_RATIO = 0.6
STANDARD = [350.0, 400.0, 425.0, 440.0, 450.0, 480.0, 620.0, 913.8, 1370.6, 1776.7]
SWEEP = sorted(set([float(f) for f in range(300, 2010, 10)] + STANDARD))

# Tone plans with published cadences. Anything else is reported as measured, never guessed.
PLANS = [
    {"id": "ringback-425", "label": "Ringback 425 Hz 1 s on / 4 s off (Anatel/ITU-T E.180 plan used in Brazil and much of Europe)",
     "freqs": [425], "on": (0.8, 1.25), "off": (3.5, 4.6)},
    {"id": "busy-425", "label": "Busy 425 Hz 250 ms on / 250 ms off (Anatel plan)",
     "freqs": [425], "on": (0.15, 0.35), "off": (0.15, 0.35)},
    {"id": "dial-425", "label": "Continuous 425 Hz (dial tone)", "freqs": [425], "continuous": 3.0},
    {"id": "ringback-440-480", "label": "Ringback 440+480 Hz 2 s on / 4 s off (North American plan)",
     "freqs": [440, 480], "on": (1.6, 2.4), "off": (3.5, 4.6)},
    {"id": "busy-480-620", "label": "Busy 480+620 Hz 0.5 s on / 0.5 s off (North American plan)",
     "freqs": [480, 620], "on": (0.35, 0.65), "off": (0.35, 0.65)},
]


def decode(path: Path, start: float | None, duration: float | None) -> array.array:
    args = ["ffmpeg", "-v", "error", "-nostdin"]
    if start:
        args += ["-ss", str(start)]
    args += ["-i", str(path)]
    if duration:
        args += ["-t", str(duration)]
    args += ["-vn", "-ac", "1", "-ar", str(RATE), "-f", "s16le", "-"]
    raw = subprocess.run(args, check=True, stdout=subprocess.PIPE).stdout
    samples = array.array("h")
    samples.frombytes(raw[: len(raw) // 2 * 2])
    if sys.byteorder != "little":
        samples.byteswap()
    return samples


def goertzel(frame, freq: float) -> float:
    coeff = 2.0 * math.cos(2.0 * math.pi * freq / RATE)
    s1 = s2 = 0.0
    for x in frame:
        s1, s2 = x + coeff * s1 - s2, s1
    return s1 * s1 + s2 * s2 - coeff * s1 * s2


def spectrum(frame) -> list[tuple[float, float]]:
    """Normalized power per sweep frequency; a pure sinusoid at f gives ~1.0 at f."""
    energy = sum(x * x for x in frame) or 1.0
    try:
        import numpy as np  # optional fast path
        data = np.asarray(frame, dtype=float)
        n = np.arange(len(data))
        out = []
        for f in SWEEP:
            value = abs(np.dot(data, np.exp(-2j * np.pi * f * n / RATE))) ** 2
            out.append((f, 2.0 * value / (len(data) * energy)))
        return out
    except ImportError:
        return [(f, 2.0 * goertzel(frame, f) / (len(frame) * energy)) for f in SWEEP]


def classify(frame) -> dict:
    rms = math.sqrt(sum(x * x for x in frame) / len(frame)) if frame else 0.0
    level = 20 * math.log10(rms / 32768) if rms > 0 else -120.0
    if level < SILENCE_DBFS:
        return {"kind": "silence", "dbfs": round(level, 1)}
    peaks = sorted(spectrum(frame), key=lambda x: -x[1])
    first = peaks[0]
    # A second tone must be well separated from the first (adjacent bins are leakage of the same tone).
    second = next((p for p in peaks[1:] if abs(p[0] - first[0]) >= 35), (0, 0.0))
    if first[1] >= TONAL_RATIO:
        return {"kind": "tone", "freqs": [round(first[0], 1)], "dbfs": round(level, 1)}
    if first[1] + second[1] >= TONAL_RATIO and second[1] >= 0.2:
        return {"kind": "tone", "freqs": sorted([round(first[0], 1), round(second[0], 1)]), "dbfs": round(level, 1)}
    return {"kind": "other", "dbfs": round(level, 1)}


def same(a: dict, b: dict) -> bool:
    if a["kind"] != b["kind"]:
        return False
    if a["kind"] != "tone":
        return True
    return len(a["freqs"]) == len(b["freqs"]) and all(abs(x - y) <= 30 for x, y in zip(a["freqs"], b["freqs"]))


def segments(samples, offset: float = 0.0) -> list[dict]:
    result: list[dict] = []
    seconds = FRAME / RATE
    for index in range(0, len(samples) - FRAME + 1, FRAME):
        frame = classify(samples[index:index + FRAME])
        start = round(offset + index / RATE, 2)
        if result and same(result[-1], frame):
            result[-1]["end"] = round(start + seconds, 2)
            result[-1]["_levels"].append(frame["dbfs"])
        else:
            result.append({**frame, "start": start, "end": round(start + seconds, 2), "_levels": [frame["dbfs"]]})
    # Absorb single-frame blips (100 ms) into their neighbours so cadence is not split by leakage.
    cleaned: list[dict] = []
    for item in result:
        if cleaned and item["end"] - item["start"] <= seconds + 1e-6 and len(result) > 2:
            cleaned[-1]["end"] = item["end"]
            continue
        if cleaned and same(cleaned[-1], item):
            cleaned[-1]["end"] = item["end"]
            cleaned[-1]["_levels"] += item["_levels"]
            continue
        cleaned.append(item)
    for item in cleaned:
        levels = item.pop("_levels")
        item["dbfs"] = round(sum(levels) / len(levels), 1)
        item["duration"] = round(item["end"] - item["start"], 2)
    return cleaned


def matches(freqs: list[float], plan: dict) -> bool:
    return len(freqs) == len(plan["freqs"]) and all(abs(a - b) <= 20 for a, b in zip(sorted(freqs), plan["freqs"]))


def cadences(items: list[dict]) -> list[dict]:
    found = []
    for plan in PLANS:
        tones = [s for s in items if s["kind"] == "tone" and matches(s["freqs"], plan)]
        if not tones:
            continue
        if "continuous" in plan:
            longest = max(t["duration"] for t in tones)
            if longest >= plan["continuous"]:
                found.append({"plan": plan["id"], "label": plan["label"], "evidence": f"{longest:.2f} s continuous"})
            continue
        ons = [t["duration"] for t in tones]
        offs = [b["start"] - a["end"] for a, b in zip(tones, tones[1:])]
        ok_on = [x for x in ons if plan["on"][0] <= x <= plan["on"][1]]
        ok_off = [x for x in offs if plan["off"][0] <= x <= plan["off"][1]]
        if len(ok_on) >= 2 and len(ok_off) >= 1:
            found.append({"plan": plan["id"], "label": plan["label"], "cycles": len(ok_on),
                          "first": tones[0]["start"], "last": tones[-1]["end"],
                          "on_seconds": sorted(set(round(x, 2) for x in ons)), "off_seconds": sorted(set(round(x, 2) for x in offs))})
    matched = {f["plan"] for f in found}
    groups: dict[tuple, list[dict]] = {}
    for s in items:
        if s["kind"] == "tone":
            groups.setdefault(tuple(round(f / 25) * 25 for f in s["freqs"]), []).append(s)
    for key, tones in groups.items():
        if any(matches(list(key), p) for p in PLANS if p["id"] in matched):
            continue
        starts = [t["start"] for t in tones]
        found.append({"plan": "unmatched", "label": "Tone with a cadence outside the known plans; report the measurement only",
                      "freqs": list(key), "bursts": len(tones), "first": starts[0],
                      "on_seconds": sorted(set(t["duration"] for t in tones)),
                      "period_seconds": sorted(set(round(b - a, 2) for a, b in zip(starts, starts[1:])))})
    sit = [s for s in items if s["kind"] == "tone" and any(abs(s["freqs"][0] - f) <= 25 for f in (913.8, 1370.6, 1776.7))]
    for a, b, c in zip(sit, sit[1:], sit[2:]):
        if a["freqs"][0] < b["freqs"][0] < c["freqs"][0] and c["start"] - a["start"] < 1.5:
            found.append({"plan": "sit", "label": "Special Information Tone (ITU-T E.180, three rising tones before an announcement)",
                          "first": a["start"]})
            break
    return found


def analyse(samples, offset: float = 0.0) -> dict:
    items = segments(samples, offset)
    return {
        "sampleRate": RATE,
        "duration": round(len(samples) / RATE, 2),
        "segments": items,
        "patterns": cadences(items),
        "nonTonalAudio": [{"start": s["start"], "end": s["end"]} for s in items if s["kind"] == "other" and s["duration"] >= 0.3],
    }


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("media", type=Path)
    parser.add_argument("--start", type=float)
    parser.add_argument("--duration", type=float)
    parser.add_argument("--out", type=Path)
    args = parser.parse_args()
    report = analyse(decode(args.media, args.start, args.duration), args.start or 0.0)
    report["source"] = args.media.name
    text = json.dumps(report, ensure_ascii=False, indent=2)
    if args.out:
        args.out.write_text(text + "\n", encoding="utf-8")
    print(text)


if __name__ == "__main__":
    main()
