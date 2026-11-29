---
id: 28
title: "X Article: \"Directing Fable 5.2: How to Get a Real Film Out of One Prompt\""
category: "Video & motion creative"
author: "clayo"
handle: "@0xclayo"
posted: "Sat 21 Nov 2026, 13:00 WET (UTC+0)"
source_url: "https://x.com/0xclayo/status/2124125885632590224"
saved_note: ""
---

<a id="item-28"></a>

# 28. X Article: "Directing Fable 5.2: How to Get a Real Film Out of One Prompt"

> **Shared:** Sat 21 Nov 2026, 13:11 WET (UTC+0) · **Category:** Video & motion creative · **Source:** https://x.com/0xclayo/status/2124125885632590224

- **Shared in #autonomous-companies:** Sat 21 Nov 2026, 13:11 WET (UTC+0)
- **Category:** Video & motion creative
- **Link:** https://x.com/0xclayo/status/2124125885632590224

- **Author:** clayo (@0xclayo)
- **Type:** X Article
- **Posted:** Sat 21 Nov 2026, 13:00 WET (UTC+0)
- **Link:** https://x.com/0xclayo/status/2124125885632590224
- **Metrics (as of 29 Nov 2026):** 179,568 views · 63 likes · 12 reposts · 6 replies · 9 quotes · 94 bookmarks

##### X Article: Directing Fable 5.2: How to Get a Real Film Out of One Prompt

<sub>Article URL: https://x.com/i/article/2123881048836919296</sub>

![028-cover](https://pbs.twimg.com/media/HXpah_zWMAAFgEB?format=jpg&name=orig)

Fable 5.2 can animate. That part is solved. What it can't do on its own is direct, so most of what gets posted is technically impressive and instantly forgettable. This is the director's half: what I learned shipping 40 finished loops, compressed into 9 takes, with a working prompt for each.

> **Embedded post** — Claude (@claudeai) · Mon 09 Nov 2026, 18:57 WET (UTC+0) · https://x.com/claudeai/status/2119867114450268322
>
> Introducing Claude Fable 5.2 and Claude Mythos 5.2, designed to tackle the most daunting technical challenges.
>
> They’re capable collaborators on ambitious projects in many fields, and show improvements in areas like coding, reasoning, and vision.

*Attached video (19s)* — click the thumbnail to open the saved MP4. Spoken audio and on-screen text are not transcribed.

*[video: 005-emb268322-video-01.mp4 — not included in this export]*
<sub>Video file: images/005-emb268322-video-01.mp4 · original: https://video.twimg.com/amplify_video/2119862225028452352/vid/avc1/1280x720/7r7y5hn-S0neCXHa.mp4?tag=29</sub>

Anthropic's Fable 5.2 page has a section most people skipped, titled "Design for 3D, hardware, and motion." Within 30 hours of launch people had shown a from-scratch FPS (8 hours, roughly $550), 471 code-drawn 3D worlds, a 12-level game built overnight from a kid's drawings, and a 49-minute animated film. Almost none of them shared the prompt, the effort level or the bill. That's what this is.

**The short version:**

1. Run High, not Max. Max costs about 3x more and isn't reliably better.
2. Every adjective you swap for a number improves the shot.
3. One number, the damping ratio, decides how a landing feels.
4. A model that reviews stills will approve a frozen film. Make it measure motion.
5. Write the timing before the animation, and define "done".
6. Fable obeys rules too faithfully. Write fewer of them.
7. It can drive Blender by script and dress your mascot.
8. Subagents save big projects, as long as the reviewer didn't build the work.
9. It eats limits. Plan on Medium, build on High.

No After Effects anywhere. One HTML file, a browser, a prompt. The mascot, Clawd, plays every role.

###### The proof: Encore

A tiny pianist in a bow tie hops key to key through Grieg's "In the Hall of the Mountain King" on a gigantic grand. The notes outrun him, the tune collapses, he sits on one sad key, and its hammer flings a sleeping helper out of the strings. Eight Clawds take the keyboard at 284 bpm and a 308-seat hall rises shouting for an encore.

By the numbers: 39.18 s, 2,351 frames at 60 fps, seamless loop. A 2,039-word prompt plus 24 follow-ups. 496 notes, with every hop, keypress and cut computed from them. Tempo ramps from 172 to 284 bpm and the editing speeds up with it. Zero audio samples: the piano and every effect are synthesized in code.

The idea that made it work, and the most useful one here: **the score is the clock.** One note list drives everything, each hop lands on its note's frame, so sound and picture can't drift and nothing is timed by hand.

Core of the brief:

```
CLOCK: one note list is the master timeline. Every hop, keypress, bar and cut derives from it.
MUSIC: Grieg, Hall of the Mountain King (public domain), one piano synthesized in code, 172 -> 284 bpm.
NOTES: glowing bars fall at constant speed and land in a plane BEHIND the keys, 5 frames before the foot.
FORMAT: one HTML file, three.js, 1920x1080, 60 fps, 39.18 s loop, every frame a pure seeded function of its number.
```

Note where the bars land: behind the keys. A falling note physically can't clip through the running hero. One sentence removed a whole class of bugs.

The follow-ups did more than the brief. Five of the 24 that mattered most:

- "Clawd is a speck at 2, 7, 8, 13, 19-21 and 29-31 s. This film is about a character. Put cameras at key height, make the keyboard a runway. Minimum 170 px wide at 1080p, 95 in the row of eight."
- "At phone size nothing says pianist. Bow tie 2.2x bigger, knot right under the mouth, satin highlight."
- "His face is a stack of ghost copies. Focus tracks the main Clawd's actual position every frame, and cap his motion blur so the face reads."
- "The hall shot is nonsense: the piano is side-on and nobody is looking at it. Shoot the hall from the stage, audience facing the lens."

The first one was the biggest fix in the film. Early stills always come out too wide and the hero shrinks to a dot. Set a minimum pixel width per shot on day one and make the agent measure it.

###### Your first loop in 10 minutes

This gets a loop to exist. The takes below make it good.

**1. Model and effort.** Needs Claude Code v2.1.321+.

```bash
claude --model fable                  # or /model fable in a session
/effort high                          # saves High as your default
export CLAUDE_CODE_EFFORT_LEVEL=high  # overrides everything, good for scripts
```

Two traps. Your old effortLevel setting is ignored: that key only applies to older models, and Fable 5.2 starts on its own default, Medium, until you save a level with /effort. And scripts can spend without asking: after /model fable, later claude -p runs inherit Fable and can burn usage credits with no consent prompt. Pin --model in every script.

Pricing: $8 per million input tokens, $40 per million output, 1M context, 128K output, thinking always on.

**2. The contract.** Every film exposes one function, so an agent can render, inspect and fix any single frame:

```javascript
window.renderAt = (t) => {          // draw exactly time t in seconds
  updateEverythingFrom(t);          // no clocks, no Math.random, no accumulated state
  renderer.render(scene, camera);
};
const live = !new URLSearchParams(location.search).has("render");
if (live) renderer.setAnimationLoop(ms => renderAt((ms / 1000) % DURATION));
window.__ready = true;              // only after fonts, models and textures load
```

**3. The starter brief.** Empty folder, Claude Code, paste this with the contract underneath, as one message:

```
Build film.html: one self-contained HTML file, three.js, 1920x1080, 60 fps, an 8 s seamless loop (480 frames).
SUBJECT   a small orange mascot hops up four crates of increasing height, then back down.
TIME      120 BPM -> 30 frames per beat. One landing every 2 beats, exactly on the beat frame.
PALETTE   background FBFAF6, ink 0E0E10, single accent D97757 for the mascot.
MOTION    every hop is closed-form in t, no state between frames. Squash: takeoff 0.85x1.28, landing 1.25x0.75, volume preserved. Landings settle on a spring, damping ratio 0.5.
CAMERA    50 mm, shallow depth of field, focus follows his real depth. He is at least 170 px wide in every frame.
BANNED    glow orbs, purple gradients, fade-in on everything, any on-screen text, zooms.
CONTRACT  use the renderAt code below exactly as written.
LOOP      frame 479 flows into frame 0: pose, velocity, camera, light.
QA        stills at 0.5, 1.8, 3.0, 4.6 s; his pixel width; seek check: frame 300 cold equals frame 300 after 299.
Done = film.html loops in the browser and every QA check passes. Report each check with its number.
```

Every line maps to a take below. Swap the nouns, keep the numbers.

**4. Render frame by frame on the GPU.** Screen recording drops frames. This doesn't:

```python
# pip install playwright imageio-ffmpeg && playwright install chromium
import asyncio, subprocess, imageio_ffmpeg
from playwright.async_api import async_playwright

URL, SECS, FPS, W, H = "http://127.0.0.1:8000/film.html?render=1", 8, 60, 1920, 1080
GPU = ["--enable-gpu", "--ignore-gpu-blocklist", "--use-angle=d3d11"]  # Mac: --use-angle=metal

async def main():
    ff = subprocess.Popen([imageio_ffmpeg.get_ffmpeg_exe(), "-y", "-f", "image2pipe",
        "-framerate", str(FPS), "-i", "-", "-c:v", "libx264", "-preset", "slow",
        "-crf", "16", "-pix_fmt", "yuv420p", "-movflags", "+faststart", "film.mp4"],
        stdin=subprocess.PIPE)
    async with async_playwright() as p:
        browser = await p.chromium.launch(args=GPU)
        page = await browser.new_page(viewport={"width": W, "height": H})
        await page.goto(URL)
        await page.wait_for_function("window.__ready === true")
        for i in range(SECS * FPS):            # frames 0..N-1, never N
            await page.evaluate(f"window.renderAt({i / FPS})")
            ff.stdin.write(await page.screenshot(type="png"))
        await browser.close()
    ff.stdin.close(); ff.wait()

asyncio.run(main())
```

Save as render.py beside film.html, run python -m http.server 8000, then python render.py in a second terminal. For motion blur, render 8-32 sub-frames per frame and average them. Encore used 32 sub-frames with a 0.45 shutter: about 19 minutes for 2,351 frames on an RTX 4060 Ti.

**5. Check it twice: by tool, then by eye.**

```bash
ffmpeg -i film.mp4 -vf freezedetect=n=-60dB:d=0.5 -map 0:v:0 -f null -
```

Any freeze_start you didn't plan is a bug. Then actually watch the seam: the last frame must flow into the first with no hitch.

**6. Export for X.**

```bash
ffmpeg -i film.mp4 -c:v libx264 -profile:v high -pix_fmt yuv420p -r 60 -crf 18 -c:a aac -b:a 192k -movflags +faststart film_x.mp4
ffmpeg -i film_x.mp4 -af ebur128=peak=true -f null -   # loudness + true peak, measured on the upload
```

Upload film_x.mp4. You have a loop. Now let's make it a good one.

###### Take 1. Effort: High beats Max

**The loop:** Tortoise and Hare on a desk. HIGH trots off, clearing every pencil on the beat. MAX sits down to think, his thought bubble inflates until it lifts him off the floor and pops. HIGH breaks the ribbon while MAX is still dazed.

```
Two Clawds race across a desk at golden hour. HIGH hops one pencil per beat; MAX sits, his thought bubble grows 1.0 -> 3.2 over 4 s, lifts him 0.4 m and pops at 6.5 s; HIGH breaks the ribbon at 7.0 s.
10.0 s seamless loop, 1920x1080, 60 fps, 120 BPM. Banned: logos, zooms, whip pans, Clawd under 170 px.
```

It's not a joke, it's a reenactment:

- Simon Willison asked Fable 5.2 for his pelican on a bicycle at all 5 effort levels. Xhigh drew the best one. Max returned nothing: it exhausted 128,000 thinking tokens.
- Artificial Analysis measured 216 seconds to first answer token at Max.
- Their index scores High and Xhigh the same (62) and Max just 3 points higher (65), at $9.08, $14.83 and $26.54 per task.
- A system card summary shows the same curve on agentic coding: High 45.3, Xhigh 49.1, Max 45.7. Max below Xhigh.

Which level for what: **Low** ($3.10) for renames and color swaps, **Medium** ($3.80) for storyboards and stills, **High** ($9.08) for a film from scratch, **Xhigh** ($14.83) only when High measurably fell short on a hard 3D scene, **Max** ($26.54) almost never for visuals.

Biggest saver: switch effort mid-conversation. Anthropic's guide recommends planning and iterating at Medium and raising effort for the long autonomous part, and says per-message effort changes (API beta) keep the prompt cache. In Claude Code: /effort medium for boards and stills, /effort high right before "build it".

###### Take 2. Numbers: kill every adjective

**The loop:** Clawd as the crow who can't reach the water. He drops in pebbles, and each pebble is a number: "0.38", "3200 K", "35 mm", "60 fps". The water rises with each one until he can drink. Your prompt is the pitcher.

```
10 s seamless loop: Clawd as the crow; each pebble is labeled (0.38, 3200 K, 35 mm, 60 fps, 120 BPM) and raises the water a step until he drinks on the fifth. Oak table, glass pitcher, key 3200 K, rim 7500 K, 50 mm f/2.8.
Banned: zooms, whip pans, logos, any text except the five numbers.
```

"Premium", "cool", "modern", "smooth" carry none of your taste, so Fable falls back to its defaults:

- **premium** → Fable gives you anything shiny. Write instead: roughness 0.38, clearcoat 0.35
- **cool** → Fable gives you blue light. Write instead: key 3200 K, rim 7500 K
- **modern** → Fable gives you slow zoom. Write instead: 35 mm, f/2.8, cut on the beat
- **smooth** → Fable gives you ease-in-out. Write instead: cubic-bezier(0.16, 1, 0.3, 1)
- **bouncy** → Fable gives you random overshoot. Write instead: spring, damping 0.5, 2 bounces
- **fast cuts** → Fable gives you a cut every second. Write instead: frames per beat = fps x 60 / BPM

This matters more with 5.2, not less. Anthropic notes it follows style rules closely, and a precise model fed a vague brief returns a precise default.

A directed brief always fills the same ten slots: SUBJECT (one idea per shot), TIME (duration, fps, frames), PALETTE (hex), TYPE (e.g. Archivo 800, 96 px, -0.04 em), SHOTS (what moves, frame to frame), EASING (a curve), HOLDS (0.3 s per word + 0.5 s), BANNED, QA, LOOP.

And the camera block I paste into every film:

```
LENSES   35 mm for the room, 50 mm for action, 85 mm for the face. Shallow depth of field.
FOCUS    follows the hero's real depth every frame, never a fixed distance.
HERO     at least 170 px wide at 1080p in every main shot. Measure per shot.
CUTS     energy comes from cuts on the beat, never zooms or whip pans.
HOLDS    a good angle lasts a full beat before the next cut.
IMPACT   comedy and disaster play in one locked frame; shake only on impact.
TEXT     fully in frame or fully out, never half cut.
ENDING   the last frame is the image. No end line under it.
```

###### Take 3. Springs: one number per landing

**The loop:** Three Clawds fall onto pedestals labeled 1.0, 0.8 and 0.5 at the same instant, a chalk line tracing each one's height. 1.0 lands dead still and looks stern. 0.8 bounces once, pleased. 0.5 bounces twice, giggles and sneaks an extra hop.

```
10.0 s loop: three Clawds on plinths labeled 1.0, 0.8, 0.5 fall from 1.7 m (gravity 14 m/s2) and land together. Each contact drives a squash spring, omega 24 rad/s, damping ratio = the label; orange chalk #F39C62 plots each height.
Banned: "bouncy", "natural", easing presets, zooms, extra text.
```

None is wrong; each fits a different job:

```
ratio = c / (2 * sqrt(k * m))
1.0   no overshoot      UI, text, anything people read
0.8   one small bounce  products, cards, logos
0.5   two bounces       characters, mascots, comedy
```

The other numbers that make motion feel designed:

- Easing: in cubic-bezier(0.16, 1, 0.3, 1), out cubic-bezier(0.7, 0, 0.84, 0) and 40-50% shorter, pop cubic-bezier(0.34, 1.56, 0.64, 1)
- Durations: UI feedback 100-200 ms, hero reveal 600-900 ms; stagger words 60-120 ms, list items 40-80 ms
- Overlap: next move starts at 30-50% of the previous one; arms lag 4 frames, tails and ties 6
- Squash: crouch 1.2x0.75, takeoff 0.85x1.28, landing 1.25x0.75, volume preserved

A spring that integrates velocity frame by frame lands differently when the renderer jumps to frame 300. A closed-form spring lands the same way every time. Add this to every brief:

```
Every spring is a closed-form function of t with the damping ratio as written. No integration, no state carried between frames.
```

###### Take 4. QA: stills lie, measure motion

**The loop:** Inspector Clawd approves six perfect stills, stamps each DONE, hits play. The film is frozen and the motion graph flatlines red.

```
10.0 s loop: Clawd stamps six photos DONE on the beat, hits a red PLAY dome at 2.98 s; the screen shows a tiny Clawd frozen mid-jump and a red flatline. Sweat at 5.02 s, gulp at 5.42 s, lever pull at 6.30 s, sheepish glance at 9.02 s.
Banned: zooms, whip pans, logos, any words besides DONE, PLAY, FROZEN.
```

This happened. Jonathan Edwards ran a Fable 5.2 video pipeline in early access and noted that it judges motion from stills and sound from a meter. In one October build, about 100 of 160 seconds of graphics were frozen. Five review sessions approved it. It stayed broken until a human pressed play.

Stills can't show motion, so give the agent tools that measure it:

**Freeze detector** (prints every stretch of 0.5 s+ with no change):

```bash
ffmpeg -i film.mp4 -vf freezedetect=n=-60dB:d=0.5 -map 0:v:0 -f null -
```

**Motion graph:**

```python
# pip install imageio imageio-ffmpeg numpy
import imageio.v3 as iio, numpy as np
prev, still = None, 0
for i, frame in enumerate(iio.imiter("film.mp4")):
    gray = frame.mean(axis=2)
    if prev is not None:
        change = np.abs(gray - prev).mean()   # 0 = identical frames
        still = still + 1 if change < 0.5 else 0
        if still == 30: print(f"frozen from {(i - 30) / 60:.2f} s")
    prev = gray
```

**QA block** for the end of any brief:

```
Before you say done:
- Stills at the listed times AND a contact sheet every 0.25 s.
- Hero width in pixels per shot. Under the minimum is a bug.
- freezedetect on a 30 fps draft. Any unplanned freeze is a bug.
- Plot frame-to-frame change per second; every planned move must appear as a spike.
- Seam: frame N-1 and frame 0 differ by less than one normal frame step.
- Seek: frame 300 rendered cold equals frame 300 after 299.
Report each check with its number, never "looks good".
```

Three rules that save the most hours:

- **One fix round on stills before any full render.** Stills cost seconds, renders cost minutes. Expect the first ones to be too wide; fix framing, size and focus once, then render.
- **Design collisions out instead of patching them.** Separate lanes, a grid, notes behind the keys. A collision you made impossible never needs a fix.
- **The reviewer must not be the builder**, and the clock lives in a tool: the model never types a timestamp, a command reads and writes it. Both from Edwards.

Tools that help: motion2code rebuilds a reference motion in SVG + GSAP and verifies it frame by frame. chrome-devtools-mcp lets the agent record its own page. claude-video adds /watch to pull frames and audio from any video.

The one rule no tool replaces: press play yourself on anything that moves or makes sound.Take 5. Timing first, then define "done"

**The loop:** The Grasshopper improvises: his hops drift off the metronome until he lands late and stumbles. The Ant unrolls a score first, and every hop lands on a glowing note right on the click. Then winter: silence and snow for one, warm light and a bow for the other.

```
Timing first, then animation: a 10.0 s loop on a stage with a metronome at 120 BPM. Left, the Grasshopper's six hops land 5, 7, 9, 13, 17, 17 frames late. Right, the Ant unrolls a 3.2 m score at 0.58 s and every hop lands on a glowing note on the click. Damping ratio 0.45.
Banned: on-screen words, whip pans, zooms, cuts inside a hop.
```

The Ant's rule is the one I trust most. The timing file is file number one:

```
timing.json is the master clock. Every hop, cut, camera move and sound hit is read from it; nothing is timed by hand. Picture events are frame numbers. Every sound hit lands 1 frame after its picture event (16.7 ms at 60 fps): the eye registers the impact, then the ear.
```

Planning is half of it. The other half is not stopping early.

Anthropic found Fable 5.2 sometimes ends long tasks prematurely, more often at Low and Medium: it closes with a list of what's left, an offer to continue, or a halt at an ordinary obstacle like a timeout. Their fix is a "finishing work" block in the system prompt. In tests at Medium it roughly halved sessions that ended with doable work remaining, for about 30% more output tokens. It killed most "shall I continue?" endings but not the "here's what remains" ones, so this version also defines "done":

```
Finishing work: this film is done only when the full-length MP4 renders, every QA check passes with its number, and NOTES.md lists what changed. Until then, keep going. A failed render, a timeout, a missing font or a locked file is an ordinary obstacle: fix it and continue. Don't stop to ask whether to continue. Stop only for a real blocker you can't resolve (a missing asset only I can provide), and say exactly what you need.
```

Two habits from people who ran Fable overnight:

- **Commit as you go.** Lex Toumbourou (notesbylex) had it build a 12-level game from his nephew's drawings overnight with exactly that line in the prompt.
- **Lock the style before the full build.** Matt Shumer, after nearly 400B tokens of testing: feed it plenty of examples of what you like and pin the style first. He says it lacks a "taste for removal" and adds labels and subheaders nobody asked for.

###### Take 6. Fewer rules, better rules

One leftover "never retry" line dropped retries from nearly every run to about 4 in 10.

Old-model prompts were shouting: CAPS, NEVER, "you MUST", "think less", "be concise". Fable 5.2 takes all of it literally. From Anthropic's 5.2 prompting guide:

- "Think less" does nothing at Medium and up. Lower the effort instead.
- Effort doesn't control reply length. Want short notes? Ask for short notes.
- Stale "never" lines pile up. A general "act more freely" changed nothing; naming the exact steps that need no approval worked.
- Written token budgets change spend. Removing a big one cut cost at equal quality.
- Strict style rules get followed to the letter. Hard word limits make prose choppy.
- A bare "continue" is weak. Say exactly what's approved.

The better brief has two warm sentences. The first adapts Anthropic's own ownership line:

```
This film is yours: what it shows and how it's built are your call, and you'll be the one to finish it.
Approved without asking: rendering drafts, writing QA scripts, changing camera, light and timing inside the brief. Ask first only before changing the story beats or the length.
```

The ownership line got the model to clean up duplicated code in about half of tries (under a tenth without it), at about 1.5x the output tokens. It also occasionally changes things you didn't ask about, so read the diff, not the summary.

> **Embedded post** — Simon Willison (@simonw) · Tue 10 Nov 2026, 05:42 WET (UTC+0) · https://x.com/simonw/status/2120029347948220500
>
> When Anthropic release a new model it's always worth taking a look at their updated prompting guide - here's an entertaining tip to make Fable 5.2 less likely to be cautious in how it improves existing code: tell it "This codebase is yours" https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/prompting-claude-fable-5-2#say-who-owns-the-code

![028-emb220500-img-01](https://pbs.twimg.com/media/HWvbWwFaAAAyY8_?format=jpg&name=orig)

###### Take 7. Blender: a wardrobe written in Python

**The loop:** Clawd on a turntable goes from wireframe to clay to full color, then a new costume snaps on with every camera flash: thief, witch, pumpkin, professor, stargazer, arcade, pianist. Each outfit is a file, rewritten in seconds.

```
10.0 s loop, 120 BPM: Clawd on a turntable at 17 deg/s goes wireframe -> clay -> color; from 1.5 s a new costume snaps on every 1.0 s with a camera flash (+55% exposure); at 9.5 s a scan line wipes him back to wireframe. Music-box chime per costume.
Banned: zooms, whip pans, extra text, logos.
```

Fable 5.2 can run Blender headless with no clicking and no MCP. It writes a Python script, runs blender -b --factory-startup -P costume.py, renders a turnaround sheet, looks at it, and fixes whatever pokes through. Export one GLB and three.js loads it.

A costume brief to adapt for your own mascot:

```
Costume "Director" for my mascot, built by script in Blender (blender -b --factory-startup -P director.py), same units and pivots as clawd.glb.
- Beret: black wool, tilted 12 degrees left. Scarf: crimson C8283A, tail driven by setScarfTail(C, swing, lift), closed-form.
- Megaphone on his right nub: setMegaphone(C, raise), 0 = low, 1 = at the mouth, never intersecting the body (check the distance numerically).
Export one GLB plus an ES module with the helpers. Render a sheet: front, 3/4, side, back, five emotions. Review it and fix at most twice: it must read as "director" at phone size, nothing pokes through.
```

Note the numeric no-intersection check (clipping designed out) and the phone-size review (that's where people watch).

Prefer clicking? mcp-for-blender (formerly Blender MCP; it sends anonymous usage data by default, so set DISABLE_TELEMETRY=true) lets Claude drive a live scene, and blender-skills adds 28 Blender 5.2 skills as a plugin:

```bash
/plugin marketplace add EL4CTEO/blender-skills
/plugin install blender-agent-skills@blender-agent-skills
```

###### Take 8. Agent teams: who builds, who reviews

28 agent teams, and 3 of them built the same animal cyclone.

In Encore the hero is rescued by a tiny helper launched from the strings. In real runs the helpers are subagents. Anthropic says Fable 5.2 works well as an orchestrator handing simpler work to smaller agents, and as an advisor a cheaper model consults:

```javascript
{ "advisorModel": "fable" }   // Claude Code settings, or /advisor
```

At Xhigh and Max it even spun up subagents to review its own work.

> **Embedded post** — Ethan Mollick (@emollick) · Mon 09 Nov 2026, 22:21 WET (UTC+0) · https://x.com/emollick/status/2119918307457577163
>
> In one of my favorite experiments, I told Fable 5.2 to build an endless, hands-off journey through 3D worlds linked by portals. 
>
> 25,000 agents created over 450 worlds inspired by books, art, places, all in code.
>
> Play: https://portals-endless-worlds.netlify.app/  
> Github: https://github.com/emollick/ai-portals

*Attached video (70s)* — click the thumbnail to open the saved MP4. Spoken audio and on-screen text are not transcribed.

*[video: 028-emb577163-video-01.mp4 — not included in this export]*
<sub>Video file: images/028-emb577163-video-01.mp4 · original: https://video.twimg.com/amplify_video/2119916822719840256/vid/avc1/1280x720/lEbniPMiC8aWDbWF.mp4?tag=29</sub>

Launch week also showed how teams fail. Ethan Mollick's "Portals" (471 code-drawn worlds, 28 teams, about 25,000 agent runs) is a field report with numbers:

- **The cyclone:** give each team a genuinely different brief, not the same brief under a new name.
- **Gamed judges:** a blind panel of 12 screenshots got optimized for, not the worlds.
- **Rule bloat:** the rulebook hit 204 sections and 87,500 words and output fell to about a dozen worlds a day. A separate team streamlined it and output climbed back above 30.

From Edwards: write limits as numbers. Told "at most 2 processes", every test run complied. Without a number, three of four runs launched 7-10 at once.

A studio brief that uses all of it:

```
You are the director. Build this 30 s film with a team; you write no frame code yourself.
One agent per department, each with its own folder and brief:
- score:     beat grid and every event time in timing.json. Everyone reads from it.
- layout:    camera and staging per shot, 12 approval stills before any animation.
- animation: every move closed-form in t, driven by timing.json.
- look:      light, materials, grade; one style frame approved first.
- reviewer:  built nothing. Tries to break every shot: freezedetect, hero width, feet on contact frames, text readable at 50% size.
Limits: at most 2 render processes at once, at most 3 revisions per shot before escalating to me.
Keep shared rules under 40 lines. Keep a rule only if it stopped a real bug.
```

###### Take 9. Limits: don't kill the golden goose

"100% of 5hr usage being drained in less than 20min." That was one launch-day post. Another: the whole weekly quota gone in 10 minutes. An Ultra user said a single 20-minute visual prompt took 3% of the weekly Fable allowance.

Access per Anthropic: no Fable on Free. Pro and standard Team seats had a launch week that ended Nov 16; now Fable bills to usage credits if you enable them. Max and Ultra get 1-3 Fable resets depending on subscription age, valid until Mar 8, 2027.

> **Embedded post** — Felix Rieseberg (@felixrieseberg) · Mon 09 Nov 2026, 22:50 WET (UTC+0) · https://x.com/felixrieseberg/status/2119925633564463609
>
> I wanted to test Fable 5.2's quality with one-shot prompts without human feedback.
>
> Everything in this game is from scratch: models, sounds, textures. ~$550 at API pricing, ~2.7M output and 445M input tokens, heavily cached. Took 8 hours!
>
> Play it here: https://claude.ai/artifact/BGY1SztrAYcJQHSsnHHGmp

*Attached video (72s)* — click the thumbnail to open the saved MP4. Spoken audio and on-screen text are not transcribed.

*[video: 008-emb463609-video-01.mp4 — not included in this export]*
<sub>Video file: images/008-emb463609-video-01.mp4 · original: https://video.twimg.com/amplify_video/2119919821538447360/vid/avc1/1298x720/mOFYQV7DCU4GR366.mp4?tag=29</sub>

What real runs cost at API prices:

- Complex motion-graphics explainer (Matthew Berman): ~$25
- Overnight 12-level game, ~600 requests (notesbylex, estimated on HN): ~$300
- From-scratch FPS, 8 hours (Felix Rieseberg): ~$550

Keeping the goose alive:

- **Plan on Medium, build on High.** Boards, stills and notes don't need High.
- **Fix on stills, not renders.** Cheapest fix in the whole pipeline.
- **Keep the cache warm.** Edwards' fleet ran 80B tokens, about 98% cache reads: same folder, same long conversation, effort changed per message.
- **Pin the model in scripts.** claude -p --model sonnet for chores, Fable where it earns it.
- **Fast mode is for deadlines.** New in 5.2: up to 2.5x faster at 2x the price ($16 / $80), and on subscriptions it bills to usage credits only.

###### Two more loops, same playbook

Both of these came out of the exact workflow above: score first, numbers instead of adjectives, stills before render. They also happen to be useful.

*Embedded video (26s)* — click the thumbnail to open the saved MP4. Spoken audio and on-screen text are not transcribed.

*[video: 028-vid-01.mp4 — not included in this export]*
<sub>Video file: images/028-vid-01.mp4 · original: https://video.twimg.com/amplify_video/2124105567606095872/vid/avc1/720x900/DxaEfaKbaWOEBb3y.mp4?tag=29</sub>

**Vend yourself a terminal glow-up.** 12 free CLI tools, 600k+ GitHub stars combined, total $0.00:

1. ripgrep - grep, but absurdly fast: github.com/BurntSushi/ripgrep
2. fzf - fuzzy-find anything: github.com/junegunn/fzf
3. bat - cat with syntax colors: github.com/sharkdp/bat
4. eza - ls, but readable: github.com/eza-community/eza
5. zoxide - cd that learns where you go: github.com/ajeetdsouza/zoxide
6. Starship - the prompt you deserve: github.com/starship/starship
7. lazygit - git in one keypress: github.com/jesseduffield/lazygit
8. btop - see what your machine is doing: github.com/aristocratic/btop
9. Yazi - blazing-fast file manager: github.com/sxyazi/yazi
10. Atuin - searchable, synced shell history: github.com/atuinsh/atuin
11. Zellij - terminal workspace with panes: github.com/zellij-org/zellij
12. delta - diffs you can actually read: github.com/dandavison/delta

*Embedded video (25s)* — click the thumbnail to open the saved MP4. Spoken audio and on-screen text are not transcribed.

*[video: 028-vid-02.mp4 — not included in this export]*
<sub>Video file: images/028-vid-02.mp4 · original: https://video.twimg.com/amplify_video/2124105418381172736/vid/avc1/720x900/jzen8XJMIL1IgHzF.mp4?tag=29</sub>

**Type yourself a design studio.** 13 open-source apps, 500k+ stars, $0 a month:

1. Excalidraw - hand-drawn whiteboard: github.com/excalidraw/excalidraw
2. tldraw - infinite canvas, live multiplayer: github.com/tldraw/tldraw
3. draw.io - diagrams and flowcharts: github.com/jgraph/drawio
4. Penpot - open-source Figma alternative: github.com/penpot/penpot
5. Lucide - 1,500+ clean icons: github.com/lucide-icons/lucide
6. Graphite - node-based vector and raster editor: github.com/GraphiteEditor/Graphite
7. Krita - pro digital painting: krita.org
8. GIMP - the free Photoshop alternative: gimp.org
9. darktable - raw photo workflow: github.com/darktable-org/darktable
10. Upscayl - AI upscaling on your own machine: github.com/upscayl/upscayl
11. Blender - the whole 3D pipeline: blender.org
12. Kdenlive - a real video editor: kdenlive.org
13. Remotion - video in React: github.com/remotion-dev/remotion

###### Toolbox

All free to start: **Remotion** (video in React, official agent skills: npx skills add remotion-dev/skills; free for teams up to 3), **HyperFrames** (HTML to video, built for agents: claude plugin marketplace add heygen-com/hyperframes), **GSAP + gsap-skills** (now fully free: npx skills add https://github.com/greensock/gsap-skills), **three.js** r187, **mcp-for-blender** and **blender-skills**, **motion2code**, **chrome-devtools-mcp** and **claude-video** for motion QA, **Mediabunny** (video in the browser, no ffmpeg), **librosa** (beat detection), **faster-whisper** (captions), and **ai-portals** (source of Mollick's Portals).

###### Exporting for X

- **Video:** H.264 High, yuv420p, up to 60 fps, AAC, faststart.
- **Sound:** -14 LUFS integrated, true peak at or below -2 dBTP, measured after the AAC encode, since AAC raises peaks.
- **GIF:** up to 15 MB, 1280x1080, 350 frames, 300 million pixels total. A 6 s loop at 50 fps (300 frames) fits at 960x960, not 1080x1080; at 60 fps it's 360 frames, over the cap.
- **Loops:** render frames 0 to N-1, never N. Frame N is frame 0 again and the duplicate reads as a stutter.

###### When it breaks, paste this

- **Stopped and offered to continue:** "Done means the MP4 renders and every QA check passes with its number. Keep going."
- **Thought for minutes, drew nothing:** switch Max to High. That's it.
- **Hero is a dot:** "At least 170 px wide at 1080p in every main shot. Measure per shot and report."
- **Frozen graphics, checks passed:** "Run freezedetect on a 30 fps draft and plot change per second. Fix every unplanned freeze."
- **Sound early or late:** "Every sound hit comes from timing.json and lands 1 frame after its picture event."
- **Stutter at the seam:** "Render frames 0 to N-1. Frame N-1 flows into frame 0 in pose, velocity, camera and light."
- **Preview and render disagree:** "Every spring and move is closed-form in t. No state between frames."
- **Unwanted labels:** "Only the text listed here appears on screen."
- **Purple gradients, glow orbs, flares:** name them in BANNED. Defaults leave once named.

###### Take 10 is yours

Grab any brief above, swap the brand block and the nouns, keep the numbers, and run it on High. A hamster on a giant typewriter, a robot on a marimba, your mascot on your logo, the shape holds. Clock first, numbers instead of adjectives, measure the hero, fix on stills, press play yourself.

Every prompt and command here is copy-ready. Show me what your mascot does.

###### Before you go

If this saved you a few hours, **follow** [**@0xclayo**](https://x.com/0xclayo). I'm teaching AI new tricks in public, and every breakdown comes with the full prompts.

Bookmark this one too: you'll want these briefs again on your next film.
