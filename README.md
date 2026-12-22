# Monil’s skills

Three independent skills for agents that design interfaces, make Rive animations and build working apps. Start with the one that matches what you want to leave with.

| I want… | Use | What to send with the request |
| --- | --- | --- |
| An editable animation and a preview | [Rive Designer](skills/rive-designer/SKILL.md) | A frame or clip, the trigger and how it ends |
| A screen, clickable prototype, font audit or critique | [UI Design](skills/ui-design/SKILL.md) | A task, a screenshot or Figma link, and what should stay fixed |
| A working change in an app | [App Development](skills/app-development/SKILL.md) | The project, where to find the feature and the expected behavior |

## Try it without installing

Unzip the collection, open the folder in a coding agent and paste this request.

> Read `skills/rive-designer/SKILL.md` and use the bundled wave example. Work on a copy. Make the dots coral on navy and halve the bounce height. Keep the two-second loop. Give me the editable project and an MP4 preview.

Compare the result with the [original two-second clip](skills/rive-designer/assets/wave.mp4). The example uses only vector shapes. Local animation work needs the [Rive CLI](https://rive.app/docs/cli/getting-started). The video helper also needs Python 3.9+ and FFmpeg.

## Install only what you use

With Node.js available, run these from the unpacked collection. The first command lists the skills. The second installs only Rive Designer for your Codex user account. Review any overwrite prompt before replacing an existing copy.

```sh
npx skills add . --list
npx skills add . --skill rive-designer -a codex --copy -g
```

Substitute `ui-design` or `app-development` for the other skills. Use `--skill '*'` for all three. For Claude Code, substitute `-a claude-code`. Start a fresh agent session after installation.

For a project-only installation, run this from the project and replace the example path with the location of this collection.

```sh
npx skills add /path/to/monil-skills --skill ui-design -a codex --copy
```

Copies remain available if you move the download. Reinstall to pick up later edits. See the [skills CLI](https://github.com/vercel-labs/skills) for installer options.

## Try one feature from three angles

Each prompt works separately. When moving between them, attach the actual output of the previous step.

### UI Design

> Use $ui-design to prototype a saved places list for a 360px phone. Keep the existing header. Include a very long place name. Show how an empty list differs from a failed load, and let me try the recovery.

For a review of existing work, use this prompt.

> Use $ui-design to compare this screen with the Figma frame. Check which fonts actually render in the title, prices and Hindi labels, and explain any difference in wrapping. Rank the three most useful fixes. Keep this review read-only.

Explore the [typography guide](skills/ui-design/references/typography.md), [common mistakes and fixes](skills/ui-design/references/common-mistakes.md) and [interaction review](skills/ui-design/references/review.md). Screenshots are enough for visual feedback. Confirming actual font use requires access to the running interface. The optional web inspector works in an existing Playwright Chromium test.

### Rive Designer

> Use $rive-designer to animate the bookmark from this screen. Start on tap, fill the icon in 220 ms and hold. Give me a way to reverse it if saving fails. Keep the icon legible at 24px. Include the trigger names, editable files and a preview.

### App Development

> Use $app-development to wire this bookmark into the existing list. Respond immediately, ignore repeat taps on a pending item and allow other rows to work. If saving fails, undo that row's animation and let me retry. Test with two requests finishing out of order.

## Add another skill

Create `skills/<short-name>/SKILL.md` with a matching lowercase, hyphenated `name` and a `description` that says when to use it. Keep required examples and scripts inside that skill’s folder. Add a row above, run `npx skills add . --list`, then try a realistic prompt with only that skill installed.

Use original or redistributable examples. Keep private assets, exported client work and credentials outside this collection.
