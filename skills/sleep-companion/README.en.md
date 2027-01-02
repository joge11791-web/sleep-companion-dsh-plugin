# Sleep Companion · One Episode Tonight (sleep-companion)

[![Try it live](https://img.shields.io/badge/try%20live-GitHub%20Pages-42617d)](https://joge11791-web.github.io/sleep-companion/)
[![Download Android APK](https://img.shields.io/badge/download%20APK-same--origin-2e7d5b)](https://joge11791-web.github.io/sleep-companion/download/)
[![License: MIT](https://img.shields.io/badge/License-MIT-7f9fc4)](LICENSE)
[![Version](https://img.shields.io/badge/version-1.3.14-42617d)](CHANGELOG.md)

👉 **[Try it live](https://joge11791-web.github.io/sleep-companion/)** · **[Download Android APK](https://joge11791-web.github.io/sleep-companion/download/)** · [简体中文](README.md) · [Install guide](INSTALL.md) · [Changelog](CHANGELOG.md)

**Get it**
- **Android**: pick the full offline APK (seven episodes including the English *Rain on the Window* plus the 30-minute rain bed — eleven official audio files bundled, no network needed; see the download page for actual size) or the lite APK (~14 MB, first episode and fallback rain bundled; the rest stream online with **no caching and no add-on offline pack** — install the full build for offline listening) on the [download page](https://joge11791-web.github.io/sleep-companion/download/); also available from the [v1.3.14-android release](https://github.com/joge11791-web/sleep-companion/releases/tag/v1.3.14-android).
- **iPhone**: open the [invite page](https://joge11791-web.github.io/sleep-companion/invite/) in Safari, then tap "Share → Add to Home Screen" to launch it like an app.

![Sleep Companion](assets/sleep-companion-cover.png)
![Rainy night screen](assets/screenshot-rain.png)
![Warm lamp screen](assets/screenshot-lamp.png)
![Full player](assets/screenshot-full.png)

One tap. One episode. Then it goes quiet on its own.

A bedtime wind-down **Skill + web player** for **adults 18+** (AI-synthesized voice). The core idea is not "an AI that chats all night" — it is **a sound entrance that helps you put the phone down without thinking**. **Free public welfare on every platform — no paywall, no ads, no data collection.**

> **v1.3.14**: Renamed "About the Author" to "About", now showing the current version, author and contact channels (feedback page / GitHub Issues; no WeChat ID or email published). The first English episode, *Rain on the Window*, moved from the incremental online catalog into the built-in library as episode 7, so the full offline APK and offline zip contain all seven episodes (eleven official audio files); the lite APK still bundles only episode 1. The CI full-APK size budget is raised to 8 MB to accommodate the English track, while the lite budget stays at 0.2 MB.

> **v1.3.13**: Replaced the app icon and splash screens with a pure-vector "Night Moon" (2.2 KB VectorDrawable foreground + vector splash; icon resources down from 1.67 MB to about 80 KB). Secondary home entries are folded into "More", Skill docs are aligned with six built-in stories plus the incremental catalog, and CI now enforces a +0.2 MB APK size budget.

> **v1.3.11**: Refreshed the Android app icon ("Night Moon"), removing the white frame caused by a white adaptive-icon background.

> **v1.3.10**: Load failures now show an in-app page with a working back path instead of trapping you on a blank error screen.

> **v1.3.9**: Fixed in-app links to the download page resolving to `localhost` instead of opening in the system browser; web behavior unchanged.

> **v1.3.8**: Android "Import your own audio" now uses the standard SAF document picker, fixing file selection on some Chinese Android ROMs; still in-memory only, never saved or uploaded.

> **v1.3.7**: Fixed the Android 15 status bar covering the top text (opted out of forced edge-to-edge and added safe-area padding); web features and audio are unchanged.

> **v1.3.6**: Added "Import your own audio" — mp3 / m4a / wav / ogg, up to 100 MB, only audio you have the right to use. In-memory playback only: **not saved, not uploaded, filename never recorded or shown on the lock screen**, released on story switch or page close. The update card now shows the latest catalog release; lite-build copy clarifies streaming-only behavior.

> **v1.3.5**: Added an incremental voice-pack catalog (`audio/catalog.json`) so new episodes appear online without reinstalling the app. The first English episode, *Rain on the Window*, launched here online-only; **since v1.3.14 it is bundled as built-in episode 7** in the full offline APK, and the catalog is reserved for future additions. Adding an episode means uploading one MP3, appending a catalog entry, and running `python scripts/check_catalog.py`.

> **v1.3.4**: Android releases now ship two APKs — the full offline build (~61.01 MB, unchanged default) and a lite build (~14 MB, first episode bundled and the rest streamed via the existing online fallback chain); the same-origin download page shows both with checksums.

> **v1.3.3**: the root URL `https://joge11791-web.github.io/sleep-companion/` now opens the invite page directly, and the poster QR codes and share links use that short link (the old `/invite/` still works); the market package now ships `invite/index.html` with a preflight assertion so the root page cannot 404; the Android offline APK is built and released automatically by GitHub Actions.

> **v1.3.2**: the three warm episodes now carry original AI-generated background music (soft piano + warm pad for *Warm Lamp Cottage*, piano + cello for *By the Hearth*, fingerstyle acoustic guitar for *Warm Evening Breeze*), ducked under the voice and fading with the closing curve; the 40-second warm preview was re-cut from the new master. All six stories and nine official audio files were re-exported to the same acceptance spec — no new episodes added.

> **v1.3.1**: faster start-up. The page silently pre-buffers the current episode as soon as it opens, so the first minute is already local when you tap "Start tonight"; `?story=lamp` and the invite page's 40-second preview reuse their own preload instead of firing a second probe request; the 30-minute rain bed is only warmed up 60 seconds into playback so it never competes with the first bytes; opening the zip from `file://` goes straight to the online candidates, skipping a local 404 round-trip.

> **v1.3.0**: the complete warm series is in — *Warm Lamp Cottage*, *By the Hearth* and *Warm Evening Breeze* — bringing the library to six episodes and nine official audio files. The player switches waiting copy, the rain-only shortcut, loading-bar color and lockscreen album by series; warm episodes never mention rain. All nine mp3 files carry ID3 AI-generated implicit labels.

> **v1.2.2**: multi-source online audio candidates (domestic mirror first, GitHub Pages as backup), honest text-fallback and age-gate wording (no promise of scheduled push the host cannot deliver, no extra confirmation turn), ID3 AI-generated implicit labels on all six mp3 files, and a single-source generated marketplace SKILL. A full offline bundle with all audio is also provided. The inaccurate `offline-first` GitHub topic was removed.

> **v1.2.1**: online fallback and platform tiers. When the local audio files are missing (e.g. opening `web/index.html` from the Skill zip), stories, the long rain bed and the short rain loop now retry the same path online before falling back (status shows a soft preparing line) instead of dropping straight to pink noise. `SKILL.md` splits hosts into three tiers: chat platforms get the online link, never a local path. Both pages state AI-synthesized voice; WeChat gets a small lockscreen hint. Adds `references/06_平台接入.md` and a version-consistency test.

> **v1.2.0**: a 30-minute rain bed and a 40-second preview clip are in. "Rain only" now plays a 30-minute track (fade-in at the start, the last minute fading to silence) and stops at the end instead of looping forever; if the long track fails to load it falls back to the 60-second seamless loop, and only if both are unavailable does it drop to locally synthesized pink noise. The invite page now has a "Listen for 40 seconds" preview button.

> **v1.1.0**: three episodes in the rainy-night series — *Rainy Night Inn* (19:47), *Rainy Night Ferry* (19:47) and *Rainy Night Shop* (19:43), same voice and rain bed, around 20 minutes each. Episode 1 stays the default; the small "Swap episode" link below the button cycles through them and wraps back to episode 1, never by date. The manifest and the page are compared entry by entry. The 30-minute rain bed waits for its audio.

> **v1.0.1**: multi-episode ready and lockscreen polish. The page now reads stories from a `STORIES` array, ready for episodes 2 and 3 of the rainy-night series; with more than one episode a small "Swap episode" link appears (the first episode is always the default; nothing rotates by date). Playback state now syncs with the lockscreen / media panel, iOS gets `playsinline`, the rain bed is preloaded, the page can be added to the home screen (PWA icon), the offline note at the bottom reads softer, and the text fallback scripts now use 20 minutes instead of 15.

> **v1.0.0**: first stable release. The first episode *Rainy Night Inn* is in place (19:47, voice and rain on one mixed track, with the slowdown, ducking and fade baked in) — tap "Start tonight" and it plays. A phone call that interrupts playback now switches the button to "Resume"; the optional one-line door can be reused after a restart; the audio manifest is checked against the page. One button, one episode, lockscreen-safe, stops itself.

> **Boundary**: a relaxation companion, not a medical device. It offers quiet, not treatment. It does not diagnose, treat or claim to relieve insomnia; for ongoing sleep problems, see a clinician.

## What an insomnia sufferer actually needs

- **One action to start**: no mode picking, no voice picking, no preference quiz. Tap "Start tonight" and it plays.
- **Sound is the product**: one ~20-minute episode, slow, soft, low-information; pace, volume and sentence length ease down; it stops itself and does not replay.
- **No interaction required**: no questions, no homework. If you want to say something, the one-line door is optional — one reflected fragment, at most three lines.
- **No scoring, no tracking**: no sleep reports, no streaks, no morning review.
- **Predictability beats novelty**: the same episode is meant to be replayed; ambient-only rain is one tap away; no nightly auto-rotation.

## Four things on the page

1. **Start tonight** — tap to play, tap to stop; when it ends it shows "Good night." and only replays if you ask.
2. **Rain only** — switch to a 30-minute rain track (fade-in, last minute fading to silence) that stops itself at the end; switch back to the episode anytime. If the long track is unavailable it falls back to the 60-second seamless loop.
3. **Leave a line at the door** — optional, not saved; reflects one fragment without probing; capped at three lines.
4. **Boundary notice** — out-of-scope input stops the sound and shows one fixed gentle line; later input does not hide it; "Start again" clears it.

Seven episodes are built in: *Rainy Night Inn* (1), *Rainy Night Ferry* (2), *Rainy Night Shop* (3), *Warm Lamp Cottage* (4), *By the Hearth* (5), *Warm Evening Breeze* (6) and the English *Rain on the Window* (7). A small **"Swap episode"** link sits below the play button: the first episode is always the default, it only switches when tapped, wraps back to episode 1, never by date, and stays hidden while there is only one episode.

Lockscreen playback uses a single `<audio>` element plus the Media Session API, with no Web Audio graph on the story path, so mobile browsers keep playing in the background.

## Three ways to use it

### 1. Web page (recommended, phone-friendly)

- Online: <https://joge11791-web.github.io/sleep-companion/>
- Local: open `web/index.html`; it reads `../audio/` first, then walks the `ONLINE_BASES` candidates (put a domestic mirror first, keep GitHub Pages as backup; status shows a soft preparing line), then the short rain loop, and only then locally synthesized soft rain. For fully offline use, take the `sleep-companion-offline-full.zip` release asset (all eleven official audio files, including the English episode) or keep the repository's `audio/` folder locally.
- No account, no `localStorage`, no `fetch`, no saved chats; no network request besides loading the audio file.

### 2. Install as a Skill

`SKILL.md` keeps only `name` / `description` / `metadata` at the top level and can be imported into WorkBuddy, Doubao Work, Feishu, DeepSeek Harness, Cursor and Claude Code. The zip root contains `SKILL.md` directly (`dist/sleep-companion-skill.zip`); a marketplace-ready build with WorkBuddy's required fields is `dist/sleep-companion-skill-workbuddy.zip`. See [INSTALL.md](INSTALL.md).

### 3. CLI (text fallback, zero dependencies)

```bash
python scripts/agent.py --demo
python scripts/agent.py --interactive
```

Standard library only, no LLM, no network, no persistence.

## Audio assets

The repository's `audio/` folder ships eleven official audio files (seven episodes + 30-minute rain bed + 60-second fallback loop, ~39 MB) plus two 40-second previews, same-origin for GitHub Pages; the Skill zip excludes them. The player matches [`audio/manifest.json`](audio/manifest.json):

| File | Purpose | Spec |
| --- | --- | --- |
| `audio/story_rain.mp3` | Tonight's episode "Rainy Night Inn" | mono 48–64kbps, ~19–20 min, ~7–9MB |
| `audio/bed_rain_long.mp3` | Rain only (30-minute track, stops itself) | mono 48kbps, 30:00, 10.3MB |
| `audio/bed_rain.mp3` | 60-second fallback rain loop | mono 48kbps, seamless 60-second loop |
| `audio/teaser_rain.mp3` | 40-second preview on the invite page | mono 48kbps, 0:40 |

Episodes 4–7 (*Warm Lamp Cottage*, *By the Hearth*, *Warm Evening Breeze*, and the English *Rain on the Window*) plus `teaser_lamp.mp3` are listed in [`audio/manifest.json`](audio/manifest.json); all seven episodes and official audio files carry ID3 AI-generated implicit labels.

See [`audio/README.md`](audio/README.md) for the mixing spec: voice and rain are mixed into one track, the bed ducks under speech, and the slowdown curve and final fade are baked in. Audio files are not packed into the lightweight Skill zip; the page resolves sound as local `../audio/` -> online candidates in order -> short rain loop -> synthesized pink noise. The voice is AI-synthesized and labelled on the page and in ID3 tags of all official mp3 files.

## Project layout

```text
.
├── SKILL.md                        # Skill definition (frontmatter + flow + venting + host fallbacks)
├── INSTALL.md                      # Install guide and 30-second self-check
├── CHANGELOG.md                    # Release notes
├── references/
│   ├── 01_人群与今晚声音.md         # Audience, one-episode default, ambient option
│   ├── 02_陪伴期.md                 # Text-fallback pacing
│   ├── 03_降速期.md                 # Slowdown curve baked into audio
│   ├── 04_静默与结束.md             # Auto-stop, no morning review
│   ├── 05_安全与合规.md
│   └── 06_平台接入.md             # Guardrails and compliance (internal)
├── audio/
│   ├── manifest.json               # Story, ambient bed, fallback
│   └── README.md                   # Audio production and mixing spec
├── scripts/
│   ├── state_machine.py            # Text-fallback state machine (stdlib only)
│   ├── safety_check.py             # Whitelist / grey / red-line and banned-phrase checks
│   └── agent.py                    # CLI agent
├── web/index.html                  # One-tap player (GitHub Pages ready)
├── web/safety_rules.js             # Internal boundary rules (code-only, never displayed)
├── tests/test_dialogue.py          # Boundary, state-machine, player and parity self-tests
├── tests/web_behavior_check.js     # Player behavior tests (DOM stub + controllable clock)
├── tests/check_public_copy.py      # Public-copy cleanliness and marketplace schema check
└── LICENSE                         # MIT
```

## Self-tests

```bash
python -m unittest discover -s tests -v
python scripts/safety_check.py
python tests/check_public_copy.py
```

Covers the 18+ gate, one-tap start/stop/replay, auto-stop without auto-replay, ambient toggle, the one-line door's reflection and three-line cap, out-of-scope priority and persistence of the notice, colloquial-exaggeration exemption, audio-missing/error fallback with NaN safety and auto-stop, no `setInterval` countdown, Python/web rule parity, and public-copy checks.

## Privacy & compliance

- No gender, age, birthday or identity collection; chats are not saved, reused or profiled.
- Bedtime voice/chat may involve sensitive personal information; a public deployment needs separate consent, minimal collection and clear AI-content labelling.
- If adapted into a standalone public product with anthropomorphic companion elements, add service terms, age verification, AI labelling, easy exit, complaint channels and a pre-launch assessment under the *Interim Measures for Anthropomorphic AI Interaction Services*.
- Audio assets must be self-generated or licensed; API keys stay in environment variables.
- This document is not legal advice; review with counsel and local regulators before a public launch.

[简体中文](README.md) · [MIT License](LICENSE)
