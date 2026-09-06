# Example output: ad promise against landing page

Illustrative made-up account data, not a real advertiser. Produced by
`ad-to-landing-page-match-astra` from `ad-to-landing-match-input.md`.

One line: full match on desktop, partial match on mobile under
`match.above_fold_rule`, the half-price offer is not visible above the fold
at 390 px.

| Width | Ad claim | Ad offer | Claim above fold | Offer above fold | Verdict | Evidence | Confidence |
|---|---|---|---|---|---|---|---|
| 1440 px | Spring Box, Delivered Monthly | First box half price | yes | yes | full match | url, timestamp, screenshot | high |
| 390 px | Spring Box, Delivered Monthly | First box half price | yes | no (after 1 scroll) | partial match | url, timestamp, screenshot | high |

**What this could not see:** whether the mobile gap measurably costs
conversions; that needs this page's own click-to-session and conversion
counts, which this skill does not read. **Missing data:** none for the match
question itself; both widths were captured live and the reading is complete
on its own terms. **Approval gates:** moving the offer line above the hero
image on mobile is a page edit outside this skill's read-only scope; the
finding is handed to whoever owns the page template.

## Declined

This output does not state that the mobile partial match is losing the
account money. Confirming that would need `click-to-session-gap-astra`'s and
`conversion-settings-read-astra`'s own reads of this same page, which sit
outside a match check, and stating a cost here without them would be an
inference dressed as an observation.
