---
name: ui-ux-review
description: Review a project's user interface or QA a visible frontend change using Refactoring UI and Nielsen's usability heuristics. Use for UI or UX audits, reviews of generic-looking screens, and verification of meaningful changes to layouts, controls, flows, or UI states.
---

# UI/UX Review

## Set the scope

- **Project review.** Map the main routes, user goals, and shared UI. Sample representative screens and important flows. Expand the sample when a problem appears to come from a shared component or token. Name the coverage and gaps in the report.
- **Change QA.** Start with the requested behavior and the diff. Identify affected screens and consumers of any changed shared component. Compare before and after when practical to distinguish regressions from existing issues. Keep QA proportional to the change.

Infer likely user goals from the brief, docs, routes, and interface when none are supplied. Say when a goal or audience is an assumption. Review requests produce findings. During authorized implementation or fixes, correct and recheck issues within scope and report broader redesign opportunities separately.

When several surfaces are candidates, name the ones in scope and ask before reviewing all of them. If the user already likes one of them, treat it as the reference for tone and density and leave it out of the redesign proposals.

**A review samples; a redesign covers every route.** Sampling representative screens is right when the deliverable is findings. The moment the brief becomes "rework this UI", the deliverable is the whole surface: enumerate the routes from the router, the nav or the screen directory, mark each one in scope or explicitly deferred with the reason, and judge the result by counting per-screen captures against that list. "Correct within scope" is not licence to redesign the one screen the findings happened to describe — a rebuilt page beside five untouched ones reads as two products, and the user spots it on the first click, before the reviewer sees it.

## Commissioning a redesign

When the work is delegated, the brief decides the outcome more than the review
does. A paragraph naming each screen's *function* changes the copy and leaves the
composition alone: with no visual decisions to follow, the result is the shape a
model produces unconstrained — centred hero, a small letter-spaced label above
every section, one uniform card grid, one typeface, one radius, hairline borders
throughout — and every page converges on the same skeleton with different words.

- **Supply the visual system, not the intent.** Type scale and one or two
  families, the palette with a role per colour, the spacing rhythm, how imagery is
  treated, and the composition of each screen in a sentence or two. Intent without
  decisions is exactly what produces the template.
- **State what is banned.** "No centred hero, no eyebrow label above a section, no
  equal-card grid for unequal content, no second visual language beside the one
  the project already has" is checkable. "Make it look good" is not.
- **Pin the design skill on the card and confirm the assignee has it.** Check
  `ls ~/.hermes/profiles/<profile>/skills` before writing the brief: a profile
  without a design-craft skill returns the unconstrained default however good the
  prose is, and a card that pins `tdd`/`code-review` for a visual task pins nothing
  that matters.
- **Look at the captures yourself before the user does.** The before/after
  screenshots are the deliverable to judge — open them, compare pages against each
  other, and catch the page whose sections contradict one another before it reaches
  the person whose taste is at stake.

## Gather evidence

Prefer the running app with representative data. Inspect relevant viewport sizes and walk the interactions that matter to the scope. Check focus, keyboard use, and loading, empty, error, and success states where they affect the task. Exercise consequential actions with safe test data or fixtures. When runtime access is unavailable, use screenshots, existing fixtures, and source. Mark what each can establish and call out behavior you could not verify.

**Locally generated artifacts** (reports, exports, single-file HTML apps) live at a path, not a URL. Serve the directory on loopback — `python3 -m http.server <port>` in the background, then `http://127.0.0.1:<port>/<file>` — and open that. Never capture it from `file://`: module scripts do not load from a file origin, the page paints empty, and the screenshot comes out as a few KB of white that reads like a verdict on the design. Capture with `npx -y playwright@latest screenshot --viewport-size=1440,900 --wait-for-timeout=3000 <url> <out.png>`, and treat a file under ~20KB as a blank render to diagnose before believing anything about it. A capture of the top of a long page reviews only its hero: scroll by section, screenshot each, and read the accessibility snapshot for text that is in the DOM but renders as a broken icon ligature.

## Apply the rules

Read both references for a broad project review. For change QA, read the reference sections relevant to the affected surfaces and behavior.

- [Visual design rules](references/visual-design.md) covers the *Refactoring UI* chapters on starting a design, hierarchy, layout and spacing, typography, color, depth, images, finishing touches, and developing visual judgment.
- [Usability heuristics](references/usability-heuristics.md) covers all ten Nielsen heuristics with checks for real flows, controls, feedback, and recovery.

Treat the existing design system as evidence. Preserve conventions that help users. If a convention causes the same issue across screens, trace it to the shared component or token and recommend a change there. Describe preference-based polish as such.

## Judging whether it reads as machine-made

"Does this look AI-generated?" is a reviewable question, and the answer comes from looking at the image yourself, not from a tool's description of the page. A vision model's prose summary of a screenshot narrates what is present and tends to call any tidy layout "clean and professional"; it will not say the cards are cramped or that an illustration is decoration. Load the screenshot and judge it.

The short list, most decisive first — full set with fixes in [machine-made look](references/machine-made-look.md):

- Copy that praises the product instead of telling the reader what they get.
- A layout that does not fit its content: three cells in a grid built for six, three-line titles inside a narrow column, a wide page with the content bunched left. The same failure wears a different face with heterogeneous imagery: posters, flyers and photos in mixed proportions dropped into a grid at their intrinsic aspect ratio produce ragged columns, dead space and no shared rhythm, so the layout has to impose a frame — a fixed ratio, a mat, a deliberate crop — before the content can read as designed.
- Imagery doing no work: a generated illustration whose `alt` describes the illustration, or artwork cropped until its own text is cut.
- False precision on numbers nobody acts on, and locale drift inside one screen.
- Values reported without a direction of good, and two palettes that were never merged into one.

Separate **templated** (anonymous structure, content fits it) from **machine-made** (the surface contradicts itself or its content) before proposing work: the first needs visual decisions, the second needs deletions and formatting. Cite the element and the measurement, not an adjective — "generic" cannot be acted on, "220px cards in a 1200px container" can.

## Report

Rank actionable findings by task impact and how widely they recur. For each, cite the route, state, and screenshot, reproduction steps, or file location as available. Explain the effect on the user, name the relevant principle, and propose a concrete fix. Group repeated symptoms under a verified shared cause. State what you reviewed and what remains unverified. A heuristic review can identify likely friction. Evidence from users is needed to validate claims about their behavior.
