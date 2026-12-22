---
name: app-development
description: "Build, debug or integrate features in a working app, including React Native, Expo, SwiftUI and web. Use for changes that involve real interaction, navigation, persistence, API calls or native behavior. For a visual concept or standalone animation, use the matching design workflow."
---

# App Development

Work backwards from the user's next action. Find where the app actually decides the outcome, change that path, and test what the user can observe.

## Establish the contract

- Identify the surface, trigger, state immediately after the action, and state after success, failure or cancellation. Use the brief and existing tests to resolve ambiguity. Ask only for a product choice that changes the implementation.
- When a user says a feature is missing, check the route, persona, platform, flags and eligibility in the checkout they named. Similar-looking screens can have different owners.
- For a new app, start with one working path through the requested platform. Prefer a small local example when remote data is unavailable. Label mock data and keep it behind the same interface a real adapter will use.

## Follow one action through the code

Read the nearest sibling that already solves a similar problem. Trace the event from the view through the state owner to persistence or the service, then back to every surface that reads the result. Check route parameters, caches, errors and analytics only where this action touches them.

Find the smallest place that owns the invariant. If an item must stay saved across navigation, a button's private state alone cannot own that decision. If the change is purely local, keep it local. Respect existing navigation, styling, package manager, data access and test conventions.

## Implement the behavior

Pick the rows that matter for this feature.

| Situation | Decision to make | How to check it |
| --- | --- | --- |
| Response arrives late | Decide which state can be shown optimistically and which requires confirmation. | Hold the promise open and inspect the screen before resolving it. |
| Another action starts | Scope pending work to the affected identity. Define what happens to repeat taps. | Use two items and complete requests in reverse order. |
| A write fails | Preserve useful input, undo only the failed change and make recovery possible. | Reject, retry and verify the old error clears. |
| The user leaves or switches accounts | Decide whether work continues. Keep results attached to the correct user and route. | Navigate away and back with a request in flight. |
| A gesture controls a real action | Separate progress from commitment. Name the point where external work becomes valid. | Release early, cross the threshold, then replay. Count side effects. |
| A design includes motion | Establish a single owner for the transition and its cancellation. Use a stable final state with reduced motion. | Interrupt the transition. Check hit targets and accessibility after it settles. |

For analytics, preserve the distinction between intent, accepted action and success. Reuse the app's event boundary. A visual replay must not repeat a write. Avoid triggering real payments, messages or other irreversible actions in a test.

## Prove it works

- For a defect, capture a failing case first when practical. Prefer a controlled clock or deferred response over arbitrary sleeps. Assert intermediate state and the final result through the public interface.
- Run the smallest meaningful tests, then the relevant type, lint or build checks. Compare the edited files with the starting point. In Git, check staged and unstaged changes separately. Leave unrelated work intact.
- For a visible change, inspect the real surface on an allowed target if available. Respect requests for code-only work. Distinguish a simulated response, a successful request and an observed downstream result.
- For performance claims, compare the same workload and build on the same target. Name the measurement, cold start and steady state separately. Recording frame rate cannot establish app throughput.

Give the user the changed behavior, evidence, and any untested path or product assumption. Link to the key implementation or a runnable artifact. Keep an analysis-only request read-only.
