# Example input: click path with a lost parameter and tags before consent

Illustrative made-up account data, not a real advertiser. Feeds
`click-to-session-gap-astra` and `tracking-tag-presence-astra`.

## What was captured

A fictional plant-subscription brand's Google Ads click-tracking URL, walked
with the browser's Network panel set to "preserve log" before the click was
followed, landing on the account's own page with its consent banner still
unresolved.

- **Click URL** (read off the ad's own click-tracking link):
  `https://ad.example.test/click?gclid=Cj0KEXAMPLE123&utm_campaign=spring_launch&utm_source=google`
- **Landing URL** (read off the address bar once the page settled):
  `https://example-plants.test/spring-box?utm_campaign=spring_launch&utm_source=google`
- **Consent decision time**: 1.8 seconds from navigation start, read off the
  banner's own render-to-decision timing.
- **Captured requests**, each with its own `time` in seconds from navigation
  start, saved as `click-path-capture.json` in this folder:
  1. `https://example-plants.test/spring-box` at 0.1s (the page itself)
  2. `https://example-plants.test/style.css` at 0.2s (a page asset)
  3. `https://www.googletagmanager.com/gtm.js?id=GTM-EXAMPLE` at 0.3s
  4. `https://www.google-analytics.com/g/collect?v=2` at 0.5s
  5. `https://connect.facebook.net/en_US/fbevents.js` at 1.2s
  6. `https://bat.bing.com/action/0` at 2.4s

## Commands run against this capture

```bash
python3 scripts/query_param_loss.py \
  "https://ad.example.test/click?gclid=Cj0KEXAMPLE123&utm_campaign=spring_launch&utm_source=google" \
  "https://example-plants.test/spring-box?utm_campaign=spring_launch&utm_source=google"

python3 scripts/tags_before_consent.py examples/click-path-capture.json
```
