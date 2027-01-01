# Does this look machine-made?

A review question people actually ask ("does this read as AI slop?") is answerable
with evidence. It is not about gradients or a specific typeface; it is about
whether the surface shows decisions. These are the recurring tells, what they cost
the reader, and what replaces them.

## Tells, and the fix

**The copy praises the thing instead of serving the reader.** A hero that says the
content is gathered "in a clear and accessible space" describes the website; a
neighbour reading it learns nothing. Replace with what the reader gets (what is
here, who writes it, how often it changes). Self-description is the single most
reliable signal of generated copy, and the cheapest to fix.

**The layout does not fit its own content.** Three equal cards in a grid sized for
six, titles wrapping to three lines inside a 220px column, a full-width canvas
with everything bunched into the left third. This is what a template looks like
once real copy lands in it. Fix: let the content decide the column count and the
measure, and either fill the width or constrain the page to what it needs — an
intentionally narrow column reads as an editorial choice, a wide page with a
narrow smear does not.

**Imagery that does no work.** Two shapes: a generated illustration whose `alt`
describes the illustration ("abstract data visualization showing a dense web of
red connections representing code dependency debt"), and real artwork forced into a
stock aspect ratio until its own text is cut off. In a report, drop the
illustration and give the space to the data. For photos and posters, choose
contain-with-a-tinted-pad or a taller ratio, and never crop the part that carries
meaning.

**False precision.** Four decimals on a score the reader cannot act on, or a range
of raw index values quoted inside an executive summary. Round to the precision of
the decision, and move the formula behind a "how is this calculated" disclosure.
The tell is not the decimal itself; it is that nobody decided what the number is
for.

**Locale drift inside one screen.** A translated date ("1 dic, 17:24") in an
English interface, or a thousands separator from the author's language ("18.323")
beside one from the data's ("704"). Pick the audience's locale, format every date
and number through the same formatter, and check them side by side on one screen.

**The dashboard recipe with no decisions.** Three KPI cards, a hairline progress
bar, small-caps labels, muted greys, and values reported without a direction of
good ("Structural Integrity: Low" three times, where Low could be good for one
metric and bad for another). Deciding what is good/bad per metric, and encoding it
once as colour plus text, is the work the recipe skips.

**Two palettes in one product.** A brand accent in the header and a different
pale tint on empty states and callouts, because each block was styled on its own.
Trace the tint back to one token.

**Sections that are only anchors.** A sidebar of seven destinations that all scroll
one page, each section padded like a page. Fine for a report someone reads once;
misleading as navigation. Say which one it is.

## Distinguish the two diagnoses

- **Templated:** the structure is competent and anonymous (a centred eyebrow,
  headline, grey subtitle; a card grid; system sans everywhere) but the content
  fits it. The fix is a visual decision — measure, one accent, a type scale with
  real contrast, imagery that carries meaning.
- **Machine-made:** the surface contradicts itself or its content — self-praising
  copy, cramped grid in a half-empty page, decorative generated art, false
  precision, mixed locales. The fix is editorial: delete, decide, format.

Say which one it is. "This is a template" and "this was generated" lead to
different work, and the user usually suspects the second while the real problem is
the first.

## Reporting it

One line per tell, with the element and the screen it appears on, then the fix. A
list of adjectives ("generic", "lifeless") cannot be acted on and invites an
argument about taste. A screenshot plus "these three cards are 220px wide in a
1200px container, so every title wraps to three lines" settles it.
