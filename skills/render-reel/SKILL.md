---
name: "render-reel"
description: "Render a product turntable or short showcase reel with controlled lighting, floor reflections and timed callouts."
risk: "safe"
license: "MIT"
---

# Render reel

## When to Use

Makes short "3D motion in process" product reels in three.js, where one code-built or loaded model cuts through render looks (a coral light-box hero, a mono studio with a mirror floor and HUD tags, paint or finish swaps with a scan line beside sliding glass spec slabs, a wireframe that draws on and breaks into dust) and back, timed beat for beat to a reference reel and recorded frame-exact. Includes a script that reads any reference video into contact sheets, cuts and a pace chart. Use when someone shares a Pinterest, Dribbble, Behance or Instagram product reel and asks for "this kind of video" or "this style" for their product, wants a lookdev or render-pass reel, a configurator-style colour-swap clip, a wireframe-to-solid reveal, or a fast looping product clip for X, Instagram or a launch page.

## Limitations

Adapted 2026-12-13 from the [upstream guide](https://github.com/Moh4696/open-3d-skills/blob/abb53d2322de84e18c644c4fb43bbddd2cb6ca7e/skills/render-reel/SKILL.md). Resolve relative file paths in [its source directory](https://github.com/Moh4696/open-3d-skills/tree/abb53d2322de84e18c644c4fb43bbddd2cb6ca7e/skills/render-reel).

A render reel shows one object the way a 3D studio's work-in-progress would: the same model in several render passes, cut together fast. The looks are easy to copy; what makes the good ones good is how they move: shots that speed up into their cuts, a camera that holds while the product changes finish, lines that draw themselves on, a solid that grows out of its wireframe. This skill builds all of it from one `render(t)` function, so every frame is exact and repeatable.

## Tools

| File | What it does |
| --- | --- |
| [`scripts/study_reference.py`](https://github.com/Moh4696/open-3d-skills/blob/abb53d2322de84e18c644c4fb43bbddd2cb6ca7e/skills/render-reel/scripts/study_reference.py) | Reads a reference video: contact sheets of every Nth frame, detected cuts, a chart of motion, brightness and colour over time, and a beat table with each shot's pace |
| [`assets/reel.js`](https://github.com/Moh4696/open-3d-skills/blob/abb53d2322de84e18c644c4fb43bbddd2cb6ca7e/skills/render-reel/assets/reel.js) | The kit: `CameraTrack` (orbit keys, speed ramps, cuts), `studioEnv`, `Mirror` (blurred planar reflection), `studioTiles`, `gridLines`, `lightBox` (stepped coral box that can build), `wireframe`, `pointCloud`, `finishSweep`, `materialize`, `slabStack`, `drawingTexture`, `reelComposer` (bloom and grade) |

Requires three.js r169. Model the subject with `threejs-scene` or load a GLB. Record with `frame-capture`.

## Workflow

## Continue the workflow

Continue with the [local guide](references/guide.md) before carrying out the remaining steps.

Checks before showing anyone

<!-- Changed by Cheezer AI, 2026-12-29: 2 missing files restored from the original; repaired after a test run: a missing file -->
