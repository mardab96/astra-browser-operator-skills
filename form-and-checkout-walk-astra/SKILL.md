---
name: form-and-checkout-walk-astra
description: Use when a lead form or a checkout flow on a paid landing page needs to be walked field by field up to, but never through, the final submit or place-order click. Boundary against its nearest sibling: landing-page-visual-qa-astra reads layout and load speed above the fold; this skill reads the transactional flow underneath it, field validation, error states and the screen immediately before the irreversible click.
---

# Form And Checkout Walk

Read-only contract: `../references/read-only-contract.md`. Thresholds cited
here live in `../references/astra-thresholds.md`.

A page can look correct and still lose every visitor at the form. This skill
walks the transactional path a paid click is meant to complete, field by
field, and stops one screen short of completing it for real.

## Use this skill when

- A lead form or checkout is suspected of losing people between the landing
  page and a completed conversion.
- A form was recently edited (new field added, validation changed, a
  provider swapped) and nobody has walked it since.
- A checkout flow needs a pre-launch check before spend starts pointing at
  it.
- A client reports "people say the form doesn't work" with no more detail
  than that.
- A page's conversion count has fallen and the drop needs to be separated
  from a broken form versus a traffic or offer problem elsewhere.

## Required access

- The live form or checkout page, reachable the way real traffic reaches it
  (no dev-only bypass URL that skips steps a real visitor takes).
- Test data that will not create a real record: a disposable email address, a
  card number from the payment provider's own published test-card range where
  the checkout is in a sandbox or test mode, never a live card. Without a
  safe way to reach the confirmation screen without completing a real
  transaction, this skill stops at the last screen it can safely reach and
  says so, rather than guessing what a further screen would show.

## Browser workflow

1. Open the form or checkout at the top of its flow, at the first width in
   `page.viewports`. Capture the initial state as evidence.
2. Enter each field in order, capturing any inline validation message that
   appears, whether it appears before or only after moving to the next
   field, and whether the message is specific (names the actual problem) or
   generic ("invalid input").
3. Deliberately enter one invalid value per field type present (a malformed
   email, a card number failing the provider's own test-mode Luhn check, a
   required field left blank) and capture the resulting error state as
   evidence, one capture per field.
4. Repeat steps 1 to 3 at the second width in `page.viewports`. A field that
   validates cleanly on desktop can be unreachable or mis-sized on mobile.
5. Advance through every step of a multi-step flow using only valid test
   data, capturing each intermediate screen, until the LAST screen before the
   final `submit` or `place order` control.
6. On that terminal screen, apply the read-only contract: capture the
   screenshot, name the exact control left untouched, and state what
   activating it would do. Do not click it.
7. Check the terminal screen's stated total, terms, or summary against what
   the ad or landing page promised (price, plan, quantity), since a checkout
   summary that silently changed the offer is a finding independent of
   whether the form itself works.

## Decision rules

- A required field with no validation message on an empty or malformed entry
  at either width: flag as a silent failure, the most damaging class of
  defect because a visitor sees no reason their attempt did not work.
- A validation message that appears but is generic rather than naming the
  actual problem: flag as a lesser defect, since it at least tells the
  visitor something failed.
- A field or control reachable on one width in `page.viewports` and not the
  other (off-screen, overlapped, no visible focus state): flag as
  width-specific, naming the width.
- The terminal screen's summary differs from the offer stated on the ad or
  landing page in price, plan, or quantity: flag as a mismatch, independent
  of the form's technical function.
- The flow cannot be walked to its terminal screen without completing a real
  transaction (no test mode available): `needs_data` from that step forward,
  and the walk stops there rather than guessing the remainder.

## Output format

One line naming the first step that fails, if any, then:

| Step | Field or control | Width | Validation behaviour | Evidence | Confidence |
|---|---|---|---|---|---|

Then the terminal-screen row (URL, timestamp, control name, `STOPPED`), then
`What this could not see`, `Missing data`, `Approval gates`.

## Practical example

Illustrative made-up account data, not a real advertiser.

Input: the fictional plant-subscription brand's checkout, reached from
`https://example-plants.test/spring-box`, walked in the provider's own test
mode.

At the desktop width in `page.viewports`: the email field accepts a
malformed address (`test@`) with no inline message, and only rejects it on
the terminal screen with a generic "Please check your information," which
does not name the field. Flagged as a silent failure at the field level,
surfaced too late and too vaguely to help a real visitor fix it.

At the mobile width in `page.viewports`: the same field behaves
identically, plus the card-number field's error message renders behind the
on-screen keyboard and is not visible without dismissing the keyboard
first, a width-specific defect on top of the shared one.

Declined: the walk stops at the order-review screen, one step before the
`Place order` control, where the summary reads a $28.00 total matching the
ad's half-price offer, because the test-mode instructions available for
this walk cover card entry but not a full test purchase against this
account's own payment settings, which is an `account change`-adjacent step
this skill will not cross. That screen is captured with the control named
and left untouched, `STOPPED`, rather than continued past it to see the
confirmation page.

## Guardrails

Read-only contract: `../references/read-only-contract.md`. This skill never
`submit`s a form for real, never `publish`es a change, and never makes an
`account change`; it enters test data up to the terminal screen and stops.
Every field-level finding not directly captured is marked `needs_data`
instead of assumed from a similar-looking field elsewhere. Nothing in this
skill's workflow completes a real transaction or edits the form's own
configuration.
