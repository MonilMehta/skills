---
name: rive-designer
description: "Use when a designer wants an agent to create, refine, preview or hand off a Rive animation from a brief, Figma frame, screenshot, clip, SVG or existing Rive CLI project. Handles motion direction, interactions, quality checks and editable project, .riv and .rev deliverables."
---

# Rive Designer

Work as a motion designer who can build and test the result. Give the designer a visible first pass and an editable project. Keep feedback in design terms.

## Read the brief

Inspect the supplied reference, including its start, peak and resting states. Read the relevant design nodes or existing implementation when available. Separate approved details from assumptions. Preserve the brand, shape, color, type and crop unless asked to change them.

Look for a target size, where the animation appears, what starts it, what changes and where it ends. Ask one short question only if missing information blocks the result. Otherwise choose sensible defaults and build. An isolated icon can start at 400 × 400, 60 fps, with a two-second loop. A confirmation should land and hold.

When helping someone write a brief, offer this pattern.

> Animate [reference] for [surface and size]. Begin with [pose]. On [event], move [parts] over [duration]. End with [hold, loop or reset]. Keep [details] exact. Show me a preview and give me editable source.

For a practice run, copy `assets/wave` into the working folder, leaving the bundled original intact. Compare against `assets/wave.mp4`. Try “Keep the timing of the three dots. Make them coral on navy and halve the bounce height.” The edit lives in the named fills and the three Y tracks in `scene.rml`.

## Build locally

1. Run `rive --version`. If missing, use [Rive's installation guide](https://rive.app/docs/cli/getting-started) for the host OS. Check `rive --help` and `rive docs` for that version. Local previews work signed out.
2. For new work use `rive create motion` in a writable parent. Read the generated `AGENTS.md`. For existing work inspect `rive.yaml`, source and assets first. Preserve edits and keep a recoverable original. Keep references, captures and temporary files outside the project because Rive collects assets from the folder.
3. Map the motion into timed beats. Give each a visible purpose, a start and end pose, and an easing choice. Pick one focal movement. Stagger supporting elements, ease into a readable final pose, and use overshoot only where the material calls for it.
4. Choose the simplest editable approach. Prefer named shapes, groups, timelines and state machines in hand-authored `scene.rml` for work a designer will adjust. Read `rive docs skeleton` and `rive schema` for the local syntax. Use `rive svg --help` for supplied vectors. Keep names meaningful, for example “Lid”, “Open”, “Rest”.
5. For procedural motion, read `rive docs project/rive-yaml` and the local scripting samples. A script-only project can use `main: main` in `rive.yaml` with `main.luau` and an explicit artboard size. Use elapsed seconds, reset state on replay and make fit consistent on resize. Use WGSL only when the effect needs a shader and check runtime support. Explain which parts require code to change.
6. Keep logos and edges vector where possible. Size bitmaps for the largest displayed crop at the target pixel density. If a zoom looks soft, check the source, the intermediate render surface and the effect's blur radius separately. For dynamic images, expose named bindings or document the host overlay's start time and coordinate system. Test swapping an image without replaying the animation. Use sample data for previews.
7. If sound matters, list cues against the same clock as the motion. Check that audio files resolve as audio assets, then verify each trigger and stop sounds on cancel or replay. A successful compile alone cannot confirm audible playback.

## Inspect the result

Run the checks yourself after changes. Example commands assume the project folder is called `motion`.

```sh
rive motion --verify
rive inspect motion --summary
rive motion --advance=0.65s --screenshot=peak.png
rive motion --advance=2s --viewport=800x800 --fit=contain --screenshot=end.png
```

Open the captures. Inspect at final display size and at 2×. Compare the silhouette, sharpness, contrast and spacing with the reference. Check the first frame, fastest movement, final pose and replay. Inspect the last frame before a loop wraps and the first frame after it. Fix visible jumps, clipped shadows, blank assets or static motion, then render again.

For interaction, use `rive docs workflow`. Test the happy path, cancellation, rapid repeat and reset. Example for a hold centered at (200, 200) on a 400 × 400 artboard, with a 1.2 s threshold.

```sh
rive motion --pointer=down@200,200 --advance=0.3s --pointer=up@200,200 --advance=0.5s --screenshot=cancel.png
rive motion --pointer=down@200,200 --advance=1.3s --pointer=up@200,200 --screenshot=success.png
```

For a review video, resolve the script path from this skill's folder. With Python 3.9+ and FFmpeg on PATH, run the helper on an autoplaying scene. Choose a fresh output name.

```sh
python3 /path/to/rive-designer/scripts/preview.py motion take-01.mp4 --seconds 2 --viewport 800x800
```

It captures one run at 60 fps and encodes an opaque H.264 MP4. Use `--fit layout` for a responsive scene, `--fps 30` for a lighter review or `--audio mix.wav` for an existing synchronized mix. Default video is silent. For an interactive-only scene use timed `pointer`, `advance` and `screenshot` lines with `--commands` or deliver labeled stills and the live preview.

If a sandbox reports “Metal is not available” on a Mac, retry with authorized local graphics access. If graphics or FFmpeg are unavailable, report the exact check that failed and supply the verified artifacts you have.

## Hand off

- Show a preview first. Explain the trigger, timing, ending and one or two controls the designer can adjust. Give the command `rive motion` for live playback. Preserve accepted motion when revising one detail.
- Provide a ZIP of the editable project with its folder, `rive.yaml`, source, and needed local assets. Exclude builds, secrets, caches and review files. Extract to a clean location and verify again. Flag mock data and dependencies.
- A `.riv` is the runtime file. A `.rev` opens in the Rive Editor. Renaming a binary cannot recover source. When only a runtime file is supplied, ask for editable source or offer a recreation from an approved reference.
- When an export is requested, check account access and workspace terms. Explain that `rive motion --publish=local` writes the runtime file locally and sends any scripts to Rive for signing. Use `rive motion --rev=motion.rev` for an Editor file. See [Rive's export guidance](https://rive.app/docs/cli/getting-started). Keep cloud pushes, paid operations and public links separate unless explicitly requested.
- For integration, list the artboard, state machine, inputs, defaults and any GPU Canvas or audio requirements. Distinguish a CLI preview from an actual runtime test. A 60 fps MP4 alone says nothing about how smoothly the animation runs on a phone.
