---
name: ui-design
description: "Design, redesign, prototype or critique mobile and web interfaces. Use for font selection, typography audits, visual hierarchy, Figma fidelity, responsive layouts, interaction states and fixing generic-looking screens."
---

# UI Design

Start with the person’s decision. On a booking screen, someone needs to know which time is still available for four people. The date, party size, availability and price deserve space before a decorative photo or a welcome message.

## Match the request

- **Research first.** Find real products using the exact pattern on the requested platform. Show the relevant screen with a source link when available. Label demos, adjacent patterns and unverified behavior. If the user wants references first, stop there for review.
- **Critique or font audit.** Stay read-only. Rank findings by what blocks the task, misleads, slows scanning or merely looks awkward. For each important finding, give the location, evidence, consequence, smallest useful change and how to verify it. A screenshot supports visual observations. Label inferred typefaces and measurements.
- **Design or prototype.** Produce an editable artifact in the requested medium. Otherwise use the existing design surface or a self-contained local preview. Make the promised interactions work. Label simulated data and outcomes.
- **Implement or refine.** Locate the actual screen, component variant and state in the named project. Reuse existing tokens, assets and behavior. If asked to adjust only the hero typography, preserve the header, animation and rest of the page. Compare against the accepted version.

## Establish the direction

Read the supplied frames, assets and surrounding screens. Separate what is fixed from what is open. For fidelity, match the reference viewport, content, type metrics, crop and state before adapting. For inspiration, identify the useful mechanism and express it in the product’s own language.

For new work, pick a visual decision that follows from the product. A train search can put departure times on a common axis. An exhibition can let one artwork fill the opening view. A checkout should make the order, total and next action easy to verify. If swapping the logo would make the design fit an unrelated business, revisit the content and composition.

When comparing directions, keep the task, content and viewport the same. Vary a meaningful choice, such as a plan comparison versus a single recommended plan with alternatives. Explain what each makes easier.

## Set the type before styling the containers

1. Inventory the established text styles and available faces. Inspect the title, body, primary action, metadata and any critical number. Distinguish the requested font from the one drawing the glyphs.
2. Give each role a purpose. Establish the reading size first, then the main emphasis and supporting detail. Try grouping or spacing before adding another size, weight or family.
3. Set real words at the target width. Inspect line endings, label and icon alignment, line height, number columns and fallback scripts. Keep essential amounts, units and conditions readable when the text grows.
4. For font selection, type changes or a visual audit, use the [typography guide](references/typography.md). It includes candidate faces, sample scales, Figma and native checks, and a way to inspect rendered web fonts.

## Compose the screen

- **Hierarchy.** Follow the eye from the main information to supporting evidence to the action. Use the product’s strongest emphasis on the decision that matters in this state. Let secondary controls remain findable.
- **Spacing.** Set shared edges first. Use smaller gaps within a label/value pair than between unrelated groups. Align repeated prices and actions down the list. Check the silhouette with the text blurred, then read the actual copy.
- **Color.** Assign roles to canvas, surface, text, muted text, action and feedback. Test text on its actual surface, including imagery and overlays. Pair status color with a word or recognizable symbol.
- **Assets.** Preserve brand marks and the real background. Match icon weight, corner treatment and optical size. Check the image focal point at the smallest crop and detail at maximum zoom. Prefer the simplest asset that stays sharp.
- **Copy.** Show the specific benefit, constraint or cost close to the action. Use the product’s terminology. Keep prices, renewal conditions, endorsements and counts grounded in supplied data.
- **Space under pressure.** Decide what wraps, moves or scrolls. Account for system insets, keyboard, fixed controls and the last item. Keep the decision and recovery action reachable.

## What to avoid

Question repeated card shells, labels that repeat headings, decorative gradients, a pill for every status, arbitrary highlighted words, and motion on every row. Keep a treatment when it communicates something useful or belongs to the approved identity. Avoid solving overflow by shrinking all text, clipping important copy or disabling scaling.

For polish requests and critiques, use [common mistakes and concrete fixes](references/common-mistakes.md). For paywalls, motion, forms, responsive layouts or final sign-off, use the relevant sections of [interaction and review](references/review.md).

## Verify the result

Walk the main action through its starting, pending and final states, including interruption, failure and retry where relevant. Keep stable content anchored. Make gesture actions accessible by another input and preserve the outcome under reduced motion.

For built work, inspect the render at the intended size and a constrained size or larger text setting. Fix the most consequential discrepancy and recheck it. For design files, inspect the actual frames and variants. For read-only work, report observations without editing or inventing checks.

Lead with the requested artifact or the most important finding. State the relevant trade-off, what was actually verified and what still needs runtime evidence. Keep the checklists internal unless the user requests an audit.
