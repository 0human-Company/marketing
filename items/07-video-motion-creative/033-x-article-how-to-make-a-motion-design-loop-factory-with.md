---
id: 33
title: "X Article: \"How to make a motion design loop factory with Opus 5.5\""
category: "Video & motion creative"
author: "qibaz"
handle: "@QibazX"
posted: "Mon 09 Nov 2026, 18:48 WET (UTC+0)"
source_url: "https://x.com/qibazx/status/2119864775760859351"
saved_note: ""
---

<a id="item-33"></a>

# 33. X Article: "How to make a motion design loop factory with Opus 5.5"

> **Shared:** Sat 21 Nov 2026, 17:44 WET (UTC+0) · **Category:** Video & motion creative · **Source:** https://x.com/qibazx/status/2119864775760859351

- **Shared in #autonomous-companies:** Sat 21 Nov 2026, 17:44 WET (UTC+0)
- **Category:** Video & motion creative
- **Link:** https://x.com/qibazx/status/2119864775760859351

- **Author:** qibaz (@QibazX)
- **Type:** X Article
- **Posted:** Mon 09 Nov 2026, 18:48 WET (UTC+0)
- **Link:** https://x.com/QibazX/status/2119864775760859351
- **Metrics (as of 29 Nov 2026):** 4,947 views · 20 likes · 1 reposts · 1 replies · 1 quotes · 17 bookmarks

##### X Article: How to make a motion design loop factory with Opus 5.5

<sub>Article URL: https://x.com/i/article/2119850950932471808</sub>

![033-cover](https://pbs.twimg.com/media/HWtFtBQXYAAKCc7?format=jpg&name=orig)

you write **one** prompt in the evening

Opus 5.5 builds a single animated scene with every look stored as a number

a script spins it into **30** different loops

by morning there are **30** MP4s in a folder, and none of them jumps at the seam

here's the whole factory, step by step

---

###### 30 Loops, One Pipeline

the factory has five parts:

**→** params.json holds the numbers for every variant 

**→** loop.html is one three.js scene that reads those numbers 

**→** render.py steps through the scene frame by frame 

**→** a seam check rejects any loop whose last frame doesn't match its first 

**→** ffmpeg turns the frames into MP4s, and a contact sheet shows all 30 at once

![033-img-01](https://pbs.twimg.com/media/HWs63DUXMAAh2Qb?format=jpg&name=orig)

---

###### The Folder Opus 5.5 Works In

make this folder before you write a single prompt:

```
loop-factory/
  loop.html        the template scene
  params.json      30 variants, one object each
  sweep.py         writes params.json from seeds
  render.py        renders frames for one variant
  frames/07/       00000.png ... 00359.png
  out/             loop_01.mp4 ... loop_30.mp4
  thumbs/          one still per loop
  sheet.png        all 30 on one image
```

one folder per client job

copy the whole thing, change params.json, and the factory runs again

---

###### Why Most Loops Jump at the Seam

a loop jumps when any value at the last frame doesn't equal its value at the first frame

five rules fix that for every scene:

1. pick a loop length T in seconds and never change it mid-render
2. turn time into a phase that goes once around a circle
3. every motion uses whole-number multiples of that phase
4. noise is sampled on a circle, so it returns to where it started
5. no Math.random while rendering. use a seeded generator once, at setup

in code, that's it:

```javascript
const T = 6;                                  // loop length, seconds
const phi = (t / T) * Math.PI * 2;            // 0 to 2π over one loop

mesh.rotation.y = phi;                        // one full turn per loop
mesh.position.y = Math.sin(phi * 2) * 0.5;    // two bobs per loop
const n = noise3(Math.cos(phi) * 1.5, Math.sin(phi) * 1.5, seed); // looping noise
```

the classic mistake is sin(phi * 1.5)

half a wave is still in the air when the loop restarts, so it jumps

---

###### Lock the Loop to the Beat

a loop that sits on music feels twice as good

the math is one line. in 4/4 time:

```plaintext
T = bars × 4 × 60 / BPM
```

**→** 120 BPM, 4 bars: T = 8 s 

**→** 128 BPM, 2 bars: T = 3.75 s 

**→** 110 BPM, 2 bars: T = 4.36 s, *which is a bad pick*

at 60 fps, T × 60 must be a whole number of frames

3.75 s gives 225 frames, so it works. 4.36 s gives 261.8, so the loop drifts off the beat

pick bars and BPM until the frame count comes out whole

then put the beat inside the motion:

**→** 4 bars hold 16 beats, so sin(phi * 16) pulses once on every beat 

**→** sin(phi * 4) swells once per bar 

**→** a scale pop on the downbeat is a sharp curve on phi * 4

tell Opus 5.5 the BPM and the bar count, and ask it to sync every pulse to these multiples

---

###### The One Prompt That Builds the Template

paste this into Claude Code with Opus 5.5:

```plaintext
build loop.html: a single-file three.js scene at 1080x1350 that reads its look from params.json,
picking the variant from the URL (?v=07).

loop rules, follow exactly:
- loop length T comes from params, in seconds
- define phi = (t / T) * 2π and drive every motion with whole-number multiples of phi
- noise must be sampled on a circle in noise space so it returns to its start
- no Math.random at render time. use a seeded RNG once at setup
- expose window.renderAt(t) that draws exactly one frame for time t
- in render mode, never use requestAnimationFrame

the scene: soft lit 3D shapes on a gradient background. palette, shape, count, motion,
camera and speed all come from params. it must look good as a still at any frame.

then write sweep.py that writes 30 variants to params.json from seeds 1-30, using the ranges
in my parameter table. show me variants 1, 12 and 25 as stills before anything else.
```

the last line matters

you see three stills before a single loop renders, so a bad template dies early

---

###### Three Templates Worth Building First

one template is a product. three templates are a catalog

start with these, in this order:

1. abstract shapes. soft 3D forms orbiting on a gradient. the easiest to sell and the hardest to get wrong. palette and shape do all the work
2. kinetic type. one word or short phrase that breathes, splits and reassembles. clients put their own slogan in params.json. keep the text huge: at phone size, anything below about 90 px tall stops being readable
3. product orbit. a simple product shape turning on a pedestal under studio light. shops use it on their screens all day. swap in their colors and their logo shape

for each new template, change only the scene part of the prompt

keep the loop rules, renderAt and the stills check exactly the same

that's what turns three prompts into one factory

![033-img-02](https://pbs.twimg.com/media/HWs83EZWUAA-b6W?format=jpg&name=orig)

---

###### Turning One Scene Into 30

every variant is the same scene with different numbers

these are the knobs and the ranges to start with:

| parameter | what it changes | starting range |
| --- | --- | --- |
| palette | the 3 main colors | 12 hand-picked palettes |
| shape | the main form | sphere, torus, ribbon, blob |
| count | number of objects | 3 to 40 |
| motion | how things move | orbit, wave, breathe, swirl |
| speed | turns per loop | 1, 2 or 3 |
| camera | camera move | static, slow orbit, push in |
| T | loop length | 4, 6 or 8 s |
| seed | small variations | 1 to 30 |

two rules for good variety:

**→** hand-pick the palettes. random colors give you 30 muddy loops 

**→** keep speed a whole number. 1, 2 or 3 turns per loop, nothing in between

one params.json entry looks like this:

```json
{ "v": 7, "seed": 7, "T": 6, "palette": "dusk", "shape": "torus",
  "count": 12, "motion": "orbit", "camera": "slow-orbit", "speed": 2 }
```

---

###### Make It Look Expensive

cheap loops share the same five problems

these starting values fix most of them:

**→** **light**: one warm key light and one soft cool fill. never more than two lights casting shadows 

**→ materials**: roughness between 0.3 and 0.6. fully glossy looks like plastic, fully matte looks flat

**→ colors**: 3 colors plus 1 accent. the accent appears on one object only 

**→** **camera**: at most one slow orbit per loop. a fast camera makes viewers dizzy 

**→** **easing**: build motion on (1 − cos(phi * k)) / 2 instead of raw sin. it starts and stops softly, and it still loops

add a light film grain over the gradient

grain hides color banding, the stepped bands you see in smooth gradients after compression

ask Opus 5.5 for grain at about 3 percent opacity, seeded by the seed plus the frame number modulo the loop’s frame count, so the last frame wraps back to the first

---

###### Render Frames Without a Screen Recorder

a screen recorder drops frames, so step the scene yourself

render.py calls renderAt(t) for every frame and saves a PNG:

```python
from playwright.sync_api import sync_playwright
import sys, os

import json
v, FPS = sys.argv[1], 60
T = next(p["T"] for p in json.load(open("params.json")) if p["v"] == int(v))
FRAMES = round(FPS * T)
os.makedirs(f"frames/{v}", exist_ok=True)
with sync_playwright() as p:
    page = p.chromium.launch().new_page(viewport={"width": 1080, "height": 1350})
    page.goto(f"file://{os.getcwd()}/loop.html?v={v}")
    for i in range(FRAMES):
        page.evaluate(f"window.renderAt({i / FPS})")
        page.screenshot(path=f"frames/{v}/{i:05d}.png")
    page.evaluate(f"window.renderAt({T})")
    page.screenshot(path=f"frames/{v}/seam.png")
```

then ffmpeg makes the MP4:

```bash
ffmpeg -framerate 60 -i frames/07/%05d.png -c:v libx264 -pix_fmt yuv420p \
  -crf 16 -preset slow -movflags +faststart out/loop_07.mp4
```

these export settings work as a starting point:

| setting | value | why |
| --- | --- | --- |
| resolution | 1080x1350 | 4:5 takes more of the phone screen than 16:9 |
| frame rate | 60 fps | smooth motion on every screen |
| codec | H.264, yuv420p | plays everywhere |
| quality | CRF 16 | sharp but still small |
| loop length | 4 to 8 s | short loops replay more |
| flag | -movflags +faststart | starts playing before it fully downloads |

---

###### The 2-Second Test That Rejects Bad Loops

render.py already saved seam.png, the frame at exactly t = T

a perfect loop draws the same image at t = T as at t = 0

compare them:

```bash
ffmpeg -i frames/07/00000.png -i frames/07/seam.png -lavfi psnr -f null -
```

read the "average" value at the end:

→ inf or above 50 dB: the loop is seamless, keep it 

→ below 50 dB: something doesn't return to its start

when a loop fails, send Opus 5.5 this:

```plaintext
the seam check failed on variant 12: frame 0 and the frame at t = T differ.
find every value that doesn't return to its start at t = T and fix it
without changing how the loop looks. then re-render variant 12 only.
```

50 dB is a starting value

tighten it if you see a twitch on your phone, loosen it if grain makes good loops fail

---

###### Five Ways a Loop Breaks

these show up in almost every first batch

1. a twitch at the seam. the PSNR check catches it. the cause is nearly always a half-wave like sin(phi * 1.5) or a camera that doesn't return home
2. bands in the gradient. add grain and lower the CRF to 14. banding gets worse after X re-encodes the upload
3. flickering shadows. the shadow map is too small or the bias is off. ask Opus 5.5 to raise the shadow map to 2048 and tune the bias until stills at frames 0, 120 and 240 are clean
4. a loop that looks different every render. something calls Math.random at render time. search loop.html for it and move it to the seeded setup
5. too busy to read on a phone. cut the count parameter in half and check the stills again at 30 percent zoom

---

###### Pick Winners From One Contact Sheet

don't watch 30 videos

grab one still from each loop and tile them:

```bash
mkdir -p thumbs
for f in out/*.mp4; do
  ffmpeg -v error -ss 3 -i "$f" -frames:v 1 "thumbs/$(basename "$f" .mp4).png"
done
montage thumbs/*.png -tile 6x5 -geometry 180x225+8+8 sheet.png
```

montage comes with ImageMagick

look at sheet.png, cross out the weak ones, and watch only the survivors at full speed

expect to keep about two thirds. the rest go back for new seeds

---

###### Run All 30 While You Sleep

one command renders, encodes and checks the whole batch:

```bash
for v in $(seq -w 1 30); do
  python render.py $v && ffmpeg -v error -framerate 60 -i frames/$v/%05d.png \
    -c:v libx264 -pix_fmt yuv420p -crf 16 -preset slow -movflags +faststart out/loop_$v.mp4
done
```

ask Opus 5.5 to wrap it in a script that writes the seam result for every variant into report.txt

in the morning, open report.txt first, then sheet.png

---

###### Name It So Clients Can Reorder

name every file so it explains itself:

```
cafeluna_v07_dusk-torus_6s.mp4
```

client, variant, look, length

deliver one folder per job:

- the MP4s 
- sheet.png so the client sees everything at a glance 
- params.json, kept on your side

params.json is your reorder button

when the client wants the same loops in winter colors, you change one palette and re-render only the variants they picked

a change request now takes minutes

---

###### Who Pays for a Folder of Loops?

the same factory sells to four kinds of buyers:

**→** music artists: short vertical loops behind a track. check Spotify's current Canvas specs before you render 

**→** shops and cafes with screens: a branded loop that runs all day 

**→** streamers: animated backgrounds and "starting soon" screens 

**→** social accounts: backgrounds for text posts and reels

the offer that's easy to say yes to:

1. 10 loops in their brand colors 
2. 3 stills for approval before the render 
3. one round of changes 
4. delivered as MP4 in one folder

the brand colors go straight into params.json as a palette

that's the only part of the template that changes per client

---

###### Does $20 a Month Pay Back?

| item | number |
| --- | --- |
| Claude Pro with Opus 5.5 | $20 a month |
| frames per 6 s loop at 60 fps | 360 |
| render time per loop | 1 to 3 min, measure yours |
| 30 loops | 30 to 90 min, overnight |
| loops you keep | about 20 of 30 |
| starter pack price | 10 loops for $150 |

the template takes one evening

every batch after it takes a palette, a seed list and one night of rendering

sell one 10-loop pack and the whole month of Opus 5.5 is paid for

here's how the hourly rate moves once the template exists:

**→** first pack: about 4 hours on the template plus 1 hour picking and delivering. $150 for 5 hours is $30 an hour

**→** second pack, same template: 1 hour of your time. $150 for 1 hour 

**→** tenth pack: still 1 hour, and the template keeps getting better because every fix lands in loop.html

that's the whole point of a factory

the first job pays for the machine. every job after it pays you

once you have three templates and a few happy clients, offer a monthly plan: a fresh batch of loops in their colors every month for a fixed price

measure your own render time on the first batch and price the next one from it
