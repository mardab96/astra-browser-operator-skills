---
name: ad-to-landing-page-match-astra
description: Use when a specific ad's live preview and its Final URL destination need to be checked against each other for the same promise, read straight from the ad platform's own preview panel and the rendered page, not from a screenshot pasted in after the fact. Boundary against its nearest sibling: this skill checks whether the PROMISE survived the click; landing-page-visual-qa-astra checks whether the PAGE itself renders correctly regardless of which ad sent the visitor, and does not open an ad preview at all.
---

# Ad To Landing Page Match Walk

Read-only contract: `../references/read-only-contract.md`. Thresholds cited
here live in `../references/astra-thresholds.md`.

A reader who clicks an ad is confirming a promise they already read, not
discovering one. This skill checks that the promise is still visible on the
page the click actually lands on, read from both screens live rather than
from a memory of what the ad said.

## Use this skill when

- An ad is spending and its landing page is live, and the question is whether
  the two still say the same thing.
- A campaign was recently edited and the ad's copy changed without anyone
  confirming the destination page changed with it.
- A client or a reviewer asks "does this ad actually match the page" and
  nobody has opened both side by side this week.
- A page redesign shipped and nobody re-checked it against the ads already
  pointing at it.
- A new ad is about to go live and the destination needs a pre-flight check
  before spend starts.

## Required access

- The ad platform's Ads Manager (Google Ads, Meta Ads Manager, or LinkedIn
  Campaign Manager) open in a logged-in session with at least viewer access
  to the ad in question, to open its live preview panel.
- The `Final URL` column (Google Ads) or the destination field on the ad
  itself (Meta, LinkedIn), read directly rather than typed from memory.
  Without a logged-in session with at least viewer access, this skill cannot
  open the ad's own preview panel and will not guess the ad's copy from a
  screenshot supplied without a URL.

## Browser workflow

1. Open the ad in the platform's own preview panel (Ads Manager ad preview,
   Meta Ads Manager creative preview, or LinkedIn's ad preview pane). Capture
   the headline, the primary text, and the specific offer stated, as
   evidence.
2. Read the `Final URL` column or destination field on the same ad. Capture
   it as evidence; this is the address that gets opened next, not a URL typed
   from memory of the campaign.
3. Open that URL in a fresh tab and let it settle. Capture the rendered page
   at each width in `page.viewports`, as evidence.
4. On each captured width, read the page's visible content down to the first
   scroll boundary and check it against `match.above_fold_rule`: does the
   ad's headline claim and its specific offer both appear without scrolling.
5. Where the claim or the offer is missing above the fold on either width,
   scroll and note the first point in the page where it does appear, or note
   that it never appears at all. Capture that scroll position as evidence.
6. Check the destination against the ad's call to action: does the page offer
   the same next step (a form, a specific product, a specific plan) the ad
   promised, not a generic homepage.
7. State the verdict per width, since a page can pass on desktop and fail on
   mobile or the reverse.

## Decision rules

- Both the headline claim and the offer appear above the fold on every width
  in `page.viewports`: full match.
- One of the two is present and the other is missing or only visible after
  the first scroll boundary: partial match, reported as a finding, not waved
  through (`match.above_fold_rule`).
- Neither appears above the fold on a given width: no match on that width,
  regardless of what the other width shows.
- The page's call to action leads somewhere other than what the ad promised
  (a homepage instead of the named product, a different plan than the one
  named): reported as a mismatch even where the headline claim technically
  appears.
- A destination that fails to load, redirects to an unrelated page, or shows
  an error: `needs_data`, and the ad's `Final URL` itself becomes the finding,
  not the copy match.

## Output format

One line naming the verdict per width, then:

| Width | Ad claim | Ad offer | Claim above fold | Offer above fold | CTA/next-step match | Verdict | Evidence | Confidence |
|---|---|---|---|---|---|---|---|---|

Then `What this could not see`, `Missing data`, `Approval gates`.

## Practical example

Illustrative made-up account data, not a real advertiser. The full worked pair
for this skill lives in `../examples/ad-to-landing-match-input.md` and
`../examples/ad-to-landing-match-output.md`; read them together with the walk
below rather than reconstructing the report shape from memory.

Input: a Google Ads responsive search ad for a fictional plant-subscription
brand. The preview headline reads "First Box Half Price," primary text says
"Plant subscription delivered monthly," CTA says "Shop spring box," and the
`Final URL` is `https://example-plants.test/spring-box`.
Reading at the desktop width in `page.viewports`: the opened page's first
heading reads "Spring Box, Delivered Monthly," with the half-price offer
stated in the first paragraph below it, both above the fold. Full match on
desktop.

Reading at the mobile width in `page.viewports`: the same heading is present,
but the hero image above it renders at 812 px tall on this viewport, pushing
the half-price offer below the first screen. It only appears after one scroll.
Partial match on mobile under `match.above_fold_rule`: the supplied ad claim
and monthly-subscription context are present unscrolled; the half-price offer
is not. The CTA leads to the named spring-box page, so its next step matches.

Declined: this reading does not conclude the ad is losing conversions because
of the mobile gap. That would need the ad's own click-to-session and
conversion numbers, which this skill does not read; `click-to-session-gap-astra`
and `conversion-settings-read-astra` are the skills for that half of the
question. What this skill states is the match itself: full on desktop,
partial on mobile, offer missing above the fold.

## Guardrails

Read-only contract: `../references/read-only-contract.md`. This skill never
`submit`s a form, never `publish`es a change, and never makes an
`account change`; it opens an ad preview and a landing page and reads both.
Where a screen needed for the read is unreachable (no viewer access, a
logged-out session), the row is marked `needs_data` rather than assumed.
Nothing in this skill's workflow edits the ad, the landing page, or the
account.
