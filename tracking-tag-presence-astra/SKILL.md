---
name: tracking-tag-presence-astra
description: Use when the tags actually firing on a live page need to be read off the browser's own Network panel or a tag-debug preview mode and checked against what the account is supposed to be running, rather than trusted from a container's published-version label. Boundary against its nearest sibling: this skill reads which tags fired and in what order; consent-banner-impact-astra reads what changes about that firing before and after a real consent decision on the banner itself.
---

# Tracking Tag Presence Check

Read-only contract: `../references/read-only-contract.md`. Thresholds cited
here live in `../references/astra-thresholds.md`.

A container labelled "published" says what version is live, not what actually
fires on a given page load. This skill reads the tags a real page load
triggers, off the browser itself, and checks that reading against what the
account is meant to be running.

## Use this skill when

- A conversion count looks wrong and the tag setup has not been visually
  confirmed on the live page in a while.
- A tag manager container was recently edited or a new version was
  published and nobody has confirmed the change actually reached the page.
- Duplicate conversions are suspected and the fix candidate is two tags
  firing for one event.
- A tag debug or preview mode shows a tag as "not firing" and the finding
  needs confirming against the raw Network panel, since a preview mode can
  itself be stale or misconfigured.
- A new page or template is about to carry paid spend and needs its tag
  inventory confirmed before launch.

## Required access

- The live page, loaded fresh (not from a cache that predates a recent tag
  change).
- The browser's own Network panel, or the tag manager's own debug/preview
  mode, opened before the page loads so no request is missed. Read access to
  the tag manager's container (to know which tags are meant to be live) is
  needed to judge presence against intent; without it, this skill reports
  only what fired, marked `needs_data` on whether that matches what should
  have fired.

## Browser workflow

1. Open the Network panel with "preserve log" enabled, or the tag manager's
   debug/preview mode, then load the page fresh.
2. Capture the full list of requests fired on load, filtered to the domains
   the account's own tags are known to use (analytics, ad platform pixels,
   the tag manager's own container script).
3. Cross-check the captured list against the tag manager's container (read
   access only) to see which configured tags are supposed to fire on this
   page and which are not, capturing the container's tag list as evidence.
4. Note any tag firing MORE than once on a single page load, a common
   duplicate-event cause, as its own finding.
5. Note any tag configured to fire on this page in the container but absent
   from the captured request list, since that tag is published but not
   actually reaching the visitor.
6. Where the account also runs `tracking-tag-presence-astra`'s output
   alongside a consent banner, note whether any tag fired before the
   banner rendered at all; do not decide the consent question here, only
   flag it for `consent-banner-impact-astra` to confirm.
7. Repeat the capture once on a second, fresh page load to confirm the
   inventory is stable rather than a one-time artefact of the first load.

## Decision rules

- A tag configured in the container as live and present exactly once in the
  captured requests: confirmed, no finding.
- A tag configured as live and absent from the captured requests: flagged as
  published but not firing, the account's most common silent
  measurement gap.
- A tag firing more than once on one page load: flagged as a likely
  duplicate-event cause, independent of whether the tag itself is correctly
  configured.
- A tag firing before any consent banner rendered on a page that has one:
  flagged and handed to `consent-banner-impact-astra` for confirmation
  against `tracking.tags_before_consent`; this skill states the observation,
  the sibling skill states the consent verdict.
- The second, repeat capture disagrees with the first: report both and flag
  the instability itself, since a tag inventory that changes between two
  loads of the same page is its own finding.

## Output format

One line naming whether the tag inventory matches the container's intent,
then:

| Tag | Configured live | Fired | Fire count | Evidence | Confidence |
|---|---|---|---|---|---|

Then `What this could not see`, `Missing data`, `Approval gates`.

## Practical example

Illustrative made-up account data, not a real advertiser.

Input: the fictional plant-subscription brand's landing page, captured twice
via the Network panel with "preserve log" enabled, container read access
confirmed.

Reading: the container lists three tags as live on this page: an analytics
tag, an ad-platform conversion pixel, and a heatmap script. The captured
requests show the analytics tag firing once and the heatmap script firing
once; the ad-platform conversion pixel does not appear in either capture.
Flagged: published but not firing.

Declined: this reading does not state why the pixel is missing (a trigger
misconfiguration, a blocked domain, a stale container version not actually
published to this page). Naming the cause needs the container's own trigger
configuration, which is read access this walk did not have; the finding here
is `needs_data` on cause, and `high` confidence on the observation itself:
the pixel did not fire on either of 2 fresh loads, which clears
`evidence.min_artifacts` (url, timestamp, screenshot per load) on its own.

## Guardrails

Read-only contract: `../references/read-only-contract.md`. This skill never
`submit`s a form, never `publish`es a change to the container, and never
makes an `account change`; it opens the Network panel or a debug/preview mode
and the container's read view. A tag whose configuration cannot be confirmed
is marked `needs_data` rather than assumed live or dead. Nothing in this
skill's workflow edits, publishes, or republishes the tag manager container.
