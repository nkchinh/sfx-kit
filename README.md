# SFX Kit

Also on Hugging Face: [huggingface.co/datasets/wyzowl/sfx-kit](https://huggingface.co/datasets/wyzowl/sfx-kit).

370 CC0 sound effects for videos, animations and interfaces, made to be as easy for AI tools to use as for
people. Every sound comes with the data needed to choose it, place it in time and mix it: what it is, when to use it
and when not to, its length, its sync point and its level.

Free for any use, commercial or not: [CC0](LICENSE), no credit required.

## What's inside

| Category | Sounds | What it's for |
| --- | --: | --- |
| [Whooshes](skills/sfx-kit/catalogue.md#whooshes) | 9 | Movement, sliding, flying and transitions |
| [Swishes and zips](skills/sfx-kit/catalogue.md#swishes-and-zips) | 9 | Quick, sharp movement: flicks, cuts, and things zipping in or out |
| [Swipes](skills/sfx-kit/catalogue.md#swipes) | 6 | Fingers swiping across screens: app demos, cards and carousels |
| [Reverse whooshes](skills/sfx-kit/catalogue.md#reverse-whooshes) | 6 | Air drawn in to a sudden stop: things collapsing into a point, and the build into a cut |
| [Risers and fallers](skills/sfx-kit/catalogue.md#risers-and-fallers) | 12 | Building anticipation before a reveal, and things descending or leaving |
| [Bounce, spin and zoom](skills/sfx-kit/catalogue.md#bounce-spin-zoom) | 5 | Bouncing, springing, spinning and zooming |
| [Impacts](skills/sfx-kit/catalogue.md#impacts) | 12 | Objects landing, colliding and hitting |
| [Cinematic hits](skills/sfx-kit/catalogue.md#cinematic-hits) | 9 | Big, bass-heavy hits and explosions for title slams, trailer beats and dramatic moments |
| [Booms and bass](skills/sfx-kit/catalogue.md#booms-and-bass) | 15 | Deep booms and drops, sub drops, 808s and rumbles, for big reveals, title cards and scene changes |
| [Pops](skills/sfx-kit/catalogue.md#pops) | 9 | Elements appearing, scaling and popping into view |
| [Appear and vanish](skills/sfx-kit/catalogue.md#appear-and-vanish) | 6 | Things vanishing in a puff, dissolving, materialising, flipping over and bursting |
| [Shape changes](skills/sfx-kit/catalogue.md#shape-changes) | 8 | Shapes and icons growing, shrinking, morphing, stretching, inflating and filling |
| [Interface](skills/sfx-kit/catalogue.md#interface) | 36 | Clicks, taps, toggles and switches, snaps, clips, claps and hovers |
| [Keyboard](skills/sfx-kit/catalogue.md#keyboard) | 15 | Typing, keypresses and text entry |
| [Writing and drawing](skills/sfx-kit/catalogue.md#writing-and-drawing) | 16 | Pens, pencils, markers and chalk: writing, drawing and ticking, erasing and highlighting |
| [Phone](skills/sfx-kit/catalogue.md#phone) | 5 | Phones vibrating, ringing and dialling |
| [Mechanical](skills/sfx-kit/catalogue.md#mechanical) | 12 | Locks, latches, switches, shutters and other mechanisms |
| [Foley](skills/sfx-kit/catalogue.md#foley) | 12 | Paper, card, fabric, plastic, glass and wood being handled |
| [Everyday props](skills/sfx-kit/catalogue.md#everyday-props) | 10 | Pages, books, scissors, tape, boxes, zips, bells and water |
| [Notifications](skills/sfx-kit/catalogue.md#notifications) | 30 | Success and failure, errors, alerts, buzzers, sirens, messages and attention |
| [Tones](skills/sfx-kit/catalogue.md#tones) | 10 | Single notes and tones: dings, beeps, kalimba plucks, and steps that rise as text or list items appear |
| [Shimmers](skills/sfx-kit/catalogue.md#shimmers) | 9 | Highlights, sparkles and positive reveals |
| [Logo stings](skills/sfx-kit/catalogue.md#logo-stings) | 14 | Short signatures for logo reveals, end cards and title moments |
| [Celebration](skills/sfx-kit/catalogue.md#celebration) | 9 | Applause, cheers, drum rolls, air horns, level-ups, party poppers, confetti and fireworks |
| [Time](skills/sfx-kit/catalogue.md#time) | 9 | Clocks ticking, alarms, timers, stopwatches and countdowns |
| [Money](skills/sfx-kit/catalogue.md#money) | 11 | Coins, a till, paying by card, counting notes, receipt printers and payouts |
| [Digital](skills/sfx-kit/catalogue.md#digital) | 20 | Scanning, processing, glitches, static and data security |
| [Data](skills/sfx-kit/catalogue.md#data) | 12 | Count-ups, progress, bars, charts and numbers landing |
| [Comedy and memes](skills/sfx-kit/catalogue.md#comedy-and-memes) | 10 | Joke stings, cartoon reactions, groans, laughs, censor bleeps, slaps and meme fail sounds |
| [Dark and eerie](skills/sfx-kit/catalogue.md#dark-and-eerie) | 6 | Suspense, horror stings, dark pulses, eerie synths, ghost wind and sci-fi signals |
| [Cartoon and anime](skills/sfx-kit/catalogue.md#cartoon-and-anime) | 18 | Playful cartoon pops, jumps, swooshes, twangs, bites, magic chimes, licks, kisses and anime reaction cues |

Every sound is a WAV file (48 kHz, 24-bit), 79 MB in all.

## Install as an agent skill

The kit is packaged as an [Agent Skill](https://agentskills.io) in [`skills/sfx-kit/`](skills/sfx-kit/SKILL.md): the
sounds, their data and a helper script ship inside it, so an agent (Claude Code, Codex, Cursor, Gemini CLI,
Antigravity, OpenCode and others) can pick, place and mix sounds with no extra download.

```bash
npx skills add nkchinh/sfx-kit                  # pick agents and scope interactively
npx skills add nkchinh/sfx-kit -g               # install for your user (all projects)
npx skills add nkchinh/sfx-kit -a claude-code   # for one agent only
npx skills add nkchinh/sfx-kit --list           # see what's in the repo without installing
```

The skill is about 79 MB, as it carries all 370 WAVs. Then just ask, for example: *"add sound effects to
`promo.mp4`: the logo lands at 0.8 s, three bullet points pop in at 2, 2.5 and 3 s, voiceover from 1 to 6 s"*.
Rendering a finished mix needs `ffmpeg` and `python3`; choosing and placing sounds needs neither.

To update or remove it: `npx skills update`, `npx skills remove sfx-kit`.

Without the CLI, copy `skills/sfx-kit/` into your agent's skills folder (e.g. `~/.claude/skills/sfx-kit` or
`.agents/skills/sfx-kit`).

## Quick start

**For AI tools and agents.** Read [GUIDE.md](skills/sfx-kit/GUIDE.md), which maps on-screen moments to sounds and explains placing
and fitting them, and [catalogue.md](skills/sfx-kit/catalogue.md), with one line per sound. For code, load
[sounds.json](skills/sfx-kit/sounds.json). Then:

1. **Find** a sound by what happens on screen: its `use_for`, `avoid_for` and `tags` say where it fits, and its
   `fits_seconds` what length of moment.
2. **Place** it so its sync point meets the moment: start it at that moment minus its `sync.at`. That one rule works
   for every sound.
3. **Levels:** the sounds are matched in loudness as they are, and each says how far it comes down under speech
   (`under_voiceover_db`).

Or let [`scripts/sfx.py`](skills/sfx-kit/scripts/sfx.py) do it: `search` finds sounds, `show` prints a record with its
file's path, and `plan` turns a list of moments into start times, rates and gains, and renders the mix with ffmpeg.

**For people.** Browse `skills/sfx-kit/sounds/` by category, or search [catalogue.md](skills/sfx-kit/catalogue.md) for a word.

## The data

- [sounds.json](skills/sfx-kit/sounds.json): how to read and use the data, in brief, its categories, and a record for every sound: name,
  description, uses and things to avoid, tags, length, sync point and the moment it meets, timing, the length of
  moment it fits, level, how far it can be adapted, tuning, and what it layers well with.
  [sounds.schema.json](skills/sfx-kit/sounds.schema.json) describes it.
- [catalogue.md](skills/sfx-kit/catalogue.md): every sound in one line each, to read when choosing.
- [analysis.json](skills/sfx-kit/analysis.json): each sound's detailed measurements (loudness, spectrum, stereo image).

## The standard

| | |
| --- | --- |
| Format | WAV, 24-bit, 48 kHz; mono, or stereo that's centred and never panned |
| Loudness | Matched across the kit on one scale (the loudest 150 ms, K-weighted, in LUFS), with each category's intensities apart from each other |
| Peaks | True peak at or under −3 dBTP, no clipping |
| Ends | Trimmed close, starting and ending on silence, without clicks |
| Low end | Cut to what each sound needs, so nothing rumbles under a voice except the bass sounds, which are meant to |

## How they're made

The original 320 sounds are synthesised by code: struck materials, air, friction, bubbles and tuned instruments,
modelled on how real things make sound, and clean electronic tones for the sounds that are digital by nature. They
were created with Claude, Anthropic's AI model, directed by Wyzowl, and listened to and approved before release.

An additional 29 CC0 sound effects (covering comedy/memes, dark/eerie atmospheres, explosions, sirens, buzzers,
digital/gentle alarms, drum rolls, air horns, level-ups, group cheers and retail/arcade money cues) are merged from
[apexnorthca/free-sale-sounds](https://github.com/apexnorthca/free-sale-sounds) ([slapalert.com/sounds](https://slapalert.com/sounds)),
resampled and loudness-matched to the same 48 kHz / 24-bit WAV standard. Each merged sound also records its `source`
in [`sounds.json`](skills/sfx-kit/sounds.json):

| Sound ID | Original file | Source & author | Licence |
| --- | --- | --- | --- |
| `money-bill-counter` | `money.wav` | "Money Counter.wav" by [aidansamuel](https://freesound.org/people/aidansamuel/sounds/540135/) (via free-sale-sounds) | CC0 1.0 |
| `money-receipt-printer` | `receipt-printer.wav` | "Thermal Receipt Print & Cut" by [twisterad3](https://freesound.org/people/twisterad3/sounds/413838/) (via free-sale-sounds) | CC0 1.0 |
| `money-retro-coin` | `retro-coin.wav` | [Slap Alert](https://slapalert.com/sounds/retro-coin) | CC0 1.0 |
| `money-slot-payout` | `slot-payout.wav` | "slot machine payout.wav" by [jack126guy](https://freesound.org/people/jack126guy/sounds/361346/) (via free-sale-sounds) | CC0 1.0 |
| `celebration-air-horn` | `air-horn.wav` | "air horn close and loud.WAV" by [goose278](https://freesound.org/people/goose278/sounds/174819/) (via free-sale-sounds) | CC0 1.0 |
| `celebration-drum-roll` | `drum-roll.wav` | [Slap Alert](https://slapalert.com/sounds/drum-roll) | CC0 1.0 |
| `celebration-level-up` | `level-up.wav` | [Slap Alert](https://slapalert.com/sounds/level-up) | CC0 1.0 |
| `celebration-yay` | `yay.wav` | "Group_Yay_Cheer.wav" by [Stevedrums](https://freesound.org/people/Stevedrums/sounds/393402/) (via free-sale-sounds) | CC0 1.0 |
| `time-alarm-digital` | `alarm-clock.wav` | [Slap Alert](https://slapalert.com/sounds/alarm-clock) | CC0 1.0 |
| `time-alarm-gentle` | `gentle-alarm.wav` | [Slap Alert](https://slapalert.com/sounds/gentle-alarm) | CC0 1.0 |
| `time-wake-up-chime` | `wake-up-chime.wav` | [Slap Alert](https://slapalert.com/sounds/wake-up-chime) | CC0 1.0 |
| `notification-buzzer` | `buzzer.wav` | [Slap Alert](https://slapalert.com/sounds/buzzer) | CC0 1.0 |
| `notification-siren` | `siren.wav` | [Slap Alert](https://slapalert.com/sounds/siren) | CC0 1.0 |
| `cinematic-explosion` | `explosion.wav` | [Slap Alert](https://slapalert.com/sounds/explosion) | CC0 1.0 |
| `tone-beep` | `beep.wav` | [Slap Alert](https://slapalert.com/sounds/beep) | CC0 1.0 |
| `tone-kalimba` | `kalimba-pluck.wav` | [Slap Alert](https://slapalert.com/sounds/kalimba-pluck) | CC0 1.0 |
| `comedy-ba-dum-tss` | `ba-dum-tss.wav` | [Slap Alert](https://slapalert.com/sounds/ba-dum-tss) | CC0 1.0 |
| `comedy-censor-beep` | `censor-beep.wav` | [Slap Alert](https://slapalert.com/sounds/censor-beep) | CC0 1.0 |
| `comedy-monkey` | `monkey.wav` | "undefined" by [AntumDeluge](https://freesound.org/people/AntumDeluge/sounds/417823/) (via free-sale-sounds) | CC0 1.0 |
| `comedy-sad-trombone` | `sad-trombone.wav` | "wah wah sad trombone.wav" by [kirbydx](https://freesound.org/people/kirbydx/sounds/175409/) (via free-sale-sounds) | CC0 1.0 |
| `comedy-slap` | `slap.wav` | [Slap Alert](https://slapalert.com/sounds/slap) | CC0 1.0 |
| `comedy-whistle-up` | `whistle-up.wav` | [Slap Alert](https://slapalert.com/sounds/whistle-up) | CC0 1.0 |
| `comedy-whomp-whomp` | `whomp-whomp.wav` | [Slap Alert](https://slapalert.com/sounds/whomp-whomp) | CC0 1.0 |
| `dark-alien-signal` | `alien-signal.wav` | [Slap Alert](https://slapalert.com/sounds/alien-signal) | CC0 1.0 |
| `dark-creepy-music-box` | `creepy-music-box.wav` | [Slap Alert](https://slapalert.com/sounds/creepy-music-box) | CC0 1.0 |
| `dark-eerie-synth` | `eerie-synth.wav` | [Slap Alert](https://slapalert.com/sounds/eerie-synth) | CC0 1.0 |
| `dark-ghost-wind` | `ghost-wind.wav` | [Slap Alert](https://slapalert.com/sounds/ghost-wind) | CC0 1.0 |
| `dark-horror-sting` | `horror-sting.wav` | [Slap Alert](https://slapalert.com/sounds/horror-sting) | CC0 1.0 |
| `dark-pulse` | `dark-pulse.wav` | [Slap Alert](https://slapalert.com/sounds/dark-pulse) | CC0 1.0 |

A further 21 CC0 cartoon, anime and comedy sound effects were curated directly from [Freesound](https://freesound.org/),
normalised, trimmed and loudness-matched to the same 48 kHz / 24-bit WAV standard:

| Sound ID | Original file | Source & author | Licence |
| --- | --- | --- | --- |
| `comedy-crowd-groan` | `802586__jelloapocalypse__dull-groan.mp3` | "Dull Groan" by [jelloapocalypse](https://freesound.org/people/jelloapocalypse/sounds/802586/) | CC0 1.0 |
| `comedy-laugh` | `792953__nightdrawr__cartoon-laugh.mp3` | "Cartoon laugh" by [nightdrawr](https://freesound.org/people/nightdrawr/sounds/792953/) | CC0 1.0 |
| `comedy-burp` | `684129__ezzin__burp-human.wav` | "Burp Human" by [ezzin](https://freesound.org/people/ezzin/sounds/684129/) | CC0 1.0 |
| `anime-pitch-bend` | `586113__berdnikov2004__anime-sound-fx-echoed-pitch-bend.wav` | "Anime Sound FX - Echoed pitch-bend" by [berdnikov2004](https://freesound.org/people/berdnikov2004/sounds/586113/) | CC0 1.0 |
| `anime-ear-twitch` | `788226__s0cket__anime-ear-twitch.wav` | "anime ear twitch" by [s0cket](https://freesound.org/people/s0cket/sounds/788226/) | CC0 1.0 |
| `cartoon-poink` | `615433__berkem27__poink.m4a` | "Poink" by [berkem27](https://freesound.org/people/berkem27/sounds/615433/) | CC0 1.0 |
| `cartoon-shlup` | `615434__berkem27__shlup.m4a` | "Shlup" by [berkem27](https://freesound.org/people/berkem27/sounds/615434/) | CC0 1.0 |
| `cartoon-bounce-jump` | `618961__hemplock__cute-bounce-jump.wav` | "Cute Bounce Jump" by [hemplock](https://freesound.org/people/hemplock/sounds/618961/) | CC0 1.0 |
| `cartoon-jump` | `462958__bastianhallo__cartoon-jump.wav` | "Cartoon Jump" by [bastianhallo](https://freesound.org/people/bastianhallo/sounds/462958/) | CC0 1.0 |
| `cartoon-jump-arcade` | `709046__funnyvoices__jump-eu2-fx.wav` | "Jump EU2 FX" by [funnyvoices](https://freesound.org/people/funnyvoices/sounds/709046/) | CC0 1.0 |
| `cartoon-toaster-rise` | `800536__alixtwix6__8-toaster-rise.mp3` | "Toaster rise" by [alixtwix6](https://freesound.org/people/alixtwix6/sounds/800536/) | CC0 1.0 |
| `cartoon-ruler-twang` | `817400__chaos-kid__small-plastic-ruler-springing-against-table.wav` | "Small, plastic ruler springing against table" by [chaos-kid](https://freesound.org/people/chaos-kid/sounds/817400/) | CC0 1.0 |
| `cartoon-ruler-twang-low` | `817401__chaos-kid__small-plastic-ruler-springing-against-table-lower-pitch.wav` | "Small, plastic ruler springing against table (lower pitch)" by [chaos-kid](https://freesound.org/people/chaos-kid/sounds/817401/) | CC0 1.0 |
| `cartoon-cork-pop` | `676000__craigsmith__s24-24-comedy-cartoon-cork-pop.wav` | "Comedy cartoon cork pop" by [craigsmith](https://freesound.org/people/craigsmith/sounds/676000/) | CC0 1.0 |
| `cartoon-fwump` | `853424__floomatic__fwump.wav` | "Fwump" by [floomatic](https://freesound.org/people/floomatic/sounds/853424/) | CC0 1.0 |
| `cartoon-bite` | `641235__captainyulef__cartoon-bite.wav` | "Cartoon Bite" by [captainyulef](https://freesound.org/people/captainyulef/sounds/641235/) | CC0 1.0 |
| `cartoon-bubbles-sink` | `657930__lilmati__cartoon-drowning-02.wav` | "Cartoon, Drowning" by [lilmati](https://freesound.org/people/lilmati/sounds/657930/) | CC0 1.0 |
| `cartoon-magic-spell` | `817466__qubodup__cliche-magic-spell-sound.wav` | "Cliche Magic Spell Sound" by [qubodup](https://freesound.org/people/qubodup/sounds/817466/) (edit of Sailor55) | CC0 1.0 |
| `cartoon-lick-big` | `819128__melis12-creator__cartoon-licking-big-tongue.wav` | "Cartoon Licking, Big Tongue" by [melis12-creator](https://freesound.org/people/melis12-creator/sounds/819128/) | CC0 1.0 |
| `cartoon-lick-small` | `819129__melis12-creator__cartoon-licking-small-tongue.wav` | "Cartoon Licking, Small Tongue" by [melis12-creator](https://freesound.org/people/melis12-creator/sounds/819129/) | CC0 1.0 |
| `cartoon-kiss` | `867288__mariannadeoliveira__kiss-cartoon.wav` | "Kiss cartoon" by [mariannadeoliveira](https://freesound.org/people/mariannadeoliveira/sounds/867288/) | CC0 1.0 |

## Licence

[CC0 1.0 Universal](LICENSE): no rights reserved. Use the sounds and the data for anything, commercial or not, change
them, and share them, with no need to ask or credit. If you'd like to give credit, though, it's welcome: "SFX Kit by
Wyzowl".

Version 1.2.0.
