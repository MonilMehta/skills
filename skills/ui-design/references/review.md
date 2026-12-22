# Interaction and review

Choose the relevant case. Check a real transition whenever possible. A screenshot can confirm placement, while a click path can establish behavior.

## Lessons from product work

### Reference research and close matches

Check the exact product surface. A QR in a footer, a navigation link to an app and a permanently visible corner prompt solve different problems. If the user wants live corner prompts, show the real location, whether it is always visible, how it expands and how to dismiss it. State which details you could directly verify. Keep related examples separate and link to the original source. Respect a request to review references before designing.

For a supplied Figma frame, record the frame size, variant, assets, typography, component properties, resizing rules and any existing approved interactions. Compare with the same content, screen width and state. Work from larger discrepancies to smaller ones. Correct content width and type metrics before moving an icon by a pixel. If only the header and hero are in scope, compare the next section to catch unintended movement.

### Offers and paywalls

Show what the user gets that they cannot do now. A preview of the unlocked result may explain more than a list of abstract benefits. Keep the amount charged, period, renewal terms and selected plan together near the commitment. If a monthly equivalent is useful, label it separately from the amount billed. Use verified terms only.

Switch plans and check every dependent element, including selected state, price, term, offer eligibility and action. If several variants share a component, inspect each affected variant. Check the smallest screen and larger text with the footer fixed. Keep dismissal, cancellation and recovery visible where the product supports them.

### Motion and visual feedback

When the interaction is approved and the two states need polish, preserve the trigger, anchor, path, timing and reversibility. Compare start, midpoint, end and interrupted return. Use the actual background. Check detail at maximum scale and the handoff between animation and live content. Thin lines that look fine at rest may blur during a zoom. Inspect the source resolution, raster layers, live render and preview compression separately.

For a QR code that grows in place, keep the pointer inside a stable active region. Let keyboard focus expose the same information. Support explicit opening on touch, an accessible destination and predictable dismissal. A link that appears on hover can move the trigger out from under the pointer. Reserve space or reveal the link only on explicit expansion. Inspect both states, rapid pointer entry and exit, and reduced motion. Report scanning as tested only after an actual scan.

### Forms and sheets

Keep the label after typing starts and explain the error close to the field. Check paste, autofill, submit, dismissal, retry and return focus. Verify that the focused control and action are still reachable above the keyboard. A browser reporting an active input proves focus. Confirm the software keyboard separately on the intended platform before claiming it opened.

For a sheet, check drag versus scroll, the last item, background focus, dismissal and reopening. Preserve drafts unless the product explicitly discards them. Returning from a detail view should preserve the original list and scroll position when appropriate.

### Lists, search and async actions

| Condition | What the person should see | Recovery to test |
| --- | --- | --- |
| Initial load | Stable space for expected content and a meaningful loading cue | Slow response, dismissal and re-entry |
| Refresh with existing results | Preserve useful data when valid and indicate refresh | Refresh fails without replacing the whole screen |
| Successful empty result | Explain whether there is no content yet or current filters found nothing | Add an item or clear the limiting filter |
| Timeout or missing response | Explain that current availability is unknown | Retry in place with previous choices intact |
| Confirmed unavailability | Mark the affected option and explain what remains available | Choose another option |
| Optimistic row action | Update only that row, keep its place and make pending state clear | Fail one of two requests arriving out of order. Restore only the affected row |

## Visual and accessibility checks

- **Widths.** Use the reference width, one constrained width and the point where the layout changes. Test immediately on both sides of a breakpoint. For horizontal-language web content, check reflow at 320 CSS pixels and separately check text resizing to 200%. Allow essential two-dimensional content, such as a map, to pan within its region.
- **Contrast.** For WCAG 2.2 AA web review, check normal text at 4.5:1 or higher and large text at 3:1 or higher. The large-text threshold is 18pt regular or 14pt bold, about 24 or 18.7 CSS pixels respectively. Check essential control and state cues against adjacent colors at 3:1 where applicable. Measure composited colors on the weakest part of an image or gradient. Include relevant themes and states. Treat approximate screenshot readings as estimates.
- **Controls.** Measure the hit region separately from the icon. Aim for 44 × 44pt on iOS and 48 × 48dp on Android. The web AA minimum is 24 × 24 CSS pixels with defined exceptions such as sufficient spacing. Prefer comfortable touch targets. Verify neighboring targets do not overlap.
- **Navigation.** Walk keyboard focus in order and check that it stays visible around fixed elements. Check accessible names, roles, selected and expanded states, validation messages and non-color cues. Confirm how a gesture works with touch, keyboard or an equivalent control.
- **Motion.** Check reduced motion with the same content and outcome. Verify that an interrupted animation can recover and no hidden layer keeps intercepting input. A rendered clip’s frame rate alone cannot establish in-app performance.

## Report the evidence

For a critique, put the highest-impact finding first and separate observed defects from hypotheses. For a build, show the result and name the significant change. Give a specific boundary when evidence is limited, for example “Verified keyboard focus in desktop Chrome. Mobile keyboard opening remains untested.” A static mockup cannot establish runtime accessibility compliance.

Review ideas come from [Vercel’s web interface checks](https://github.com/vercel-labs/agent-skills/blob/main/skills/web-design-guidelines/references/command.md). Confirm exceptions in the W3C guidance on [contrast](https://www.w3.org/WAI/WCAG22/Understanding/contrast-minimum.html), [control cues](https://www.w3.org/WAI/WCAG22/Understanding/non-text-contrast.html), [text resizing](https://www.w3.org/WAI/WCAG22/Understanding/resize-text.html), [reflow](https://www.w3.org/WAI/WCAG22/Understanding/reflow.html) and [target sizes](https://www.w3.org/WAI/WCAG22/Understanding/target-size-minimum.html). For native controls, see [Apple](https://developer.apple.com/design/human-interface-guidelines/buttons) and [Android](https://developer.android.com/guide/topics/ui/accessibility/apps).
