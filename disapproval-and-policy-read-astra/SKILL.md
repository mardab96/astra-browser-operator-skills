---
name: disapproval-and-policy-read-astra
description: Use when an ad, a product feed item or an account shows a disapproval or a policy flag and the exact reason, scope and appeal path need to be read off the platform's own policy screen before anyone drafts an appeal. Boundary against its nearest sibling: this skill stops at the read of the policy screen and the unopened appeal button; it never opens change-preview-without-submit-astra's territory of a pending edit already staged for publish.
---

# Disapproval And Policy Screen Read

Read-only contract: `../references/read-only-contract.md`. Thresholds cited
here live in `../references/astra-thresholds.md`.

A disapproval banner's headline reason is often shorter than the actual
policy behind it. This skill reads the platform's own policy detail screen
in full before anyone drafts an appeal against a guess at what the flag
means.

## Use this skill when

- An ad, a product, or an account shows a disapproval or limited-status flag
  and the next step is deciding whether to appeal or to edit.
- Merchant Center's `Diagnostics` screen lists an issue and the scope
  (one item, one feed, the whole account) is unclear from the summary count
  alone.
- An appeal was filed once already and denied, and the exact reason for the
  denial needs reading before a second attempt.
- Several ads show the same disapproval reason and it is unclear whether they
  share one root cause or several unrelated ones.
- A policy flag is blocking spend and a stakeholder needs the exact wording
  to decide what to do next.

## Required access

- The platform's own policy detail screen for the flagged item: the ad's
  status column expanded to its policy detail panel (Google Ads, Meta), or
  the `Diagnostics` screen in Merchant Center for a feed issue. Viewer access
  is enough to read the reason and scope; without it, this skill will not
  restate a disapproval's headline label as if it were the full policy
  reason, since the two are frequently not the same sentence.

## Browser workflow

1. Open the flagged item's status indicator and expand it to the platform's
   own policy detail panel, not just the summary label shown in a list view.
   Capture the full reason text as evidence.
2. Capture the scope the panel states: one ad, one product, one feed, or the
   account as a whole, since a summary count elsewhere can misrepresent scope
   in either direction.
3. In Merchant Center, open the `Diagnostics` screen and capture the issue's
   own detail view, including any example items the platform lists and any
   affected-item count.
4. Read whether the platform's own detail screen names a specific correction
   (a missing disclosure, a broken landing page, a restricted product
   category) versus a generic policy-area label with no specific pointer.
5. Locate the appeal or request-review control, capture a screenshot of it,
   and apply the read-only contract: name the control, state what activating
   it would do, and stop there without submitting.
6. Where the item was previously appealed, open the appeal's own history or
   status screen and capture the platform's stated reason for the outcome.
7. Cross-check the flagged reason against the category list any platform
   policy page names as requiring special handling (health, finance,
   employment, housing, and similar), since those categories route to the
   platform's own policy page rather than to a verdict from this skill.

## Decision rules

- The policy detail screen names a specific, correctable issue (a missing
  disclosure, a broken URL): report the correction named, and note that this
  skill states what the platform said, not a compliance opinion of its own.
- The policy detail screen gives only a generic policy-area label with no
  specific pointer: report as unspecific, and note that an appeal without a
  more specific understanding is likely to repeat the same denial.
- The flagged category falls under a platform-documented restricted category
  (health, finance, credit, employment, housing, and similar): route to the
  platform's own policy page; this skill issues no compliance verdict of its
  own.
- A prior appeal was denied for a stated reason and the current issue
  restates the same unresolved cause: flagged, since submitting an
  unchanged appeal a second time is unlikely to produce a different
  outcome.
- The scope stated on the detail screen (one item) contradicts a broader
  scope implied elsewhere (a list view showing many items): report both and
  flag the contradiction, since acting on the wrong scope wastes the appeal
  attempt.

## Output format

One line naming the flagged reason and its scope, then:

| Item | Flag reason (verbatim) | Scope | Specific correction named | Evidence | Confidence |
|---|---|---|---|---|---|

Then the untouched appeal control's row (URL, timestamp, control name,
`STOPPED`), then `What this could not see`, `Missing data`,
`Approval gates`.

## Practical example

Illustrative made-up account data, not a real advertiser.

Input: a fictional plant-subscription brand's Merchant Center account showing
a `Diagnostics` entry for 12 disapproved product items.

Reading: the `Diagnostics` detail view names the issue as "Missing return
policy information" and lists all 12 affected items, each linking to the
same missing page on the merchant's own site rather than 12 unrelated
causes. Scope confirmed as feed-wide (one missing page affecting every
listed item), not 12 separate defects.

Declined: this reading does not draft the appeal or confirm the missing page
has since been added, since confirming that requires re-reading the
merchant's own site after a fix is made, which is outside this read. The
appeal or resubmit control is captured and named, left untouched, `STOPPED`,
and handed to a human to act on once the underlying page exists. The row
clears `evidence.min_artifacts`: the `Diagnostics` screenshot, the URL, and
the read's own timestamp.

## Guardrails

Read-only contract: `../references/read-only-contract.md`. This skill never
`submit`s an appeal, never `publish`es a change, and never makes an
`account change`; it opens a policy detail screen and reads it. Where the
platform's screen does not state a specific cause, that absence is reported
as `needs_data` rather than filled in with a guess. Nothing in this skill's
workflow edits the flagged item, files an appeal, or changes account status.
