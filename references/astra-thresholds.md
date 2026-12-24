# Thresholds

Single home for every number used across this pack. Skills cite this file by
key instead of restating a value. If a skill needs a number that is not here,
add it here first, then cite it.

Every entry carries a unit and a tag:

- `[platform guidance]` - stated by a browser vendor, an ad platform, or a
  published web-performance standard in its own documentation or interface.
- `[heuristic]` - a practitioner starting point, not a platform rule.

## Every threshold is ONE number, not a range

A range is not a threshold. "Two to four redirect hops" means two operators
applying the same rule to the same click land on different flags, and neither
can defend the number to a client. So every entry states a single default and,
where the value genuinely depends on the account, the rule for moving it.

**Use the default unless the recalibration rule fires.** When you move a
value, say in the output which one you moved, to what, and why. An unexplained
recalibration reads as a fact.

## Page

| Key | Value | Tag | Notes |
|---|---|---|---|
| `page.lcp_flag` | **2.5 seconds** | [platform guidance] | Google's Core Web Vitals boundary between a "good" Largest Contentful Paint and "needs improvement". Read straight off the browser's own Performance panel (or a Lighthouse run inside the same browser) on the landing page a paid click actually lands on, not on the homepage. A page at or above this figure is flagged as suspect for paid traffic specifically, because a paid click already cost money before the page even painted, where an organic visitor self-selected past whatever the property's speed already is. |
| `page.redirect_hops_flag` | **3 redirect hops** | [heuristic] | Counted on the Network panel's redirect chain, from the address the ad's click actually opens to the first response that renders content. Above two clean hops (three responses counted, including the final one) the extra chain is usually a URL shortener, an old campaign wrapper nobody retired, or a tracking redirect stacked on another one, and each hop is a place a slow network or an ad blocker can drop the click before a session is even recorded. Move it down to 2 for a account on a mobile-heavy audience, where each extra hop costs more real time on a cellular network, and say that is why it moved. |
| `page.viewports` | **390 px (mobile) and 1440 px (desktop)** | [heuristic] | The minimum pair of widths a visual QA pass must cover, set in the browser's own responsive design mode. 390 px matches a common modern phone's CSS width; 1440 px matches a common laptop viewport. Add a third width only when the account's own analytics show a device class that genuinely dominates its paid traffic, and say which width and why; do not drop below two. |

## Message match

| Key | Value | Tag | Notes |
|---|---|---|---|
| `match.above_fold_rule` | **the ad's headline claim and the specific offer it names both appear in the landing page's visible content, on every width in `page.viewports`, without scrolling** | [heuristic] | The rule `ad-to-landing-page-match-astra` reads the page against. Present further down the page, behind a second scroll, or reachable only after a click counts as absent for this check, because the person who just clicked the ad is confirming a promise they already read, not discovering one. A claim present on desktop and cut by a mobile layout is a partial match and is reported as a finding, not waved through. |

## Tracking

| Key | Value | Tag | Notes |
|---|---|---|---|
| `tracking.param_loss_flag` | **1 parameter lost** | [heuristic] | Any click identifier (`gclid`, `gbraid`, `wbraid`, `fbclid`, `msclkid`, `ttclid`, `li_fat_id`, `twclid`) or any `utm_*` parameter present on the ad's click URL and missing from the final landing URL is already enough to flag; this floor does not wait for a share. Computed by `../scripts/query_param_loss.py`, which reads both URLs and reports the exact keys lost, not just a count. |
| `tracking.tags_before_consent` | **1 tag firing** before the consent decision is recorded on the banner | [heuristic] | Computed by `../scripts/tags_before_consent.py` from a captured list of network requests and the timestamp the consent decision was recorded. A non-essential tracking tag firing before that timestamp ran without the visitor's decision behind it, whatever the account's consent settings claim, and one such tag is already enough to flag. |

## Evidence

| Key | Value | Tag | Notes |
|---|---|---|---|
| `evidence.min_artifacts` | **3 artifacts per output row**: a URL, a timestamp, and a screenshot | [heuristic] | The floor set out in full in `evidence-capture.md`. A row under this floor is `needs_data`, whatever the reading looks like, because a finding nobody could re-open and check is a guess with a table around it. |

## What this pack does not threshold

Two things this pack reads never get a numeric floor, because a number here
would replace a person's judgement rather than support it:

- **Policy disapproval reasons** (`disapproval-and-policy-read-astra`). The
  platform's own policy page is the authority on what a flag means and what an
  appeal requires; this pack routes to it and never issues its own compliance
  verdict.
- **A competitor's ad longevity** (`competitor-ad-library-sweep-astra`). A
  public ad library shows that an ad ran and for roughly how long. It shows
  nothing about spend or results, so no threshold here converts a running-time
  count into a performance claim.
