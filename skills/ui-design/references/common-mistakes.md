# Common mistakes and concrete fixes

Use this as a diagnostic. Start with an observed symptom and choose a small change you can compare. Preserve a deliberate brand choice or reference treatment when it works.

## When the screen feels generic

| Symptom | Try this | How to tell it helped |
| --- | --- | --- |
| A vague promise and two buttons could sell anything | Lead with the useful result. For a receipts app, show one photographed receipt turning into an expense row with the merchant, date and amount | Someone can describe what the product does before scrolling |
| The strongest element is a decorative gradient, glow or floating shape | Let a real product detail, distinctive headline or useful illustration take that space. Keep decoration when it improves grouping, focus or recognition | Cover the decoration. Check whether the decision and product identity are still clear |
| Every paragraph has a badge, icon, subtitle and numbered label | Keep numbers for sequences, badges for meaningful distinctions and labels for needed context | Read the headings alone. They should tell the story without repeated introductions |
| A random word changes color or switches to italic | Choose the phrase the person needs to remember. Try improving the wording and line break first | The headline reads naturally aloud and on the narrowest screen |
| A grid of identical cards hides priorities | Put related settings in rows with shared labels. Use a separate surface for a different task, independent selection or meaningful elevation | People can tell which items belong together and which are actionable |
| Bright strokes, multiple shadows and nested borders fight for attention | Remove one boundary at a time. Retain the boundary needed to find a control or separate overlapping surfaces | The screen still works in low contrast conditions and keyboard focus stays visible |

## When the type feels wrong

| Symptom | Likely cause to check | First intervention |
| --- | --- | --- |
| Everything looks bold, yet nothing stands out | Body, metadata, label and action are all 600 | Set prose back to the reading weight, keep emphasis where the decision is made and compare at actual size |
| A heading looks wider in the build | Different face, weight, tracking, text width or casing | Run the [font check](typography.md) on the actual heading with identical copy before changing its size |
| A muted caption contains the decisive condition | Important copy was styled by position | Put the renewal date next to the cost. Use a readable text color and size |
| Three close sizes appear in adjacent rows | Local overrides have replaced consistent roles | Compare the rows with one shared style. Use alignment or space to show grouping |
| A price jitters or a unit appears detached | Proportional figures, centered currency or a break inside the amount | Test tabular figures in the changing field, align the column and wrap the explanation separately |
| The Latin line looks centered but Hindi marks are cut | Fixed row height, constrained line box or fallback metrics | Test the real string, allow height to grow and verify the script’s actual face |
| All labels are uppercase, tracked out and tiny | A display treatment spread into controls | Restore ordinary casing and spacing on tasks people repeat. Preserve product names and meaningful abbreviations |

## When interaction feels off

- **The pointer chases the control.** Expansion changes the trigger’s position. Preserve the anchor and hit region. Test movement toward every edge and back out slowly.
- **A beautiful empty state hides an outage.** Separate a successful zero-result response from a failure. Offer a way to recover without discarding filters or entries.
- **Everything animates on appearance.** Keep the transition that explains a change or expresses approved branding. Check that repeated use does not delay input and that reduced motion reveals all content.
- **A visibly disabled button gives no way forward.** Name what is missing beside the relevant field. Keep entered values. Make the correction reachable with a keyboard.
- **The last item looks present but cannot be used.** Check sticky actions, keyboard overlap, scroll padding and bottom safe area. Scroll to and activate the final item.
- **The success state changes the wrong row.** Keep stable item identity while requests complete. Try two quick saves, fail one and check that only the failed item offers retry.
- **The mockup depends on perfect data.** Try a missing thumbnail, one result, a very long name, zero and an unusually large value. Avoid invented ratings, urgency, savings and social proof.

## Example critique

> **Checkout, 360px, annual plan selected.** The monthly equivalent is the largest number. The amount due today sits below the sticky action, so a buyer could mistake the monthly amount for the charge. Put the annual total and billing interval above the action. Keep the equivalent as supporting text. Recheck the narrow layout with larger type and switch plans twice to confirm the amount and button update together.

That finding names a state, explains the consequence, suggests a change and gives a way to challenge the recommendation. Avoid reviewing taste as fact. When the only evidence is a still frame, say which behavior needs testing.

The visual review draws on [Anthropic’s frontend design skill](https://github.com/anthropics/skills/blob/main/skills/frontend-design/SKILL.md) and [Taste Skill](https://github.com/Leonxlnx/taste-skill/blob/main/skills/taste-skill/SKILL.md). Use the supplied brief to decide which conventions to keep.
