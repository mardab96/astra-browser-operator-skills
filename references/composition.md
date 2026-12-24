# How this pack behaves

Guidance for any agent running these skills. Twelve prompts become a system
only if the order, the composition rules, and the stop discipline below are
honoured.

## The pack has a direction of travel

```
ad-to-landing-page-match ──┐
landing-page-visual-qa ────┼──► weekly-browser-readout
form-and-checkout-walk ────┤          ▲
click-to-session-gap ──────┤          │
tracking-tag-presence ─────┤          │
consent-banner-impact ─────┤          │
conversion-settings-read ──┤          │
disapproval-and-policy-read┤          │
campaign-settings-drift ───┘          │
competitor-ad-library-sweep ──────────┘
                                       │
change-preview-without-submit ────────┘
(invoked at the terminal screen of any of the above, or run on its own)
```

Eleven skills produce findings. `change-preview-without-submit-astra` is not
an eleventh finding source; it is the terminal-screen behaviour every other
skill hands off to the moment its own workflow reaches an irreversible
click, and it can also be run on its own whenever the only open question is
a pending change already staged somewhere. `weekly-browser-readout-astra`
composes whichever of the other eleven ran during the week, re-verifies the
flagged screens, and writes the one readout a stakeholder actually reads.

## Blocking rules

These are the places where one skill's answer changes what another skill may
say. Apply them without being asked.

1. **Every skill quotes `references/read-only-contract.md`; none restates
   it.** The contract's wording, the three forbidden actions, and the
   five-item terminal row, must read identically from skill to skill. A
   skill that improvises its own stop language has drifted from the
   contract, whatever it says.
2. **`consent-banner-impact-astra` is the one exception to "read only,"
   named once, in the contract itself.** No other skill in this pack clicks
   a control beyond opening and reading a screen. If a workflow step in any
   other skill's `SKILL.md` reads as though it clicks something beyond
   opening a menu or a preview, that is a defect in the skill, not a second
   sanctioned exception.
3. **A `tracking-tag-presence-astra` finding of a tag firing before any
   consent banner rendered is not itself a `tracking.tags_before_consent`
   verdict.** It is an observation that routes to
   `consent-banner-impact-astra`, which alone runs the controlled
   before-and-after comparison the threshold is defined against. Reporting
   the observation as a verdict on its own skips the comparison the
   threshold requires.
4. **A `click-to-session-gap-astra` finding of a lost click identifier
   caps what `conversion-settings-read-astra` may claim about attribution
   on the same page.** A lost `gclid` or equivalent means the conversion
   tool has nothing to match a session back to, whatever the settings
   screen states about counting method or attribution window. Run both and
   state the cap where they overlap.
5. **`disapproval-and-policy-read-astra` and `campaign-settings-drift-read-astra`
   never issue a compliance verdict of their own.** Both route a policy
   category to the platform's own policy page. Neither skill in this pack
   is a substitute for legal or policy review, and no skill upgrades a
   routed category into a stated verdict.
6. **`competitor-ad-library-sweep-astra` output never becomes a performance
   claim anywhere downstream.** A public ad library shows that an ad ran
   and roughly how long; it shows nothing about spend, clicks, or results.
   `weekly-browser-readout-astra` may report a competitor's running ad as an
   activity note and never as evidence that the ad works.
7. **Every output row needs `evidence.min_artifacts` worth of proof
   (`references/astra-thresholds.md`, `references/evidence-capture.md`) before it
   is a finding.** A row under that floor is `needs_data`, whatever the
   reading looks like.
8. **A missing or expired logged-in session stops the affected step, not the
   whole skill.** State exactly which screen could not be reached and which
   rows are therefore `needs_data`; do not guess a screen's contents from a
   prior run or from a similar account.
9. **Any comparison across two time windows must confirm no page, campaign,
   or container edit fell inside the window.** An edit inside the window
   means the two reads describe two different subjects, not one subject at
   two points in time, and the comparison says so before stating a trend.
10. **`weekly-browser-readout-astra` composes, it does not re-derive.** When
    a skill did not run during the week, the readout names which one and
    states what it therefore cannot say. It never fills the gap with a
    judgement of its own, and it never upgrades a carried-forward finding's
    confidence just because it survived a re-check.

## Where the arithmetic lives

Two scripts do the maths so no skill has to eyeball it.

- `click-to-session-gap-astra` runs `scripts/query_param_loss.py`, which
  compares the click URL's query string against the final landing URL's and
  reports every key lost, read against `tracking.param_loss_flag`.
- `tracking-tag-presence-astra` and `consent-banner-impact-astra` both run
  `scripts/tags_before_consent.py`, which reads a captured request list and a
  consent-decision timestamp and counts tags firing before it, read against
  `tracking.tags_before_consent`.

Both scripts take their input from what the skill's own `Browser workflow`
captured that run; neither script carries a stored copy of prior weeks'
captures. `scripts/selftest.py` recomputes each script's output by an
independent route and asserts the two agree.

## Thresholds

`references/astra-thresholds.md` is the only home for a number. A skill cites the
key. `scripts/validate-skills.py` fails the pack if a skill restates a
pinned value as prose, cites a key that does not exist, or cites a relative
path that does not resolve.

When a value is moved for one account, say in the output which key moved, to
what, and why. An unexplained recalibration reads as a fact.

## Session state

Every skill in this pack needs a browser, and most need a logged-in session
with at least viewer access to a specific screen. Where that session is
missing, expired, or lacks the needed role:

- State exactly which screen could not be reached.
- Mark every row that depended on that screen `needs_data`, never guessed
  from a similar screen, a cached memory of a prior run, or a comparable
  account.
- Do not substitute a screenshot supplied without its own URL and timestamp
  for a live read; `references/evidence-capture.md` sets what counts.

## Evidence

Every finding in this pack traces back to a URL, a timestamp, a screenshot,
and, where applicable, an account or page name, exactly as
`references/evidence-capture.md` defines them. A finding without these is a
description, not a finding, and this pack reports it as `needs_data` rather
than as a softer version of the same claim.

## Hard limits, in one place

Nothing in this pack submits a form, publishes a change, or alters a budget,
a bid, a status, an audience, a permission, or a payment method. The one
sanctioned exception, `consent-banner-impact-astra`'s own banner click in a
disposable session, is named once in `references/read-only-contract.md` and
nowhere else. Every skill stops at the last screen before an irreversible
click, names the untouched control, and hands the decision to a person.
