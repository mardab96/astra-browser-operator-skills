---
name: weekly-browser-readout-astra
description: Use when a week of browser-operator runs across this pack needs to be composed into one written readout, with a handful of the week's flagged screens re-opened to confirm the flag still holds before it goes in the readout. Boundary against its nearest sibling: this skill composes and spot-re-verifies findings already produced by the other eleven; it never opens a screen for the first time or invents a finding none of them raised.
---

# The Weekly Browser Readout

Read-only contract: `../references/read-only-contract.md`. Thresholds cited
here live in `../references/astra-thresholds.md`.

Eleven skills produce eleven separate findings across a week. This skill
composes them into one readout a client or a stakeholder will actually read,
and re-opens a handful of the week's flagged screens first, because a flag
raised on Monday can be fixed by Friday and a readout that repeats a stale
flag is a wrong answer with a confident tone.

## Use this skill when

- A week of runs across this pack's other skills needs turning into one
  readout rather than eleven separate outputs nobody reads end to end.
- A stakeholder asks "what did the browser checks find this week" and wants
  one answer, not a folder of screenshots.
- Several flags were raised earlier in the week and it is time to confirm
  which ones are still open before reporting them.
- A recurring weekly cadence needs a consistent readout shape so a reader can
  compare this week against last week without relearning the format each
  time.
- A flag from one skill needs stating alongside a related flag from another
  (a param-loss finding and a tag-presence finding on the same page) so a
  reader sees the connection instead of two disconnected rows.

## Required access

- The week's saved outputs from whichever of this pack's other skills ran:
  their evidence artifacts (URLs, timestamps, screenshots) and their stated
  verdicts. Without at least one other skill's output from the week, this
  skill has nothing to compose and says so rather than inventing a week's
  worth of findings from nothing.
- Browser access to re-open the specific screens behind any flag being
  carried into this readout, to spot-re-verify it. Without that access, a
  carried flag is reported as unconfirmed this week rather than re-stated as
  current.

## Browser workflow

1. Collect the week's outputs from every skill in this pack that ran, and
   list which of the other eleven did not run at all this week.
2. For each flagged finding carried forward, reopen the exact screen named in
   that finding's evidence row and capture a fresh screenshot and timestamp,
   confirming the flag still holds today.
3. Where a re-opened screen no longer shows the flagged condition, capture
   that as evidence too and mark the finding resolved rather than silently
   dropping it from the readout.
4. Where two findings from different skills point at the same page or the
   same campaign (a redirect-chain flag and a tag-presence flag on one
   landing page), state them together as one composed finding rather than two
   separate rows a reader has to connect themselves.
5. Rank the week's confirmed findings by what a human should look at first:
   an unresolved terminal-screen change awaiting a decision
   (`change-preview-without-submit-astra`'s output) ranks above a page-render
   defect, which ranks above a competitor-library observation.
6. Name, for each skill that did not run this week, what the readout
   therefore cannot state, rather than filling the gap with a guess drawn
   from a prior week's finding.
7. Write the readout in the fixed shape below, once per week, so week over
   week comparison does not require relearning a new format each time.

## Decision rules

- A carried-forward flag confirmed still present on re-check: reported as
  open, with this week's fresh evidence, not last week's.
- A carried-forward flag no longer present on re-check: reported as
  resolved, with the fresh evidence showing the resolved state, never
  dropped silently from the readout.
- A skill that did not run this week: named explicitly as not run, and the
  readout states which question it therefore cannot answer this week, rather
  than presenting a shorter table as if it were complete.
- Two findings from different skills sharing one page or one campaign:
  composed into one readout row citing both skills' evidence, since reporting
  them separately hides that they may share one root cause.
- A finding this skill did not itself re-verify (because browser access to
  that specific screen was unavailable this week): carried forward marked
  `unconfirmed_this_week` rather than restated as if freshly checked.

## Output format

One paragraph naming the week's single most important finding, then:

| Finding | Source skill(s) | Status this week | Evidence | Confidence |
|---|---|---|---|---|

Then `Skills not run this week` (a named list), `What this could not see`,
`Missing data`, `Approval gates`.

## Practical example

Illustrative made-up account data, not a real advertiser.

Input: a week for the fictional plant-subscription brand where four of the
pack's other skills ran: `landing-page-visual-qa-astra` flagged the mobile
Largest Contentful Paint on `/spring-box` at 3.4 seconds, at or above
`page.lcp_flag`; `click-to-session-gap-astra` flagged `gclid` lost to the
same page's legacy redirect shortener; `tracking-tag-presence-astra` and
`competitor-ad-library-sweep-astra` also ran with clean or informational
results.

Re-check: the mobile LCP flag is reopened and still reads 3.4 seconds, so it
carries forward as open. The redirect shortener flag is reopened and the
shortener has since been removed from the chain, so `gclid` now survives to
the landing page; that finding is reported resolved, with a fresh
screenshot of the two-hop chain replacing the earlier three-hop capture.

Composed finding: both the LCP flag and the (now resolved) redirect flag sit
on the same page, `/spring-box`, so the readout states them together as one
page's open items rather than as two disconnected rows.

Declined: `form-and-checkout-walk-astra`, `consent-banner-impact-astra`,
`conversion-settings-read-astra`, `disapproval-and-policy-read-astra`,
`campaign-settings-drift-read-astra`, and
`change-preview-without-submit-astra` did not run this week. The readout
names all six and states plainly that it cannot say anything about checkout
behaviour, consent-banner impact, conversion settings, policy status, or
settings drift this week, rather than presenting a four-row table as if it
were the whole picture.

## Guardrails

Read-only contract: `../references/read-only-contract.md`. This skill never
`submit`s a form, never `publish`es a change, and never makes an
`account change`; it reopens screens already named by another skill's
evidence and reads them again. It never opens a screen cold that no other
skill in the week already flagged, and never upgrades a finding's confidence
on aggregation. Nothing in this skill's workflow edits any account, page, or
tag setup it reviews.
