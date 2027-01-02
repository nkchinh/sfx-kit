---
name: sfx-kit
description: >-
  A bundled library of 434 CC0 sound effects (WAV, 48 kHz/24-bit) with data to choose, time-sync and mix
  each one: whooshes, pops, impacts, cinematic hits, explosions, risers, UI clicks, keyboard typing, notifications,
  buzzers, sirens, logo stings, celebrations, comedy/meme stings, cartoon & anime SFX, retro 8-bit/arcade SFX,
  dark/eerie suspense, count-ups, glitches, foley and more. Use this skill whenever the user wants to add sound effects, SFX, sound design,
  audio cues or "some sounds" to a video, animation, motion graphic, explainer, app demo, Remotion/After Effects/
  Premiere/DaVinci/CapCut project, slideshow, game or UI, or asks which sound fits a moment (a logo reveal, a card
  sliding in, a number counting up, a success tick, a joke punchline, a horror sting), even if they don't say "SFX Kit"
  or name a file. Also use it to place sounds on a timeline, fit them to a move's length, duck them under a voiceover,
  or render a mix with ffmpeg.
---

# SFX Kit

434 CC0 sound effects that ship inside this skill folder, each with the data an agent needs to pick it, put
it at the right instant and set its level. Free for any use (CC0), no credit required.

Everything below is relative to this skill's folder (the directory containing this `SKILL.md`); resolve it to an
absolute path before handing files to other tools.

| File | What it's for |
| --- | --- |
| `sounds/<category>/<id>.wav` | The audio. A sound's `id` is its file name |
| `catalogue.md` | One line per sound, by category (~60 KB). Grep it, or read a category's section |
| `GUIDE.md` | The full method: a table of on-screen moments → sounds, placing, levels, adapting, a worked example |
| `sounds.json` | Every sound's record (sync point, timing, fits, level, rate range, pairs). Large: query it, don't read it whole |
| `scripts/sfx.py` | Search, show records with absolute paths, and turn a cue list into start times and an ffmpeg mix |
| `analysis.json` | Detailed loudness/spectrum/stereo measurements, rarely needed |

## Workflow

### 1. List the moments

From the user's video, script, storyboard or animation code, write down every moment that should make a sound, with
its time in seconds and, for moves and gestures, its length (e.g. "card slides in 0.8–1.3 s, ease-in-out, lands").
Note where a voiceover runs. Restraint matters more than coverage: sound the moments that carry meaning and let the
rest breathe; a sound on every frame reads as noise.

### 2. Pick sounds

Start with the "On screen" table in `GUIDE.md` section 1 (read that section; it maps ~40 common moments to sounds).
Then confirm or broaden with search:

```bash
python3 scripts/sfx.py search count up            # all words must match id/tags/use_for/name/description
python3 scripts/sfx.py search logo -c logo-stings
python3 scripts/sfx.py show data-countup-medium   # full record + absolute path
python3 scripts/sfx.py categories
```

Choosing well:
- Check `avoid_for` as well as `use_for`. Anything whose `avoid_for` begins "On top of speech" (bass, stings, rings,
  busy celebrations, noisy glitches) masks a voice even when lowered, so keep it out of voiceover stretches.
- Siblings differ predictably: soft/subtle suits calm, corporate or voiceover-led videos; hard/strong suits energetic
  edits; light vs heavy follows the size of the thing on screen; length variants follow the moment's length
  (`fits_seconds`). Pick the sibling that fits rather than forcing one with big gain or rate changes.
- Match the video's mood consistently: one family of intensities across a piece sounds designed; mixing extremes
  sounds random.

### 3. Place each sound

One rule works for every sound:

    start = moment − sync.at        (divide sync.at by the rate if you change the rate)

`sync.at` already points at the part that should meet the moment; `sync.meets` says which kind of moment that is:

| `sync.meets` | Put the moment at |
| --- | --- |
| `instant` | the frame something appears, lands, is pressed |
| `action-start` | the first frame of the action; the sound runs with it |
| `move-peak` | the move's fastest point: middle of ease-in-out, ~¼ in for ease-out, ~¾ in for ease-in |
| `arrival` | what a build leads to: the reveal, the cut, the landing |
| `release` | the frame something is let go or sent off |

Don't place by `timing.peak`; it differs from `sync.at` for every sound that isn't anchored on its loudest point.
A start before 0 means: start at 0 and trim that much off the file's beginning (with a 10–30 ms fade in).

### 4. Fit lengths

If a sound has `span_seconds`, the exact-fit rate is `span_seconds ÷ moment length`, allowed only within
`adapt.rate` (pitch moves with rate). Out of range → use a different length variant. Whooshes have no span: their
`fits_seconds` is simply the range of move lengths they suit. Sounds with `adapt.rate` `[1, 1]` (tuned ones) must
keep their rate. See `GUIDE.md` section 4 for shortening, trims, fades and loops.

### 5. Levels

Files are already loudness-matched to each other, so start everything at 0 dB. Where a sound's body overlaps speech,
apply its `under_voiceover_db` (−1 to −8 dB). A medium effect peaks around −20.5 LUFS, a few dB under a voiceover at
about −16 LUFS integrated.

### 6. Deliver

Let the plan script do the arithmetic (it applies steps 3–5 and warns about out-of-range rates and speech-masking
sounds):

```bash
cat > cues.json <<'EOF'
{"voiceover": [[0.5, 5.0]],
 "cues": [
  {"id": "whoosh-medium-soft",  "at": 1.05, "fit": 0.5},
  {"id": "impact-light-firm",   "at": 1.3},
  {"id": "data-countup-medium", "at": 3.3, "fit": 1.2},
  {"id": "data-number-land",    "at": 4.5}
 ]}
EOF
python3 scripts/sfx.py plan cues.json                                  # table: start, rate, trim, gain
python3 scripts/sfx.py plan cues.json --json                           # same, machine-readable, absolute paths
python3 scripts/sfx.py plan cues.json --render sfx.wav                 # SFX-only stem (needs ffmpeg)
python3 scripts/sfx.py plan cues.json --video in.mp4 --render out.mp4  # mixed onto the video's own audio
```

`at` is the moment (not the start); `fit` is the moment's length for sounds that stretch; optional `rate` and
`gain_db` override. Ducking is applied to the whole cue when its body touches a voiceover range.

Pick the delivery that suits the user's tools:
- **Code-driven video (Remotion, Motion Canvas, HTML/JS, game engines):** copy the chosen WAVs into the project's
  assets (e.g. `public/sfx/`) rather than referencing this skill folder, then use the planned start times, rates and
  gains in code (Remotion: `<Sequence from={Math.round(start*fps)}><Audio src={staticFile('sfx/x.wav')}
  playbackRate={rate} volume={10**(gain/20)} /></Sequence>`; `playbackRate` changes pitch like the kit expects).
- **Editors (Premiere, Resolve, CapCut, After Effects):** give a cue sheet (sound, file, start time/timecode, gain) and
  copy the files alongside, or render an SFX stem WAV they can drop on a track at 0.
- **Finished file:** `--video ... --render ...` for a one-step result.

Always report, for each cue: the moment, the sound chosen and why (briefly), its start time, and any rate/gain
change, so the user can adjust by ear. If you couldn't listen, say so; recommend they preview the result.

## Credit

Not required. If the user wants to credit it: "SFX Kit by Wyzowl" (https://github.com/wyzowl/sfx-kit).
