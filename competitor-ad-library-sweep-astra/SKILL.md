---
name: competitor-ad-library-sweep-astra
description: Use when a competitor's currently running ads need to be read off a public ad transparency library, Meta, Google or LinkedIn, to see what creative and copy are live now, without inferring anything about whether those ads perform. Boundary against its nearest sibling: this is the only skill in the pack reading a screen outside the user's own accounts; every other skill reads the user's own ad platform, tag setup or page.
---

# Competitor Ad Library Sweep

Read-only contract: `../references/read-only-contract.md`. Thresholds cited
here live in `../references/astra-thresholds.md`.

A public ad library shows that an ad ran and roughly how long it has been
running. It shows nothing about spend, clicks, or results. This skill reads
what is live now, and states that limit as plainly as it states the findings.

## Use this skill when

- A competitor's current creative angles need reading before a new campaign
  is briefed.
- A stakeholder asks "what is competitor X running right now" and nobody has
  opened the actual public library this week.
- A category-wide sweep is needed to see which offers or formats several
  competitors are running at once, rather than guessing from memory.
- A competitor's ad appears to have run continuously for a long time and the
  question is whether that pattern is worth studying further; this skill
  only confirms the running-time fact such a study would need as its
  starting input, and states nothing about whether the ad performs.
- A new market or region is being entered and the sweep needs to establish
  what is already running there before writing a single line of copy.

## Required access

- A public ad transparency library: Meta's Ad Library, Google's Ads
  Transparency Center, or LinkedIn's Ad Library. No login to the
  competitor's own account is possible or needed; these are public tools by
  design. Without the specific library covering the platform in question,
  this skill will not infer a competitor's activity on that platform from
  activity seen on a different one.

## Browser workflow

1. Open the relevant public ad library and search for the competitor by
   name or domain. Capture the search result screen as evidence.
2. Open each currently active ad listed and capture its creative, its copy,
   and the "active since" or "running since" date the library itself states.
3. Where the library shows a start date but no end date, capture that as the
   ad's current running duration, computed from the stated start date to the
   date of this sweep.
4. Group the captured ads by the argument each one makes (its stated offer or
   claim), not by its visual format, so a category-wide sweep shows how many
   distinct angles are actually live rather than how many creative files are.
5. Where the library shows an ad as no longer active, capture its last-seen
   date and its copy as a separate, clearly labelled "no longer running"
   entry, since a retired ad answers a different question than a live one.
6. Repeat the sweep for each named competitor and each platform's own
   library in scope, since a competitor active on one platform's library may
   show nothing on another.
7. State plainly, in the output, that a library's own duration figure is the
   only signal read; no spend, click, or conversion figure exists in a public
   library for this skill to read.

## Decision rules

- An ad's library-stated start date shows a long, continuous run: report the
  duration as a fact about running time only, never as evidence the ad
  converts or performs well.
- An ad appears and disappears between two sweeps taken close together:
  report the instability itself rather than only the latest snapshot, since
  a rapidly rotating ad and a long-running one are different competitive
  signals.
- Two or more competitors are running materially the same offer or claim at
  the same time: reported as a category pattern, not attributed to any one
  competitor "winning" with it.
- A library returns no active ads for a named competitor: reported as
  "no active ads found," which may mean the competitor is not currently
  advertising on this platform, not that the sweep failed.
- Any temptation to state that a long-running ad "must be working": refused.
  A public library shows that a decision to keep an ad running was made
  repeatedly; it shows nothing about results, and this skill never states
  otherwise.

## Output format

One line naming how many distinct angles were found live, then:

| Competitor | Ad copy summary | Angle | Running since | Status | Evidence | Confidence |
|---|---|---|---|---|---|---|

Then `What this could not see`, `Missing data`, `Approval gates`.

## Practical example

Illustrative made-up account data, not a real advertiser.

Input: a sweep of Meta's Ad Library for three fictional competitors in the
plant-subscription category, run on the same day.

Reading: Competitor A shows one ad active since a date 94 days before the
sweep, making the same "First Box Half Price" offer this pack's own
worked examples have used elsewhere in this file. Competitor B shows two
ads, one active 12 days, one active 3 days, both testing different hero
imagery around a "Free Shipping" offer. Competitor C returns no active ads
in this library.

Grouped by angle: two distinct live angles across the category right now,
a price-discount angle (Competitor A) and a shipping angle (Competitor B),
not three separate creative executions.

Declined: this reading does not state that Competitor A's 94-day-old ad
"works." The library shows only that Competitor A kept deciding to keep it
running; nothing here is a click, a spend, or a conversion figure, and this
skill has no such figure to cite. Every row above still carries
`evidence.min_artifacts` worth of proof, the library screenshot, the URL and
the sweep timestamp, but that proves the ad ran, not that it worked.

## Guardrails

Read-only contract: `../references/read-only-contract.md`. This skill never
`submit`s a form, never `publish`es a change, and never makes an
`account change`; it opens a public ad library and reads it. It never logs
into a competitor's own account, because it has no access to one and does
not need it. Nothing in this skill's workflow edits any account, the user's
own or a competitor's.
