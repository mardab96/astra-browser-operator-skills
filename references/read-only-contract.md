# Read-only contract

Applies identically to every skill in this pack. Quoted in each `SKILL.md`'s
`## Guardrails` section rather than restated in different words, so the
promise reads the same from skill to skill and never drifts between them.

## The contract

- The model may look, scroll, open menus and tabs, expand fields, and run the
  browser's own read-only surfaces: the Network panel, the Performance panel,
  page source, the Elements panel, a tag-debug preview mode, and a public ad
  library. None of this changes anything.
- The model may interact with a control beyond reading ONLY where a skill's
  own `Required access` section names that exact interaction as its method.
  Today that applies to exactly one skill in this pack,
  `consent-banner-impact-astra`, which clicks the consent banner's own choices
  in a disposable session because comparing before and after that decision is
  the whole point of the check. No other skill clicks anything beyond opening
  and reading a screen.
- Three actions are forbidden in every skill, with no exception, whatever the
  interface calls its button:
  1. **`submit`** - sending a form, an application, or an appeal.
  2. **`publish`** - releasing a container version, a campaign, or an ad.
  3. **`account change`** - editing a budget, a bid, a status, an audience, a
     permission, or a payment method.
- The model advances only as far as the LAST screen before one of these three:
  the confirmation dialog, the review-and-publish screen, the
  submit-review-appeal screen, the save-and-apply screen. It stops there. It
  never clicks through "to see what happens" and never treats a preview or a
  staged state as license to go one screen further.
- On that last screen the model captures a screenshot, names the exact
  control it left untouched, states in plain words what activating it would
  do, and hands the decision to a human. A skill that cannot finish its read
  without crossing this line stops short and reports what it could not
  verify, rather than crossing the line to complete the picture.

## Why this exists

GPT-6 Astra operates a browser directly: it reads what is on the screen and
drives the interface itself, without a per-application API standing between
it and the click. That is the capability this pack is written for, and it is
the same capability that lets it walk a Google Ads panel or a landing page
and also lets it submit a form, publish a change, or alter an account
setting. The UK AI Safety Institute's `Critical` rating for the model in the
cyber category (see `README.md` for the source) is why this pack treats that
boundary as load-bearing rather than a courtesy. Read access answers the
questions this pack exists to answer; the click that comes after is a
business decision, not a browsing one, and it stays with a person.

## What "stop" looks like in an output

Every row on a terminal screen names, in this order:

1. the URL of that screen,
2. a timestamp,
3. the exact control left untouched, in the words written on it,
4. one sentence on what activating it would do,
5. the word `STOPPED`, never `done` or `submitted`.

An output that reaches this screen without these five items has not honoured
the contract; it has described a click it did not name.
