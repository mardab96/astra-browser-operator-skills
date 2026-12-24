---
name: conversion-settings-read-astra
description: Use when a conversion action's own settings screen, counting method, attribution window, primary or secondary status, needs to be read off the ad platform's interface before trusting a reported conversion number. Boundary against its nearest sibling: this skill reads the settings screen behind a conversion; click-to-session-gap-astra reads whether the click itself survived to a session, a separate and earlier question.
---

# Conversion Settings Screen Read

Read-only contract: `../references/read-only-contract.md`. Thresholds cited
here live in `../references/astra-thresholds.md`.

A reported conversion number is only as trustworthy as the settings behind
it. This skill reads those settings directly off the platform's own screen,
rather than assuming a default that may have been changed months ago by
someone no longer on the account.

## Use this skill when

- A conversion count looks implausibly high or low and the settings behind
  it have not been read in a while.
- Two people are quoting different conversion numbers for the same campaign
  and the difference may be a primary-versus-secondary or a counting-method
  mismatch.
- An account was inherited and its conversion actions' settings are unknown.
- A conversion action was recently created or edited and needs its settings
  confirmed before it is trusted in reporting.
- A cross-platform comparison (Google Ads against Meta) needs both sides'
  attribution windows stated before the comparison is treated as
  like-for-like.

## Required access

- The ad platform's conversion settings screen (Google Ads "Conversions"
  goal detail, Meta Events Manager's event settings) with at least viewer
  access. Without this screen open directly, this skill will not infer a
  counting method or attribution window from the reported numbers alone,
  since two different settings can produce the same visible total.

## Browser workflow

1. Open the conversion action's own settings screen. Capture its name and
   category as evidence.
2. Read and capture the counting setting: whether it counts "every" or "one"
   conversion per interaction window.
3. Read and capture the attribution window (click-through and, where shown,
   view-through) and the attribution model in use.
4. Read and capture whether the action is marked primary or secondary for
   bidding purposes, since a secondary action can carry real business meaning
   while never entering an automated bid strategy's own optimisation target.
5. Read and capture the include-in-conversions toggle's current state,
   without changing it.
6. Where the account runs the same business event on more than one platform
   (a purchase counted by both Google Ads and Meta), repeat steps 1 to 5 on
   each platform's own screen and capture both attribution windows side by
   side.
7. Note the date the settings screen shows as the action's last-modified
   date, where the interface exposes one, since a recent unexplained change
   is itself a finding worth surfacing.

## Decision rules

- Counting set to "every" for an action that represents a one-time business
  event (a single purchase, a single signup): flagged as likely
  over-counting, since a returning visitor's repeat page view could be
  counted as a fresh conversion.
- Two platforms' attribution windows differ for the same underlying event and
  a cross-platform comparison is being drawn: flagged, and the comparison is
  reported as not like-for-like until both windows are stated together.
- An action driving an automated bid strategy is marked secondary: flagged,
  since it will not be optimised toward even though it may be treated as a
  primary business metric elsewhere in reporting.
- The include-in-conversions toggle is off for an action being reported as a
  live conversion figure elsewhere: flagged as a likely source of the
  reported number disagreeing with the platform's own headline conversion
  total.
- A settings screen shows a last-modified date inside the window a reported
  trend is being explained by: flagged, since the trend may reflect the
  settings change rather than real performance movement.

## Output format

One line naming the settings finding, if any, then:

| Conversion action | Counting | Attribution window | Primary/secondary | Included | Evidence | Confidence |
|---|---|---|---|---|---|---|

Then `What this could not see`, `Missing data`, `Approval gates`.

## Practical example

Illustrative made-up account data, not a real advertiser.

Input: the fictional plant-subscription brand's "Purchase" conversion action,
read on both its Google Ads and Meta settings screens.

Reading: Google Ads shows counting set to "one" per click, a 30-day
click-through attribution window, marked primary, include-in-conversions on,
last modified over a year ago. Meta shows the same event on a 7-day
click-through window, marked as its own primary purchase event.

Flagged: the two platforms' attribution windows differ, 30 days against 7
days, for what both label the same underlying purchase event. A
cross-platform comparison of these two numbers, without stating both
windows, is not like-for-like.

Declined: this reading does not conclude which platform's window is "more
correct." Neither is wrong; a click-through window is a platform choice, and
this skill's job is to surface that the two differ, not to recommend one
window over the other, which is a business decision about how credit should
be split, not a settings-screen fact. The row still clears
`evidence.min_artifacts`: both settings screenshots, both URLs, and the
read's own timestamp.

## Guardrails

Read-only contract: `../references/read-only-contract.md`. This skill never
`submit`s a form, never `publish`es a change, and never makes an
`account change`; it opens a conversion settings screen and reads it. A
setting the account's viewer-level access cannot expose is marked
`needs_data` rather than assumed to be a platform default. Nothing in this
skill's workflow edits the counting method, the attribution window, or the
primary/secondary status it reads.
