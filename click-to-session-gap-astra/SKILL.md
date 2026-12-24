---
name: click-to-session-gap-astra
description: Use when clicks are recorded on the ad platform but a lower share of matching sessions shows up in analytics, and the gap needs to be walked hop by hop through the browser's own Network panel rather than assumed from two exported totals. Boundary against its nearest sibling: this skill reads the redirect path and the surviving query parameters; tracking-tag-presence-astra reads which tags fired on the page that path ends at, a different screen and a different question.
---

# Click To Session Gap Walk

Read-only contract: `../references/read-only-contract.md`. Thresholds cited
here live in `../references/astra-thresholds.md`.

A click count and a session count disagreeing is usually blamed on the
creative. Most of the time the click never survived its own redirect chain,
and the only way to see that is to walk the chain live rather than compare
two totals from two exports that never touch the same click.

## Use this skill when

- The ad platform's click count and analytics' session count for the same
  campaign disagree by more than normal noise.
- A redirect, a shortener, or a wrapper was recently added to a campaign's
  click path.
- A new landing page went live and nobody has confirmed its tracking
  parameters survive the trip from ad to page.
- A previously exported click-to-session gap has already been identified by
  a separate spend-export review and needs a live cause, not another export.
- A campaign migrated between platforms or domains and the click path may now
  route through an old redirect nobody retired.

## Required access

- The ad platform's own click-tracking URL for the ad in question (not the
  bare `Final URL`, the actual link the ad serves, copyable from the ad's
  preview or share option).
- The browser's Network panel, opened before the click is followed, to
  capture the full redirect chain and the address bar's final state.
  Without the actual click-tracking URL, this skill cannot walk the real
  path and will not substitute the `Final URL` for it, since the two can
  differ by exactly the hops this skill exists to find.

## Browser workflow

1. Open the Network panel and enable "preserve log" before navigating, so a
   redirect does not clear the earlier requests from view.
2. Open the ad's own click-tracking URL, captured as evidence, and let it
   run to the page that finally renders.
3. Read the Network panel's request list in order and capture the full
   chain of redirect responses (status codes in the 300s) as evidence,
   counting the hops against `page.redirect_hops_flag`.
4. Capture the query string of the ORIGINAL click-tracking URL and the query
   string of the FINAL landing URL shown in the address bar, as two separate
   pieces of evidence.
5. Run `../scripts/query_param_loss.py` against those two URLs and capture
   its output as evidence, reading the result against
   `tracking.param_loss_flag`.
6. Where a parameter was lost, identify the hop in the chain where it
   disappeared by re-reading each intermediate request's own query string,
   rather than only comparing the first and last.
7. Repeat the walk once more from a fresh session (cleared cookies) to
   confirm the finding is not specific to one browser state.

## Decision rules

- Redirect hops at or above `page.redirect_hops_flag`: flag the chain length
  itself as a delivery problem, independent of whether a parameter was lost.
- `query_param_loss.py` reports one or more lost keys: flag under
  `tracking.param_loss_flag`, name the exact keys, and name the hop where
  each disappeared, since "somewhere in the chain" is not an actionable
  finding.
- No parameter lost and the chain is under `page.redirect_hops_flag`: clean
  pass, and any remaining click-to-session gap is not explained by this
  skill's read; route to `tracking-tag-presence-astra` or
  `conversion-settings-read-astra` for the tag and settings side of the
  question.
- The finding does not reproduce on the second, fresh-session walk: report
  both results and flag the inconsistency itself, since an intermittent loss
  is a different defect (a flaky redirect, a caching layer) from a
  consistent one.
- The click-tracking URL cannot be opened at all (dead link, platform error):
  `needs_data`, and that failure is itself the finding, reported ahead of any
  parameter analysis.

## Output format

One line naming whether the chain is clean, then:

| Hop | URL (query only) | Status | Parameter lost here | Evidence | Confidence |
|---|---|---|---|---|---|

Then `What this could not see`, `Missing data`, `Approval gates`.

## Practical example

Illustrative made-up account data, not a real advertiser. The full worked pair
for this skill lives in `../examples/click-path-input.md` and
`../examples/click-path-output.md`, with the raw capture they were computed
from in `../examples/click-path-capture.json`; the self-test asserts every
transcript line in that output against what the scripts actually print.

Input: a fictional plant-subscription brand's Google Ads click-tracking URL
carrying `gclid` and `utm_campaign`, walked with the Network panel's
"preserve log" enabled.

Reading: the chain runs three hops before rendering
`https://example-plants.test/spring-box` (a platform redirect, a legacy
`link.example-plants.test` shortener still live from a 2025 campaign, then
the final page), at `page.redirect_hops_flag`, flagged as a delivery
problem on its own. `query_param_loss.py` against the original
click-tracking URL and the final address bar URL reports `gclid` lost;
`utm_campaign` survives. Re-reading the middle hop's own query string shows
the shortener strips any parameter it does not recognise by name, which is
where `gclid` disappears.

Declined: this reading does not conclude the click-session gap is fully
explained by this loss alone. `gclid` loss breaks Google's own click-based
attribution but does not by itself explain a session-counting tool that uses
a different identifier; that half of the question is `needs_data` here and
belongs to `tracking-tag-presence-astra`, which reads whether the analytics
tag fired at all on this page.

## Guardrails

Read-only contract: `../references/read-only-contract.md`. This skill never
`submit`s a form, never `publish`es a change, and never makes an
`account change`; it opens a click URL and reads the Network panel. A hop or
parameter not directly captured is marked `needs_data` rather than inferred
from the two endpoints alone. Nothing in this skill's workflow edits the
redirect chain, the tracking parameters, or the account.
