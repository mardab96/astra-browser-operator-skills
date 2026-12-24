# Evidence capture

What counts as evidence of a browser run in this pack, and how to name it so a
reader can find the exact moment a finding came from, weeks later, without
re-running the walk.

## What counts

- **URL** - the full address of the screen read, including the query string
  where the query string is the thing being checked
  (`click-to-session-gap-astra`, `tracking-tag-presence-astra`).
- **Timestamp** - the wall-clock time the screen was read, written as
  `YYYY-MM-DD HH:MM`, timezone stated once per output rather than per row.
- **Screenshot** - a capture of the exact screen state a finding rests on, not
  a screenshot of a nearby screen taken around the same time.
- **Account or page name** - the login or property the screen belongs to, read
  off the interface itself (an account switcher, a page title), never assumed
  from the URL alone.

## Naming a screenshot

`<skill-slug>_<yyyy-mm-dd>_<short-screen-name>_<sequence>.png`, for example
`click-to-session-gap-astra_2026-09-06_final-url-column_01.png`. The short
screen name is the interface element named in the skill's `Browser workflow`
step that produced it, never a generic word like `screenshot` or `page`.

## `evidence.min_artifacts`

Every output row needs `evidence.min_artifacts` worth of proof
(`astra-thresholds.md`) before it is a finding rather than a guess. A row under that
floor is `needs_data`, whatever the reading looks like, because a finding
nobody could re-open and check is a guess with a table drawn around it.

## What is not evidence

- A description of what the model remembers seeing, with no artifact attached.
- A screenshot of a different account, page, or date than the one the row
  claims to be about.
- An artifact for the click side of a comparison but not the landing side, or
  the reverse, on a row that compares the two.
- A number copied from a prior run without a fresh timestamp, on a row that
  claims to describe today's screen.
