#!/usr/bin/env python3
"""SFX Kit helper: search the kit, show sounds, and turn a cue list into a timed mix.

Standard library only (ffmpeg is needed just for `plan --render`).

  python3 sfx.py search pop appear            # find sounds by what happens on screen
  python3 sfx.py search whoosh --category whooshes --limit 5
  python3 sfx.py show whoosh-medium-soft      # full record + absolute file path
  python3 sfx.py categories                   # the 32 categories
  python3 sfx.py plan cues.json               # start times, rates, trims, gains
  python3 sfx.py plan cues.json --render out.wav
  python3 sfx.py plan cues.json --video in.mp4 --render out.mp4

cues.json is either a list of cues or {"voiceover": [[start, end], ...], "cues": [...]}.
A cue: {"id": "...", "at": <seconds of the moment>, "fit": <optional moment length>,
        "rate": <optional>, "gain_db": <optional extra gain>}
"""

from __future__ import annotations

import argparse
import json
import re
import shutil
import subprocess
import sys
from pathlib import Path

KIT = Path(__file__).resolve().parent.parent
DATA = KIT / "sounds.json"


def load():
    with open(DATA, encoding="utf-8") as f:
        data = json.load(f)
    return data, {s["id"]: s for s in data["sounds"]}


def abspath(sound):
    return str(KIT / sound["file"])


def fmt_fits(s):
    f = s.get("fits_seconds")
    return f"{f[0]:.2f}-{f[1]:.2f}s" if f else "-"


# ---------------------------------------------------------------- search

def score(sound, words):
    fields = [
        (sound["id"], 5),
        (" ".join(sound.get("tags", [])), 3),
        (" ".join(sound.get("use_for", [])), 3),
        (sound.get("name", ""), 2),
        (sound.get("category", ""), 2),
        (sound.get("description", ""), 1),
        (sound.get("character", ""), 1),
    ]
    total = 0
    for w in words:
        pat = re.compile(r"\b" + re.escape(w), re.I)
        hit = sum(weight for text, weight in fields if pat.search(text))
        if hit == 0:
            return 0  # every word must match somewhere
        total += hit
    return total


def cmd_search(args):
    _, sounds = load()
    words = [w.lower() for w in args.words]
    pool = [s for s in sounds.values() if not args.category or s["category"] == args.category]
    ranked = sorted(((score(s, words), s) for s in pool), key=lambda t: (-t[0], t[1]["id"]))
    ranked = [s for sc, s in ranked if sc > 0 or not words][: args.limit]
    if args.json:
        print(json.dumps([dict(s, path=abspath(s)) for s in ranked], indent=1, ensure_ascii=False))
        return
    if not ranked:
        print("No match. Try fewer or broader words, or `categories`.")
        return
    for s in ranked:
        sync = s["sync"]
        print(f"{s['id']}  [{s['category']}]  {s['duration']:.2f}s  sync {sync['at']:.3f}s ({sync['meets']})"
              f"  fits {fmt_fits(s)}  {s['level']['lufs']} LUFS  vo {s['under_voiceover_db']} dB")
        print(f"    {s['description']}")
        print(f"    for: {'; '.join(s.get('use_for', []))}")
        if s.get("avoid_for"):
            print(f"    avoid: {'; '.join(s['avoid_for'])}")
        print(f"    {abspath(s)}")


def cmd_show(args):
    _, sounds = load()
    out = []
    for i in args.ids:
        if i not in sounds:
            sys.exit(f"Unknown sound id: {i}")
        out.append(dict(sounds[i], path=abspath(sounds[i])))
    print(json.dumps(out if len(out) > 1 else out[0], indent=1, ensure_ascii=False))


def cmd_categories(args):
    data, _ = load()
    for c in data["categories"]:
        print(f"{c['id']:22} {c['count']:3}  {c['description']}")


# ---------------------------------------------------------------- plan

def overlaps(a0, a1, ranges):
    return any(a0 < r1 and a1 > r0 for r0, r1 in ranges)


def plan(cues, voiceover, sounds):
    rows, notes = [], []
    for n, cue in enumerate(cues):
        s = sounds.get(cue["id"])
        if not s:
            sys.exit(f"Cue {n}: unknown sound id {cue['id']!r}")
        lo, hi = s["adapt"]["rate"]
        rate = float(cue.get("rate", 1.0))
        fit = cue.get("fit")
        if "rate" not in cue and fit:
            if s.get("span_seconds"):
                rate = s["span_seconds"] / float(fit)
            elif s.get("fits_seconds"):
                f0, f1 = s["fits_seconds"]
                if not f0 <= fit <= f1:
                    notes.append(f"{s['id']}: suits moments of {f0}-{f1}s, not {fit}s; consider a sibling.")
        if rate < lo or rate > hi:
            clamped = min(max(rate, lo), hi)
            notes.append(f"{s['id']}: rate {rate:.3f} is outside {lo}-{hi}; using {clamped:.3f}"
                         " (pick a different length if it must fit exactly).")
            rate = clamped
        at = float(cue["at"])
        start = at - s["sync"]["at"] / rate
        trim = 0.0  # seconds trimmed off the file's start (file time)
        if start < 0:
            trim = -start * rate
            start = 0.0
            notes.append(f"{s['id']}: starts before 0, trimming {trim:.3f}s off its start (with a short fade in).")
        cut = None  # optional length on the timeline for action-start sounds longer than the moment
        if fit and s["sync"]["meets"] == "action-start":
            natural = (s["duration"] - trim) / rate
            if natural > fit + 0.05 and not s.get("span_seconds"):
                cut = float(fit)
        body0 = start + max(s["timing"]["onset"] - trim, 0) / rate
        body1 = start + max(s["timing"]["body_end"] - trim, 0) / rate
        gain = float(cue.get("gain_db", 0.0))
        ducked = bool(voiceover) and overlaps(body0, body1, voiceover)
        if ducked:
            gain += s["under_voiceover_db"]
            if any(a.lower().startswith("on top of speech") for a in s.get("avoid_for", [])):
                notes.append(f"{s['id']}: masks speech even when lowered; move it out of the voiceover if you can.")
        end = start + (s["duration"] - trim) / rate if cut is None else start + cut
        rows.append(dict(id=s["id"], path=abspath(s), at=at, start=round(start, 3), rate=round(rate, 3),
                         trim=round(trim, 3), cut=cut, gain_db=round(gain, 2), ducked=ducked,
                         end=round(end, 3), channels=s["channels"]))
    return rows, notes


def ffmpeg_cmd(rows, out, video=None, sr=48000):
    cmd = ["ffmpeg", "-y", "-hide_banner", "-loglevel", "error"]
    filters, labels = [], []
    offset = 0
    has_video_audio = False
    if video:
        cmd += ["-i", video]
        offset = 1
        if shutil.which("ffprobe"):
            probe = subprocess.run(["ffprobe", "-v", "error", "-select_streams", "a", "-show_entries",
                                    "stream=index", "-of", "csv=p=0", video], capture_output=True, text=True)
            has_video_audio = bool(probe.stdout.strip())
        if has_video_audio:
            filters.append(f"[0:a]aformat=sample_rates={sr}:channel_layouts=stereo[base]")
            labels.append("[base]")
    for i, r in enumerate(rows):
        cmd += ["-i", r["path"]]
        chain = [f"aformat=sample_rates={sr}:channel_layouts=stereo"]
        if r["trim"]:
            chain += [f"atrim=start={r['trim']}", "asetpts=PTS-STARTPTS", "afade=t=in:d=0.015"]
        if r["rate"] != 1:
            chain += [f"asetrate={sr * r['rate']:.3f}", f"aresample={sr}"]
        if r["cut"]:
            fade = min(0.05, r["cut"] / 4)
            chain += [f"atrim=end={r['cut']}", f"afade=t=out:st={r['cut'] - fade:.3f}:d={fade:.3f}"]
        if r["gain_db"]:
            chain.append(f"volume={r['gain_db']}dB")
        ms = int(round(r["start"] * 1000))
        chain.append(f"adelay={ms}:all=1")
        filters.append(f"[{i + offset}:a]" + ",".join(chain) + f"[s{i}]")
        labels.append(f"[s{i}]")
    duration = "first" if has_video_audio else "longest"
    filters.append("".join(labels) + f"amix=inputs={len(labels)}:duration={duration}:normalize=0[mix]")
    cmd += ["-filter_complex", ";".join(filters)]
    if video:
        cmd += ["-map", "0:v", "-map", "[mix]", "-c:v", "copy", "-c:a", "aac", "-b:a", "256k", "-shortest", out]
    else:
        cmd += ["-map", "[mix]", "-c:a", "pcm_s24le", "-ar", str(sr), out]
    return cmd


def cmd_plan(args):
    _, sounds = load()
    with open(args.cues, encoding="utf-8") as f:
        spec = json.load(f)
    cues = spec["cues"] if isinstance(spec, dict) else spec
    voiceover = [tuple(r) for r in (spec.get("voiceover", []) if isinstance(spec, dict) else [])]
    voiceover += [tuple(float(x) for x in v.split("-")) for v in args.voiceover or []]
    rows, notes = plan(cues, voiceover, sounds)
    cmd = ffmpeg_cmd(rows, args.render, args.video) if args.render else None
    if args.json:
        print(json.dumps({"cues": rows, "notes": notes, "ffmpeg": cmd}, indent=1, ensure_ascii=False))
    else:
        print(f"{'sound':34} {'moment':>7} {'start':>7} {'rate':>6} {'trim':>6} {'gain':>6}  end")
        for r in rows:
            print(f"{r['id']:34} {r['at']:7.3f} {r['start']:7.3f} {r['rate']:6.3f} {r['trim']:6.3f}"
                  f" {r['gain_db']:+6.1f}  {r['end']:.3f}{'  (under voiceover)' if r['ducked'] else ''}")
        for n in notes:
            print("note:", n)
    if cmd:
        if args.dry_run:
            print(" ".join(repr(c) if " " in c or ";" in c or "[" in c else c for c in cmd))
        else:
            if not shutil.which("ffmpeg"):
                sys.exit("ffmpeg not found; install it, or use --dry-run --json and mix in your editor.")
            subprocess.run(cmd, check=True, stdout=subprocess.DEVNULL)
            print(f"Rendered {args.render}")


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = p.add_subparsers(dest="cmd", required=True)

    s = sub.add_parser("search", help="find sounds by words (all must match)")
    s.add_argument("words", nargs="*")
    s.add_argument("--category", "-c")
    s.add_argument("--limit", "-n", type=int, default=8)
    s.add_argument("--json", action="store_true")
    s.set_defaults(fn=cmd_search)

    s = sub.add_parser("show", help="full record(s) with absolute paths")
    s.add_argument("ids", nargs="+")
    s.set_defaults(fn=cmd_show)

    s = sub.add_parser("categories", help="list categories")
    s.set_defaults(fn=cmd_categories)

    s = sub.add_parser("plan", help="place cues: start = moment - sync.at/rate, fit, trim, duck")
    s.add_argument("cues")
    s.add_argument("--voiceover", "-v", action="append", metavar="START-END",
                   help="speech range in seconds, e.g. 0.5-5.0 (repeatable)")
    s.add_argument("--render", metavar="OUT", help="render the mix with ffmpeg (.wav, or a video with --video)")
    s.add_argument("--video", help="video whose picture (and audio, if any) to mix the sounds onto")
    s.add_argument("--dry-run", action="store_true", help="print the ffmpeg command instead of running it")
    s.add_argument("--json", action="store_true")
    s.set_defaults(fn=cmd_plan)

    args = p.parse_args()
    args.fn(args)


if __name__ == "__main__":
    main()
