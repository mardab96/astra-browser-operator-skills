---
name: change-preview-without-submit-astra
description: Use when any other skill in this pack, or any manual review, has reached the last screen before an irreversible click, a review-and-publish dialog, a save-and-apply screen, a submit-review-appeal screen, and that screen needs to be read and captured without crossing it. Boundary against its nearest sibling: every other skill in the pack ends by handing off to this behaviour at its own terminal screen; this is the one skill that IS that behaviour, named and run on its own when the terminal screen is the whole ask.
---

# Change Preview Without Submit

Read-only contract: `../references/read-only-contract.md`. Thresholds cited
here live in `../references/astra-thresholds.md`.

Every skill in this pack ends the same way when it reaches an irreversible
click: it stops, captures the screen, and hands the decision to a person.
This skill is that behaviour, written out on its own so it can be run
directly whenever the only open question is "what does this pending change
actually do, and what is the button that would make it permanent."

## Use this skill when

- A colleague or a client asks "what will happen if I click this" about a
  pending edit already staged in an interface.
- A tag manager container shows an unpublished new version and someone needs
  to know exactly what it changes before deciding to publish it.
- An ad platform shows a "Review changes" or "Apply" dialog summarising a
  batch of edits and the summary needs reading in full before anyone acts on
  it.
- An appeal, application, or request form is drafted and sitting on its final
  review screen, and the exact wording about to be sent needs confirming.
- Any screen in this pack's other ten walk-based skills is reached mid-task
  and the terminal-screen behaviour needs to be applied on its own, outside a
  full walk.

## Required access

- Whatever screen holds the pending change: a tag manager's version diff and
  publish dialog, an ad platform's review-changes summary, a form's final
  review screen, an appeal's submit screen. Viewer or editor access to reach
  that screen is required; without at least viewer access to see the pending
  change's own summary, this skill cannot state what it does and will not
  guess from the fact that a button exists.

## Browser workflow

1. Navigate to the pending change's own summary or diff screen, the one the
   interface shows immediately before its confirming action, and capture it
   as evidence.
2. Read every line of the summary or diff, not only its heading. A
   "Review changes" dialog frequently lists several edits under one summary
   label, and each one is a separate thing the click would do.
3. Where the interface offers a diff view (before and after values side by
   side), capture both states for every changed field, not only the fields
   that look surprising.
4. Identify the exact control that would make the change permanent (its
   labelled text: `Publish`, `Submit`, `Apply`, `Save and apply`, `Send`) and
   capture a screenshot with that control visible and unclicked.
5. State, in one sentence per changed item, what activating the control would
   do to that item specifically, not a generic restatement of the button's
   label.
6. Check whether the change is reversible after the fact (a container version
   can usually be rolled back; a sent appeal or a submitted form usually
   cannot) and state which kind this one is.
7. Stop. Do not click the identified control under any circumstance, and
   report the screen as `STOPPED` per the read-only contract.

## Decision rules

- The pending change's summary lists more items than the request that
  triggered this read expected: flagged, and every extra item is named
  individually, since an unexpected bundled change is the most common way a
  routine publish causes an unrelated regression.
- The change is irreversible once confirmed (a submitted appeal, a sent
  form): the output states this explicitly and recommends a second reviewer
  before the human proceeds, beyond what a reversible change needs.
- The summary screen does not name a specific field-level diff, only a
  generic "changes will be applied" message: flagged as insufficient
  information to state what activating the control would do, and reported as
  `needs_data` rather than described anyway.
- The control's own label is ambiguous relative to what it does (a `Save`
  button that actually publishes live rather than saving a draft, a known
  pattern on some interfaces): flagged explicitly, since the label alone
  would mislead a human deciding whether to proceed.
- Every change on the summary screen is accounted for and named: the row is
  complete and ready to hand to a human, still `STOPPED`, never actioned by
  this skill itself.

## Output format

One line naming the control and whether the change is reversible, then:

| Changed item | Before | After | Reversible after confirming | Evidence |
|---|---|---|---|---|

Then the terminal row itself (URL, timestamp, control name, `STOPPED`), then
`What this could not see`, `Missing data`, `Approval gates`.

## Practical example

Illustrative made-up account data, not a real advertiser.

Input: a fictional plant-subscription brand's tag manager container shows
unpublished version 14 with a `Submit` dialog open, summarising the pending
change.

Reading: the diff view lists two changed tags, the analytics tag's trigger
condition narrowed to exclude one page, and the ad-platform conversion
pixel's firing rule widened to include two additional pages. The person who
requested this read only mentioned the analytics trigger change; the pixel
change is unexpected and flagged by name.

The container's own version history shows a published version can be rolled
back to a prior one, so this change is reversible after confirming, unlike a
submitted appeal would be. The `Submit` control is captured, named, and left
untouched.

Declined: this reading does not state whether the unexpected pixel change is
a mistake or an intentional edit made by someone else on the team; that needs
asking the person who made it, not inferring it from a diff. Evidence for
this row meets `evidence.min_artifacts`: the diff screenshot, the URL, and the
read's own timestamp.

## Guardrails

Read-only contract: `../references/read-only-contract.md`. This skill exists
specifically to enforce the boundary before `submit`, before `publish`, and
before any `account change`; it never performs any of the three itself,
under any circumstance, however routine the pending change looks. Every
changed item is named individually rather than summarised away. Nothing in
this skill's workflow completes the pending change; that decision belongs to
a human, always.
