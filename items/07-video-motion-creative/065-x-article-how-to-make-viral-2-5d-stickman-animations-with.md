---
id: 65
title: "X Article: \"How To Make Viral 2.5D Stickman Animations With Claude (Free Kit Inside)\""
category: "Video & motion creative"
author: "caesar"
handle: "@caesarscales"
posted: "Tue 24 Nov 2026, 12:08 WET (UTC+0)"
source_url: "https://x.com/caesarscales/status/2125199782557991411"
saved_note: ""
---

<a id="item-65"></a>

# 65. X Article: "How To Make Viral 2.5D Stickman Animations With Claude (Free Kit Inside)"

> **Shared:** Tue 24 Nov 2026, 20:48 WET (UTC+0) · **Category:** Video & motion creative · **Source:** https://x.com/caesarscales/status/2125199782557991411

- **Shared in #autonomous-companies:** Tue 24 Nov 2026, 20:48 WET (UTC+0)
- **Category:** Video & motion creative
- **Link:** https://x.com/caesarscales/status/2125199782557991411

- **Author:** caesar (@caesarscales)
- **Type:** X Article
- **Posted:** Tue 24 Nov 2026, 12:08 WET (UTC+0)
- **Link:** https://x.com/caesarscales/status/2125199782557991411
- **Metrics (as of 29 Nov 2026):** 387,430 views · 1,197 likes · 186 reposts · 57 replies · 50 quotes · 3,379 bookmarks

##### X Article: How To Make Viral 2.5D Stickman Animations With Claude (Free Kit Inside)

<sub>Article URL: https://x.com/i/article/2124988895905624064</sub>

![065-cover](https://pbs.twimg.com/media/HX45W-va8AAhGrc?format=jpg&name=orig)

a cartoon short about an ancient jar got 32M views , its a bean head character inside a 3d world telling a story and the channel behind this posts 6 of these a week 


he got 100M views in the past 30 days averaging 8M views per vid the style is a mix of 2d characters with a 3d background 


*Embedded video (65s)* — click the thumbnail to open the saved MP4. Spoken audio and on-screen text are not transcribed.

*[video: 065-vid-01.mp4 — not included in this export]*
<sub>Video file: images/065-vid-01.mp4 · original: https://video.twimg.com/amplify_video/2125142717076529152/vid/avc1/720x1280/rC6e8wClnPT4me8K.mp4?tag=29</sub>

i wanted to know how a video like this actually gets made 

so i studied 20 of his most viewed videos frame by frame. thats about 33,000 frames measured one by one and everything i learnt in the process is in this article 

> By the end of this article you will have the entire production pipeline + a full on kit to recreate these vides exactly containing over 33,000 analyzed frames , 55 numbered rules claude goes through before rendering and every tool u need for this (all of the tools except claude are free) 

###### Chapters

- **I. Introduction** 
- **II.** **The Analyzed Numbers**
- **III. The Production Pipeline**
- **IV. The Rulebook**
- **V. What this wont do**
- **VI. The Free Kit** 

###### **I. Introduction**

everyone thinks these are cheap stickman animations but they actually arent 

look closely the characters are flat 2D but the world around them is almost all in 3D with real 3 Dimensional objects 

houses , lamps , coins , smoke , paper etc. everything has depth and a thick ink outline so it matches the character outline 

the camera NEVER stops moving there is motion in almost every frame , something is always happening on the screen 

that is exactly why people watch it to the end. Their eyes never get a frame to rest on which keeps the retention insanely high and leads to insane numbers 

and every part of this can be made with claude code 

###### II. The Analyzed Numbers

i analyzed over 33,000 frames , shot by shot and this is what 33k REAL frames look like and the numbers they show 

![065-img-02](https://pbs.twimg.com/media/HX4QocCaAAAir-0?format=jpg&name=orig)

1. 96.6% of the frames have something moving 
2. only 3.4% of the frames are dead (frames where nothing moves at all)
3. the camera moves on 83.5% of the frames 
4. not a single hard cut in the median video 
5. the picture changes about every 2.1 seconds 
6. something new starts about every 1 second 
7. the narration runs at around 3.67 words per second with almost no pauses 

###### III. The Production Pipeline 

###### Step 1 : Pick the story and write a script  

you give claude a story or an idea claude studies the kit and cross refrences it with the formula from the study and writes the script 

###### Step 2 : Make the Voiceover

claude asks for your ElevenLabs API key and turns the script into a voiceover

it tells you the credit cost first and makes ONE take

then ffmpeg (a free audio and video tool run from the command line) speeds the voice up a little and cuts the silences without ever clipping a word

###### **step 3: time every word**

claude uses Whisper. its a free speech to text tool that listens to the voiceover and records the exact moment every word is spoken

everything else in the video is timed to those word times

###### **step 4: design the characters**

![065-img-03](https://pbs.twimg.com/media/HX4WnnnaMAAH-Ir?format=jpg&name=orig)

claude draws every character with code on an HTML canvas. circles and lines and colours

its not an AI image generator so the face cant change between shots

every pose and expression (grin, shock, pointing) is saved as a flat cutout

every video gets a new cast. you see a design sheet and say yes before anything gets built

###### **step 5: plan every frame**

claude uses three.js to plan the camera path

three.js is a 3D engine that runs in a web browser. here its only used to work out where the camera goes and where each character stands on every frame

###### **step 6: build the 3D world**

a Python script builds every set in Blender from simple shapes

it adds cartoon lighting and a dark outline on everything so the world matches the characters

props like coins and sparks and confetti and a car are real 3D objects

###### **step 7: render the frames**

Blender renders with EEVEE on YOUR GPU

it goes through the plan frame by frame, puts the camera where it should be, drops the character cutouts into the 3D world and saves each frame as an image

this is the slow part. how long it takes depends on your GPU

###### **step 8: make the sound**

real sound effects from free sites like Mixkit and Pixabay

each one lands on the exact frame where something happens. whooshes on camera moves, chimes on reveals, thuds and squeaks on actions

about 8 effects every 10 seconds, all of them under the voice

###### **step 9: captions**

Python turns the Whisper word times into bold captions that show one or two words at a time

###### **step 10: put it all together**

ffmpeg joins the frames into one video, adds a soft glow on the faces, burns in the captions and mixes the sound

###### **step 11: one click**

claude doesnt do steps 5, 7 and 10 in its own cloud and burn your usage

it sends a windows .bat file to your PC and you double click it. the heavy work runs on your machine

after all these steps out comes a video like this 

*Embedded video (61s)* — click the thumbnail to open the saved MP4. Spoken audio and on-screen text are not transcribed.

*[video: 065-vid-04.mp4 — not included in this export]*
<sub>Video file: images/065-vid-04.mp4 · original: https://video.twimg.com/amplify_video/2125161737364320256/vid/avc1/720x1280/2iNd4PJLhNb_oa5g.mp4?tag=29</sub>

###### IV. The Rulebook 

the kit has a rulebook claude checks before anything gets saved to your PC

-> every clause of the script gets a story action AND a camera move. if a sentence cant be acted out it gets rewritten

-> the character does exactly what the narrator says on that word

-> faces change expression every 0.3 to 0.8 seconds. eyes dart. mouths move on quoted lines

-> faces stay pure white in every scene. lighting never turns a character orange or blue

-> 3 or more characters on screen in at least a quarter of the frames so someone is always there to react

-> the background is always alive. water and smoke and birds and crowds

-> only the characters are 2D. everything else in the background is real 3D

-> every noun in the script gets a visual 

**before the render you get a contact sheet of stills from every shot. thats where you catch an empty frame or a face out of shot while fixing it is still free**

###### V. what this wont do for you

i want to be straight about this 


- the kit wont give u a new idea for a video every idea claude gives has been recycled hundreds of times and is unoriginal a good topc is what makes a good video 
- some videos will flop no matter how good they look. mine have too
- the voice costs ElevenLabs credits and the render needs a decent GPU 
- youtube pushes down mass produced repetitive content. change the story and the cast every time

###### VI. The Free Kit

> everything in this article + more , all of it with refrences and proofs is saved in a FREE kit + skill 

![065-img-05](https://pbs.twimg.com/media/HX4dT9xbkAAG3qe?format=jpg&name=orig)

What the kit contains : 

- the rulebook claude follows on every video
- the full frame by frame study of 33,000 frames
- the script and hook formulas
- the character renderer and a roster of ready characters
- the Blender world builder and the render .bat for your PC
- the voice, timing, caption and QA tools

****REAL VIDEOS GENERATED FROM THIS KIT WILL BE IN THE QUOTES SECTION OF THIS ARTICLE****

###### **Get the kit here for free :** https://stickstyle.pages.dev/ 

> You dont have to pay me anything or give me your email , all i ask for is a follow so you see the next one now go make smth awesome with the kit 

*my DMs are open if you want to work with me*

###### **~Caesar**

##### Same-author thread (1 follow-up post by @caesarscales)

**2/2** <sub>Tue 24 Nov 2026, 12:13 WET (UTC+0) · https://x.com/caesarscales/status/2125201237322965275</sub>

Heres the kit :
