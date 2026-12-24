# Example output: click path with a lost parameter and tags before consent

Illustrative made-up account data, not a real advertiser. Produced by
`click-to-session-gap-astra` and `tracking-tag-presence-astra` from
`click-path-input.md`.

## click-to-session-gap-astra

One line: this click loses `gclid` between the ad's own click-tracking URL
and the final landing URL; the redirect chain itself is one hop and under
`page.redirect_hops_flag`, so the chain length is not the finding here.

`query_param_loss.py` output:

```
FLAG (tracking.param_loss_flag): 1 parameter(s) lost: gclid
```

| Hop | URL (query only) | Status | Parameter lost here | Evidence | Confidence |
|---|---|---|---|---|---|
| 1 (final) | `?utm_campaign=spring_launch&utm_source=google` | 200 | `gclid` | url, timestamp, screenshot | medium |

Confidence is `medium`, not `high`: the click-tracking URL and the landing
URL were both captured, and the loss is confirmed by the script's own
comparison, but the walk was read once rather than twice from a fresh
session as the skill's workflow calls for, so the second-run confirmation
step is outstanding.

**What this could not see:** whether `gclid` is dropped by a redirect hop
this capture did not record (the chain here was one hop; a longer real
chain would need each intermediate hop's own query string read). **Missing
data:** a second, fresh-session walk to confirm the loss is not an
intermittent artefact. **Approval gates:** none; this is a read, not a
change.

## tracking-tag-presence-astra

One line: three tags fired before the consent decision was recorded.

`tags_before_consent.py` output:

```
FLAG (tracking.tags_before_consent): 3 configured-domain request(s) before consent: https://www.googletagmanager.com/gtm.js?id=GTM-EXAMPLE; https://www.google-analytics.com/g/collect?v=2; https://connect.facebook.net/en_US/fbevents.js. Inspect consent configuration and request behavior.
```

| Tag | Fired before consent (1.8s) | Time (s) | Evidence | Confidence |
|---|---|---|---|---|
| Tag manager container | yes | 0.3 | url, timestamp, screenshot | high |
| Analytics | yes | 0.5 | url, timestamp, screenshot | high |
| Meta pixel | yes | 1.2 | url, timestamp, screenshot | high |
| Bing pixel | no (fired at 2.4s, after consent) | 2.4 | url, timestamp, screenshot | high |

**What this could not see:** whether the consent management platform's own
settings screen marks these three tags as "essential" (which would change
whether firing before consent is itself a defect); that is
`conversion-settings-read-astra` and the CMP's own configuration screen, not
this capture. **Missing data:** the CMP's category assignment for each tag.
**Approval gates:** none from this read; a fix to the trigger configuration
is a `publish` action on the tag manager container and is out of scope for
this skill.

## Declined

Neither skill concludes that the lost `gclid` and the three pre-consent tags
share one cause. They may (a slow-loading consent management platform script
would explain both), but confirming that needs reading the CMP's own load
order, which neither capture here recorded; `weekly-browser-readout-astra`
is where two same-page findings like these get composed into one row, once
both are independently confirmed.
