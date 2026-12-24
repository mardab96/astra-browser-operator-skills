---
name: landing-page-visual-qa-astra
description: Use when a landing page that is currently receiving paid clicks needs a visual pass across device widths, read from the browser's own responsive design mode and Performance panel rather than from a static screenshot someone already took. Boundary against its nearest sibling: this skill never opens an ad or checks a promise; ad-to-landing-page-match-astra is the promise check, this is the render check, and a page can pass this one while still failing that one.
---

# Landing Page Visual QA Pass

Read-only contract: `../references/read-only-contract.md`. Thresholds cited
here live in `../references/astra-thresholds.md`.

Paid traffic pays for every visitor whether the page renders correctly for
them or not. This skill reads a landing page the way an arriving visitor
actually sees it, at the widths that matter, rather than at whatever width
the last person to look at it happened to be using.

## Use this skill when

- A landing page is spending against paid traffic and has not had a visual
  pass since its last edit.
- A page was built or reviewed only on desktop and the account's traffic mix
  is materially mobile.
- Load time is suspected as a factor in a low conversion rate and nobody has
  read the actual Performance panel numbers.
- A recent CMS or theme change touched a page still carrying live ad spend.
- A client reports "the page looks broken" without saying on what device.

## Required access

- The live landing page URL, reachable without a login, or with whatever
  session (member area, gated page) the real paid traffic itself needs.
- The browser's own responsive design mode (device toolbar) to render the
  page at each width in `page.viewports`, and its Performance panel to read
  Largest Contentful Paint. Without the ability to switch rendered widths in
  the same browser session, this skill will not infer a mobile read from a
  desktop screenshot.

## Browser workflow

1. Open the landing page fresh (empty cache where the tooling allows it) at
   the first width in `page.viewports`. Capture the rendered page as
   evidence.
2. Read the Performance panel's Largest Contentful Paint figure for this
   load. Capture the number and the element it names as evidence.
3. Repeat the load and the capture at the second width in `page.viewports`.
   A page can differ enough between widths that one load does not represent
   both.
4. On each captured width, scroll from top to bottom once, noting any
   element that overlaps another, any text that clips or overflows its
   container, and any interactive element (button, form field) that is not
   reachable by tap or click at that width. Capture each as evidence.
5. Check the redirect chain the page itself was reached through, via the
   Network panel, against `page.redirect_hops_flag`. A slow chain compounds a
   slow render and is worth stating even though it is not this page's own
   markup.
6. Open the page's source or Elements panel for any broken image (a missing
   `src`, a visible alt-text box) and any obviously unstyled element (default
   browser font, unstyled button) that suggests a partial asset load.
7. Compare the two widths' findings directly: a defect present on one and
   absent on the other is reported as width-specific, not as a general page
   problem.

## Decision rules

- Largest Contentful Paint at or above `page.lcp_flag` on either width: flag
  that width as suspect for paid traffic, independent of any visual defect
  found.
- A redirect chain at or above `page.redirect_hops_flag` on the way to this
  page: flag as a delivery problem layered on top of, not instead of, whatever
  the render check finds.
- An overlapping, clipped, or unreachable element found on a given width:
  reported as a defect on that width. The same element rendering cleanly on
  the other width does not clear it; both are stated.
- No defect found at either captured width and both clear `page.lcp_flag`:
  clean pass, stated as such rather than left implied by an empty table.
- A page that fails to load at all on one width (timeout, error): `needs_data`
  for that width's render checks, but the Largest Contentful Paint failure
  itself is still a reportable finding.

## Output format

One line naming which width(s) the page failed on, if any, then:

| Width | LCP (s) | Redirect hops | Defect found | Evidence | Confidence |
|---|---|---|---|---|---|

Then `What this could not see`, `Missing data`, `Approval gates`.

## Practical example

Illustrative made-up account data, not a real advertiser.

Input: the same fictional plant-subscription page,
`https://example-plants.test/spring-box`, read fresh in both widths from
`page.viewports`.

Reading at the desktop width in `page.viewports`: Largest Contentful Paint
reads 1.9 seconds, under `page.lcp_flag`. No overlapping or clipped
elements found on a top-to-bottom scroll. Redirect chain to reach the page:
one hop, under `page.redirect_hops_flag`. Clean pass.

Reading at the mobile width in `page.viewports`: Largest Contentful Paint
reads 3.4 seconds, at or above `page.lcp_flag`, flagged. The hero image
identified as the LCP element is an unoptimised desktop-sized file served
unscaled to the mobile viewport. Below the hero, the email capture field's
tap target overlaps the page's sticky footer banner and is not reachable by
a normal tap without first dismissing the banner.

Declined: this reading does not state a conversion-rate impact for the mobile
tap-target defect. That would need this page's own session and conversion
counts, which are outside what a render check can read; the finding here is
the render, not the outcome, and is reported as `screenshot` evidence with
`high` confidence on what was directly observed, not as a modelled cost.

## Guardrails

Read-only contract: `../references/read-only-contract.md`. This skill never
`submit`s a form, never `publish`es a change, and never makes an
`account change`; it opens a public page and its own browser panels and
reads both. Where a width cannot be rendered or a panel will not report a
figure, the row is marked `needs_data` rather than estimated. Nothing in this
skill's workflow edits the page or the account behind it.
