---
name: campaign-settings-drift-read-astra
description: Use when a campaign's live settings, budget, bid strategy, targeting, networks, need to be compared against a prior known snapshot to catch a drift nobody remembers approving. Boundary against its nearest sibling: this skill compares a campaign's own settings screen across time; disapproval-and-policy-read-astra reads a policy flag on a specific ad or item, not a settings drift on the campaign shell around it.
---

# Campaign Settings Drift Read

Read-only contract: `../references/read-only-contract.md`. Thresholds cited
here live in `../references/astra-thresholds.md`.

A campaign's performance can change because the market changed, or because
someone changed a setting and never wrote it down. This skill reads the
current settings screen against the platform's own change history so the two
causes are not confused.

## Use this skill when

- A campaign's performance shifted and no creative, budget, or seasonal
  cause has been identified.
- Multiple people (an agency, an in-house team, a prior contractor) have had
  edit access to an account and nobody has a full record of what changed.
- A scheduled or automated rule is suspected of having changed a setting
  silently.
- An account is being audited or handed over and its current settings need
  confirming against what was last documented.
- A bid strategy or budget appears different from what a prior report or
  screenshot recorded.

## Required access

- The campaign's own settings screen (budget, bid strategy, targeting
  networks, locations, schedule) with at least viewer access.
- The platform's own change history panel (Google Ads' `Change history`, or
  the equivalent audit log on Meta or LinkedIn), which records who changed
  what and when. Without the change history panel, this skill will not
  assume a setting is unchanged since it cannot compare against a real
  record, and marks that comparison `needs_data`.

## Browser workflow

1. Open the campaign's settings screen and capture, as evidence, the current
   value of: daily or campaign budget, bid strategy and its target value,
   targeted networks, targeted locations, and ad schedule.
2. Open the platform's own change history panel, filtered to this campaign,
   and capture the list of changes over the period in question.
3. Match each currently observed setting against its most recent change
   history entry, noting the date, the changed-by identity where the
   platform records one, and the prior value where the panel states it.
4. Flag any setting that changed within the window under review but was not
   named in whatever briefing, report, or handover document prompted this
   read.
5. Where a change history entry is attributed to an automated source (a
   platform recommendation applied automatically, a scheduled rule, a
   script), capture that attribution distinctly from a human-attributed
   change, since the two carry different follow-up actions.
6. Cross-reference the campaign's budget and bid strategy changes against
   any known spend or performance shift in the same window, stating the
   dates of both side by side rather than asserting causation.
7. Where a prior snapshot (an earlier report, screenshot, or export) exists
   for comparison, read it alongside the current settings and name every
   difference, not only the ones that seem relevant.

## Decision rules

- A setting changed inside the review window with no matching entry in
  whatever document prompted the read: flagged as an unremarked drift,
  reported by name and date.
- A change attributed to an automated source: flagged separately from a
  human change, since the follow-up is confirming whether the automation
  should be trusted going forward, not asking a person why they made an edit
  they may not have made.
- A performance shift and a settings change fall in the same window: report
  both dates side by side as a candidate explanation, never as a confirmed
  cause, since the change history panel records that a change happened, not
  that it caused anything.
- No change history entry exists for a setting the current screen shows as
  different from a prior snapshot: `needs_data`, and the discrepancy is
  reported without an attributed cause.
- Every currently observed setting matches its named entry in whatever
  document prompted the read, with no unremarked changes in the window:
  clean pass, stated as such.

## Output format

One line naming whether any unremarked drift was found, then:

| Setting | Current value | Last changed | Changed by | Matches briefing | Evidence | Confidence |
|---|---|---|---|---|---|---|

Then `What this could not see`, `Missing data`, `Approval gates`.

## Practical example

Illustrative made-up account data, not a real advertiser.

Input: the fictional plant-subscription brand's Google Ads campaign, current
settings read against its own `Change history` panel for the last 60 days.

Reading: the campaign's bid strategy currently reads "Maximize conversions"
with a target cost-per-acquisition field set. The change history panel shows
this was changed 19 days ago from "Manual CPC," attributed to an automated
platform recommendation applied without an explicit approval step visible in
the log. No handover document or report mentioned this change.

Flagged: an unremarked, automation-attributed bid strategy change 19 days
before this read, which the current investigation's own performance
timeline should be checked against before attributing a spend shift to
anything else.

Declined: this reading does not conclude the bid strategy change caused the
performance shift under investigation. The two dates are reported side by
side, as the workflow states, and confirming causation would need a
before-and-after performance read this skill does not perform; that
question routes to `weekly-browser-readout-astra`'s composed view once this
finding and a performance readout both exist. This row still clears
`evidence.min_artifacts`: the settings screenshot, the change history entry,
and the read's own timestamp.

## Guardrails

Read-only contract: `../references/read-only-contract.md`. This skill never
`submit`s a form, never `publish`es a change, and never makes an
`account change`; it opens the campaign's settings screen and its own change
history and reads both. A setting whose history cannot be confirmed is
marked `needs_data` rather than assumed stable. Nothing in this skill's
workflow edits the budget, the bid strategy, the targeting, or any other
campaign setting it reads.
