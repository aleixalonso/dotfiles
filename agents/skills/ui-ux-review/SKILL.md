---
name: ui-ux-review
description: Review a project's user interface or QA a visible frontend change using Refactoring UI and Nielsen's usability heuristics. Use for UI or UX audits, reviews of generic-looking screens, and verification of meaningful changes to layouts, controls, flows, or UI states.
---

# UI/UX Review

## Set the scope

- **Project review.** Map the main routes, user goals, and shared UI. Sample representative screens and important flows. Expand the sample when a problem appears to come from a shared component or token. Name the coverage and gaps in the report.
- **Change QA.** Start with the requested behavior and the diff. Identify affected screens and consumers of any changed shared component. Compare before and after when practical to distinguish regressions from existing issues. Keep QA proportional to the change.

Infer likely user goals from the brief, docs, routes, and interface when none are supplied. Say when a goal or audience is an assumption. Review requests produce findings. During authorized implementation or fixes, correct and recheck issues within scope and report broader redesign opportunities separately.

## Gather evidence

Prefer the running app with representative data. Inspect relevant viewport sizes and walk the interactions that matter to the scope. Check focus, keyboard use, and loading, empty, error, and success states where they affect the task. Exercise consequential actions with safe test data or fixtures. When runtime access is unavailable, use screenshots, existing fixtures, and source. Mark what each can establish and call out behavior you could not verify.

## Apply the rules

Read both references for a broad project review. For change QA, read the reference sections relevant to the affected surfaces and behavior.

- [Visual design rules](references/visual-design.md) covers the *Refactoring UI* chapters on starting a design, hierarchy, layout and spacing, typography, color, depth, images, finishing touches, and developing visual judgment.
- [Usability heuristics](references/usability-heuristics.md) covers all ten Nielsen heuristics with checks for real flows, controls, feedback, and recovery.

Treat the existing design system as evidence. Preserve conventions that help users. If a convention causes the same issue across screens, trace it to the shared component or token and recommend a change there. Describe preference-based polish as such.

## Report

Rank actionable findings by task impact and how widely they recur. For each, cite the route, state, and screenshot, reproduction steps, or file location as available. Explain the effect on the user, name the relevant principle, and propose a concrete fix. Group repeated symptoms under a verified shared cause. State what you reviewed and what remains unverified. A heuristic review can identify likely friction. Evidence from users is needed to validate claims about their behavior.
