---
name: consent-banner-impact-astra
description: Use when the consent banner on a live page needs to be clicked through, in a disposable session, to compare which tags fire before a consent decision against which fire after it. Boundary against its nearest sibling: this is the one skill in the pack that interacts with a page control beyond reading, and only that one control; tracking-tag-presence-astra reads a single tag inventory and never touches the banner itself.
---

# Consent Banner Impact Walk

Read-only contract: `../references/read-only-contract.md`. Thresholds cited
here live in `../references/astra-thresholds.md`.

A consent banner's own copy says what it will do. This skill checks what it
actually does, by clicking its own choices in a disposable browser session
and comparing the tag activity before and after each one.

## Use this skill when

- A consent management platform was recently installed or reconfigured and
  its actual effect on tag firing has not been confirmed.
- `tracking-tag-presence-astra` flagged a tag firing before any banner
  rendered and the finding needs a controlled before-and-after comparison to
  confirm.
- A privacy or legal review asks whether tags genuinely wait for consent, not
  whether the banner's settings screen claims they do.
- A banner's "Reject" path is suspected of behaving like "Accept" under the
  hood.
- A new region-specific banner variant went live and needs its own
  before-and-after read, since a banner behaving correctly in one region's
  variant says nothing about another's.

## Required access

- The live page, opened in a disposable browser profile or a fresh
  incognito/private window with cleared cookies, so the banner renders as it
  would for a first-time visitor and any consent choice made can be
  discarded afterward without affecting a real user's stored preference.
- The browser's Network panel, recording from before the page loads.
  Without a disposable session, this skill will not click the banner in a
  browser profile carrying real stored preferences, since doing so could
  overwrite a state this pack has no way to restore.

## Browser workflow

1. In a disposable session, open the Network panel with "preserve log"
   enabled, then load the page fresh and capture every request up to the
   point the banner renders, with timestamps, as evidence.
2. Capture the timestamp of the banner's render and the exact wording of
   each choice it offers (its labelled controls), as evidence.
3. Click the banner's reject or decline-all choice. This is the one
   click beyond reading this pack's read-only contract permits, and it is
   permitted only here. Capture the timestamp of that decision.
4. Save the full request list from this run (URL and time for each request)
   as a capture file and run `../scripts/tags_before_consent.py` against it,
   using the reject timestamp as the consent decision time. Capture the
   script's output as evidence.
5. Discard the session (clear cookies or close the disposable profile) and
   repeat steps 1 to 4 from a fresh state, this time clicking the banner's
   accept-all choice instead.
6. Compare the two runs' `tags_before_consent.py` output directly: the count
   before the decision timestamp should be identical in both, since nothing
   before the click can depend on which choice was later made; a difference
   between the two runs at that stage is itself a finding.
7. Compare tag activity in the thirty seconds AFTER each decision: the reject
   run should show materially fewer non-essential tags firing than the
   accept run. Capture both post-decision windows as evidence.

## Decision rules

- Any tag firing before the consent decision timestamp in either run: flagged
  under `tracking.tags_before_consent`, regardless of which choice was later
  made, since a tag that already fired is not undone by a later rejection.
- The reject run's post-decision window shows the same non-essential tags
  firing as the accept run's post-decision window: flagged as the banner not
  functionally changing tag behaviour on reject, whatever its labelled
  copy claims.
- The pre-decision counts differ between the two runs: flagged as an
  inconsistency in its own right, since the page state before either click
  should not depend on a choice not yet made.
- Both runs show zero tags before the decision timestamp and a materially
  smaller tag list in the reject run's post-decision window than the
  accept run's: clean pass.
- The banner does not render at all in a disposable session (already
  suppressed by a prior policy, a region mismatch): `needs_data`, and that
  absence is itself reported rather than treated as an automatic pass.

## Output format

One line naming whether reject and accept behave differently, then:

| Run | Tags before decision | Tags in 30s after decision | Evidence | Confidence |
|---|---|---|---|---|

Then `What this could not see`, `Missing data`, `Approval gates`.

## Practical example

Illustrative made-up account data, not a real advertiser.

Input: the fictional plant-subscription brand's landing page, walked twice
in a disposable browser profile with cleared cookies between runs.

Reject run: `tags_before_consent.py` reports zero tags before the recorded
decision timestamp. In the 30 seconds after clicking reject, the analytics
tag and the ad-platform pixel both still fire.

Accept run: zero tags before the decision timestamp, matching the reject
run's pre-decision count. In the 30 seconds after accept, the same two tags
fire, at the same volume as the reject run.

Reading: pre-decision counts match at zero, so the page itself is clean
before either choice. The post-decision comparison shows no material
difference between reject and accept, flagged: the banner's reject control
does not change tag behaviour under `tracking.tags_before_consent`'s
before/after comparison, whatever its own copy states.

Declined: this reading does not conclude WHY reject fails to suppress the
tags (a misconfigured consent-mode signal, a tag with no consent check wired
in at all). That needs the tag manager's own trigger configuration, which is
`needs_data` here; the finding is behavioural, not diagnostic of cause.

## Guardrails

Read-only contract: `../references/read-only-contract.md`. This skill never
`submit`s a form, never `publish`es a change, and never makes an
`account change`; the one click it performs beyond reading is the consent
banner's own labelled choice, in a disposable session, which the contract
names as this skill's sole exception. Nothing in this skill's workflow edits
the banner's configuration, the tag manager container, or the account.
