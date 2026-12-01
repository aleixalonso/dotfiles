# Usability review

These checks translate [Jakob Nielsen's ten usability heuristics](https://www.nngroup.com/articles/ten-usability-heuristics/) into review actions. Use the user's goal and the cost of failure to decide which checks matter. Record what you saw and where. Treat predictions about real users as hypotheses.

## 1. Make system status visible

- Follow an action through pending, success, and failure. Check that the first response is timely, the result matches the actual operation, and the user can tell what to do next. Verify long-running actions and stale data where they matter.
- Find feedback where attention already is. An inline "Saving..." label may work better than a brief notification across the viewport. When status changes without moving focus, check how the change is announced to assistive technology where available.

## 2. Match the user's world

- Read action labels, field names, and step order from the audience's perspective. Compare with the product's own terms, documentation, and domain conventions. Flag jargon when it hides the decision a user must make.
- Check that units, dates, and ordering fit the task and locale. For example, an invoice table should make it easy to tell whether a date is when an invoice was issued or when payment is due.

## 3. Give users a way out

- Try Cancel and Back midway through multi-step or modal flows. See whether the previous context, focus, and useful input survive. Check how users leave an unwanted operation or reverse it where reversal is feasible.
- Match the protection to the cost. An undo action can make a reversible archive quick. A permanent deletion calls for a clear account of what will be removed before the user commits.

## 4. Follow conventions consistently

- Compare the same action across routes and states. Look for inconsistent names, placement, feedback, and keyboard behavior. Check familiar patterns such as back navigation and dialog dismissal against the platform.
- Keep intentional differences when they signal different consequences. If two actions use the same label, verify that they really do the same thing. Trace repeated inconsistencies to their shared components when possible.

## 5. Prevent costly errors

- Try plausible slips such as double submission, a missing prerequisite, and selecting the wrong item. Check defaults, validation, and confirmation at the points where users can still avoid the consequence.
- Prioritize errors by reversibility and cost. A helpful default may be enough for a low-cost choice. For a bulk action, make the selection and scope clear before execution.

## 6. Put information where it is needed

- Notice when a task asks users to recall a code, setting, or choice from another screen. Check that current selections, field constraints, units, and available actions are visible or easy to retrieve.
- Test how someone returns to a partially finished flow. A summary of earlier choices or examples beside a field can prevent needless backtracking.

## 7. Make repeated work efficient

- Walk a common task once and then repeat it. Look for needless re-entry, repeated navigation, or a long series of individual actions. Evaluate saved defaults, bulk controls, or shortcuts when the frequency justifies them.
- Keep the basic path discoverable for first-time users. An accelerator helps when the ordinary action is still easy to find and complete.

## 8. Give relevant information priority

- Compare what attracts attention with what the user needs to decide. Look for repeated summaries, prominent secondary actions, and decoration that makes important information harder to find.
- Retain useful detail and recognizable conventions. For example, preserve a meaningful status label when simplifying the row around it. Cite the missing or competing information when reporting clutter.

## 9. Help users recover from errors

- Trigger a plausible input or service failure in a safe environment. Check whether the user can tell what failed, where it failed, and how to continue. Confirm that valid input survives where possible.
- Inspect message placement and focus as well as wording. For a field error, check that the message identifies the field and the correction. For a service failure, check whether retrying preserves work and avoids duplicating the action.

## 10. Put help within reach

- Identify points where a short explanation, example, or link would let the user continue. Check that help is discoverable in context and that its instructions match the current screen.
- Prefer help tied to the task. For example, explain an unusual field format beside the field and link to longer documentation when the requirements need it.
