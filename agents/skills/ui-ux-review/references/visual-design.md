# Visual design rules

These are review checks adapted from Adam Wathan and Steve Schoger's *Refactoring UI*. Page numbers refer to the book's printed pages. Use the checks to explain a visible problem and pick the smallest change that addresses it. Examples and ranges are starting points. Judge them against the product, its data, and its audience.

## Starting a design (pp. 6-28)

- **Start with one working feature.** Review the form, table, or decision the user came for before judging the shell. If the navigation competes with the work, try improving the feature in place before redesigning the frame.
- **Resolve structure before finish.** Review the order, grouping, and relative priority of content before debating color, radius, or shadows. A low-detail sketch can help isolate a structural issue.
- **Use actual content early.** Review one representative flow with realistic data. Use it to expose decisions about density, wrap, and states before proposing a full set of layouts.
- **Name the intended character.** Check whether type, color, corner shapes, and copy express a coherent personality suited to the audience. Before recommending a new direction, identify which decisions already distinguish the product.
- **Constrain repeated decisions.** Inventory the sizes and styles used for comparable jobs. If tiny differences carry no meaning, consolidate them into a few reusable choices. Add a role when it solves a recurring problem.

## Visual hierarchy (pp. 29-54)

- **Identify the first thing to notice.** Compare what attracts attention at a glance with the main decision on the screen. If a group of cards reads as equally important, make the leading information distinguishable before adding more decoration.
- **Vary weight and contrast as well as size.** A compact, darker label or a heavier value can establish priority without upsetting the layout. Reserve the strongest treatment for the highest-priority information.
- **Check secondary text on its actual background.** A neutral gray selected for white can look muddy on a colored surface. Try a tone related to that surface, then measure contrast on the rendered pairing. Keep secondary text legible.
- **Reduce competing emphasis.** When the main action feels lost, first check whether adjacent decoration, headings, or controls are unnecessarily prominent. Compare the result after quieting the competition.
- **Use context to carry meaning.** A familiar format or a closely grouped unit can make an additional visible label redundant. Keep visible and accessible labels when the context is ambiguous, especially for controls and unfamiliar values.
- **Separate semantic structure from styling.** Preserve logical heading levels and accessible names. Set the visual emphasis by the element's role on the screen.
- **Balance visual weight.** Solid icons, heavy text, and thick dividers can dominate their neighbors. Adjust their contrast, stroke, or scale according to what should lead. Check important boundaries and indicators remain distinguishable.
- **Give actions a hierarchy.** Style primary, secondary, and lower-priority actions according to the user's task. Reserve conspicuous destructive styling for situations where users need to notice the consequence.

## Layout and spacing (pp. 55-86)

- **Find the right density.** Try a more generous layout when reading or selection feels cramped, then tighten it where comparison or scan speed matters. Evaluate dense data views separately from prose and forms.
- **Use a spacing and sizing scale.** Look for near-duplicates across paddings, gaps, controls, and icon sizes. Existing tokens should produce visibly distinct proportions. Recommend a shared change when the scale itself causes repeat problems.
- **Give content the width it needs.** Let articles and forms keep readable measures at wide viewports. Use the extra area for useful adjacent content where appropriate. A dense table can legitimately use the full width.
- **Size columns for their contents.** Give a sidebar or compact form field a suitable width and let flexible content take the remainder. Check the narrowest practical view with long labels and values before imposing a rigid column pattern.
- **Tune proportions per viewport.** Headings, padding, and controls need different adjustments as space changes. Check for awkward gaps, clipped content, and proportion changes instead of scaling the entire screen by the same factor.
- **Make groups visible through spacing.** Keep related pieces closer together than unrelated groups. A field label should visibly belong to its own input, and helper text should stay closer to its field than to the next label.

## Typography (pp. 87-117)

- **Use a deliberate type scale.** Find adjacent sizes that users cannot distinguish reliably. Pick roles for body, secondary text, headings, and data. A small, uneven set of clear steps is often more practical than deriving every size from a ratio.
- **Choose fonts for their work.** Inspect the actual weights, scripts, numerals, and small sizes the project uses. Consider whether a display face still works when pressed into a dense control or a long localized label.
- **Test reading measure.** For continuous prose, roughly 45-75 characters per line is a useful starting range. Check real text, narrow views, and zoom. Treat labels, tables, and short headlines according to their own reading patterns.
- **Align mixed-size text by baseline.** Where labels and values sit on the same line, compare baseline alignment with box centering. Use optical alignment when mixing text with icons or shapes.
- **Set line height by size and measure.** Long lines and smaller text can need more space between baselines. Large multi-line headings often need proportionally less. Check wrapped headings and body text instead of applying one multiplier everywhere.
- **Keep links recognizable in context.** Inline links in prose need a dependable cue, such as an underline. Dense navigation may already identify links through placement and structure. Check hover, focus, and default states.
- **Align for reading and comparison.** Start-align multi-line text in the reading direction and align comparable numeric values consistently, typically to the right in left-to-right data tables. Consider tabular figures when changing values jump visually.
- **Use tracking selectively.** A little spacing can improve small uppercase labels, and tighter tracking can help some large headings. Inspect the chosen typeface at the actual size and respect the needs of the script.

## Color and contrast (pp. 118-148)

- **Adjust color by perceptible dimensions.** Describe changes in hue, chroma or saturation, and lightness. Use the project's color format and tools to make those changes consistently. Verify the rendered result.
- **Separate color roles.** Map colors to surfaces, text, borders, brand actions, and semantic feedback. Check that the palette has usable light and dark roles where needed and that terms like warning and error remain distinct.
- **Choose and test shades together.** Establish suitable light and dark endpoints, then inspect intermediate roles side by side. Keep adjacent steps distinct enough to serve different jobs. Document successful pairings in the system when reusable.
- **Watch the ends of a ramp.** Inspect very light tints for washout and darker shades for muddy color. Adjust chroma and hue deliberately if a ramp changes character across its range.
- **Use tinted neutrals deliberately.** A slight warm or cool bias can connect surfaces to the product. Check adjacent backgrounds, borders, and text together so subtle tints do not obscure important separation.
- **Verify contrast on the real surface.** Measure text and essential indicators against their backgrounds in the relevant themes and states. Try changing the foreground or the surface before abandoning a workable brand color.
- **Give meaning a second channel.** Pair status or selection colors with text, icons, position, or another clear cue. Check the error state and selected state in particular. Preserve the underlying accessible state.

## Depth and layering (pp. 149-172)

- **Make lighting cues coherent.** If the interface uses depth, check that highlights and shadows suggest a consistent light direction. Raised and inset elements should read differently when the distinction matters.
- **Tie elevation to behavior.** A menu or dialog should read as being above its surroundings. Persistent panels may only need a boundary. Reuse a few elevation roles instead of giving every card a shadow.
- **Separate contact from ambient shadow.** If one large blur looks like a glow, compare a compact edge shadow and a softer surrounding shadow. Check how the treatment looks on bright and dark backgrounds.
- **Use contrast to establish planes.** Flat interfaces can distinguish layers with tonal changes or a restrained edge. Review whether the relevant surface reads in front and remains clear with the intended theme.
- **Use overlap selectively.** Overlap can express layering or connect related sections. Check narrow widths, clipping, target visibility, and focus before recommending it.

## Images and icons (pp. 173-190)

- **Choose images that do a job.** Review whether an image explains the product, establishes context, or supplies needed information. Compare relevance, framing, resolution, and visual cohesion before changing decorative imagery.
- **Check text across the full crop.** Inspect representative bright and dark images at multiple widths. If the background competes with text, compare a controlled crop, an overlay, or a solid text area.
- **Match assets to their display size.** Large illustrations may lose detail when reduced. Small icons can look coarse when enlarged. Use the right variant and check stroke weight and optical size alongside neighboring content.
- **Make uploaded media robust.** Check portrait, landscape, low-contrast, missing, and unusually bright assets. Verify aspect ratio, crop, fallback, and enough separation from the surrounding surface.

## Finishing touches (pp. 191-214)

- **Improve useful defaults.** Inspect lists, quotes, checkboxes, and other familiar elements that may still feel disconnected from the product. Adjust them where the result supports the hierarchy and preserves keyboard and semantic behavior.
- **Give accents a purpose.** A small colored edge can mark a meaningful state or support a deliberate focal point. Check what it communicates before replicating or removing it across every panel.
- **Keep backgrounds subordinate.** Use a restrained surface change, pattern, or image where it helps delimit a region or support the brief. Verify contrast and avoid adding competing emphasis behind content.
- **Review empty states with realistic causes.** Check first use, filtered results, and errors separately where the difference matters. Explain why the content is absent and offer the appropriate next step.
- **Question redundant borders.** Compare spacing, background contrast, alignment, and borders as ways to separate content. Preserve boundaries users need to locate controls or understand grouping.
- **Question inherited component shapes.** Use the content to decide whether, for example, related values belong in one table cell or options need short explanations. Preserve scanning, sorting, navigation, and accessible behavior where those features matter.

## Developing visual judgment (pp. 215-218)

- **Study a specific design decision.** When a reference works, identify the mechanism, such as closer label spacing or a more compact heading line height. Test that mechanism on your own content and compare it with the original screen.
- **Check the visible result of each hypothesis.** Change one meaningful variable at a time when the cause is unclear. If the change only alters taste, describe it as a preference. Keep visual techniques that support the intended hierarchy or product character.
