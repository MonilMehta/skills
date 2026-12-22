# Typography that survives the real screen

## Audit the actual text

Pick the few elements that carry the decision. For a checkout, start with the amount, billing period, terms and button. For a feed, start with the name, differentiating detail and action. Compare the approved reference and current render at the same width, scale, copy and state.

For each role that matters, capture the style or token, requested family and weight, actual face when observable, size, line height, tracking, available width and resulting lines. Note visible defects before changing values. Record unknowns as unknown. A screenshot can show a clipped headline without identifying the exact typeface.

**If the reference fits in two lines and the build takes three**, check in this order.

1. Confirm the same string, casing, locale and nonbreaking spaces. Compare the text box width after insets, icons and gaps.
2. Verify the selected family, weight file or variable axis, fallback script and accessibility scale.
3. Compare size, tracking and word spacing. Check width constraints and wrapping rules. Line height changes the block height, rarely the number of words per line.
4. If the text still needs another line, let the container grow or adjust the layout. Rewrite only if copy is in scope. Retest adjacent widths before adding a forced break.

## Choose a face by trying the hard content

Use the product family first. Test another family when it solves a visible problem or defines a requested new direction. Compare specimens at a similar apparent lowercase height, then again at the actual token size. Pick for recognizability, width, available weights, script coverage, numerals and personality. Check that the team can use and distribute the chosen files before bundling them.

| Context | Candidates to compare if the choice is open | What decides |
| --- | --- | --- |
| Native booking or messaging | Platform text styles versus the brand sans | Names remain distinct at row size and the design survives larger accessibility sizes |
| Dense web operations or tables | System sans, Source Sans 3 or IBM Plex Sans | Scan codes like `B10I` and `B1Ol`. Compare amounts and small punctuation at working density |
| Reading and editorial work | Source Serif 4 for reading with Source Sans 3 for controls, or one text family throughout | Read several paragraphs, inspect italics and test the longest heading and narrow caption |
| A distinctive campaign | A brand display face on the headline with the existing UI face on actions | The title has character at both widths and labels still read quickly. Check the fallback while loading |
| English and Hindi in one product | The existing Latin face with a compatible Devanagari face such as Noto Sans Devanagari | Match perceived size and stroke density. Check upper and lower marks, conjuncts and baseline rhythm |

Treat these as starting specimens. A familiar face can be exactly right. Never add a remote font dependency just to create variety. With two families, give each a clear job. A display face that only works at 56px rarely belongs on a 14px filter.

## Set roles, then tune by eye

Here is a starting scale for a compact web booking flow without existing tokens. Values are example CSS pixels, size / line height. Use relative units for scalable web text and platform text styles on native. Derive the next role only when the information needs it.

| Role | Example | Reason to adjust |
| --- | --- | --- |
| Screen title | 28 / 34, 650 if available, otherwise try 600 | Fit two meaningful lines at phone width. Check the actual weight before making it bolder |
| Section or key amount | 20 / 26, 600 | Distinguish the total from line items without competing with the main title |
| Body and field value | 16 / 24, 400 | Start here. Increase leading for sustained reading or crowded marks |
| Action | 16 / 20, 600 | Use padding for the hit area. Allow growth for translated labels |
| Supporting detail | 14 / 20, 400 or 500 | Keep critical terms readable. Move them nearer the price if they are missed |

- **Rhythm.** Aim for roughly 50–75 characters per line for sustained Latin prose on wider screens. Examine a paragraph, a short label and a two-line heading separately. Align baselines of prices and units even when sizes differ.
- **Tracking.** Begin with the face’s own spacing. For a large Latin title, compare normal spacing with a small adjustment such as −0.01em. Check letter collisions. Avoid applying that adjustment to body text, cursive scripts or marks. In a 32px example, −1% tracking corresponds to −0.01em or −0.32px.
- **Wrapping.** Keep related units together where space allows. Balance short headlines if it improves phrasing. Avoid wrapping an entire price sentence in a no-break span. Give the text column room to shrink or move the action below it. Expose the full value if truncation is unavoidable.
- **Numbers.** Use proportional figures in ordinary prose. For aligned prices or a changing timer, try tabular figures, verify the face supports them and test `11:11` beside `00:00`. Align numeric columns to the end and decimals consistently.
- **Optics.** Compare apparent weight on light and dark surfaces. Check how a symbol sits beside capitals, lowercase and a two-line label. Correct a local icon alignment issue locally. Keep the global baseline and line box intact.

## Verify the face on each platform

### Figma and screenshots

Inspect the actual text layers, including mixed styles within a line, component overrides, font warnings, paragraph spacing, line height units, tracking and resizing mode. Compare the text bounds with the parent’s padding and constraints. Distinguish an intentional manual break from a wrapping text box. Preserve text as editable text. Flag missing families before substituting them. A Figma style establishes the design target. Runtime fallback still needs a separate check.

### Web

Inspect the matched styles and font requests. Verify the declared family, weight range, style, variable axes and loaded files. Check for missing variants, simulated bold or italic, accidental overrides and incomplete script subsets. Compare first paint with the settled layout in a clean local preview. Check that an unavailable face leaves the action readable and in reach.

In Chromium, select the visible element containing the text and use **Elements → Computed → Rendered Fonts**. Inspect the price and each script separately if needed. The computed stack lists preferences. A successful font request or `document.fonts.check()` alone cannot establish which glyphs were drawn.

**Optional automation.** In an existing Playwright Chromium test, use the [rendered fonts helper](../scripts/rendered-fonts.cjs) after the target state is visible. Resolve the module path from the test to this installed skill. No extra packages are required by the helper.

```js
const renderedFonts = require("./skills/ui-design/scripts/rendered-fonts.cjs");
const rows = await renderedFonts(page, "h1, .total .amount, button .label");
console.dir(rows, { depth: null });
```

Use a narrow CSS selector in the main document. Each result gives a zero-based match index, computed CSS and the faces Chromium reported with glyph counts. Empty results for hidden text or a wrapper are inconclusive. Select the visible inner text element. The report cannot map each character to a face or prove exact variable axes, simulated weight, clipping or legibility. Inspect the render too.

In an offline example, CSS listed a missing family before Arial. Chromium reported Arial Bold Italic. One mixed line containing Latin, Hindi, Chinese and an emoji used four faces. That can be correct. Look for a missing symbol, mismatched weight, awkward baseline or changed line break before calling fallback a defect.

### Native apps

Trace the style to the bundled asset, registered family or PostScript name, weight mapping and actual native label where inspection is available. Verify platform-specific files and styles. In React Native, compare the requested weight with the available variants. Inspect inherited text props, line limits, scaling, line height and Android font padding before changing any of them.

Use the permitted target platform. Check Dynamic Type on iOS and larger font settings on Android where possible. Let rows grow and secondary elements stack before clipping a price or action. Inspect ascenders, descenders and diacritics on both platforms when both are in scope. Report a source-only review as such. Browser measurements cannot confirm a native render.

## Stress specimen

Try the samples relevant to the product alongside its own content.

- `₹9`, `₹1,23,456.78`, `−12.5%` and `01:09` expose symbol, grouping, minus and width issues.
- `Il1 O0 8B`, `Ångström` and `gypq` expose similar shapes and clipping.
- `नई दिल्ली · ₹१,२९९` and `कृपया पुष्टि करें` exercise marks, conjuncts and numerals. Use actual supported locales for sign-off.
- Try a two-line action, a long unbroken identifier, the largest supported text setting and a missing web font. Check whether the user can still read the decision and complete it.

## Further reading

The approach draws on [Impeccable’s type review](https://github.com/pbakaus/impeccable/blob/main/skill/reference/typeset.md) and [UI UX Pro Max’s font specimens](https://github.com/nextlevelbuilder/ui-ux-pro-max-skill/blob/main/src/ui-ux-pro-max/data/typography.csv). Technical references include [Chrome Rendered Fonts](https://developer.chrome.com/docs/devtools/rendering/apply-effects/#disable-local-fonts), [MDN on font checks](https://developer.mozilla.org/en-US/docs/Web/API/FontFaceSet/check), [Playwright CDP sessions](https://playwright.dev/docs/api/class-cdpsession) and [React Native text styles](https://reactnative.dev/docs/text-style-props).
