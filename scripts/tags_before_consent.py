#!/usr/bin/env python3
"""List configured tracking-domain requests observed before a consent decision.

Owning skill: `../tracking-tag-presence-astra/SKILL.md`, which captures the
browser Network panel's requests and consent-decision timestamp. This script
counts configured domains before that timestamp; it does not determine whether
a request was cookieless, consent-mode behavior, legally impermissible, or
otherwise a defect. `../consent-banner-impact-astra/SKILL.md` runs it for both
Accept and Reject paths to compare observed requests.

Input is a JSON file shaped:

    {
      "consent_decision_time": 1.8,
      "requests": [
        {"url": "https://www.googletagmanager.com/gtm.js?id=...", "time": 0.4},
        {"url": "https://example.com/style.css", "time": 0.2}
      ]
    }

`time` is seconds from navigation start, read off the Network panel's own
timing column. A capture with no consent banner on the page at all is a
different question (`disapproval-and-policy-read-astra` and
`campaign-settings-drift-read-astra` do not touch consent) and this script
refuses rather than guessing a decision time that was never recorded.

Run:
    python3 scripts/tags_before_consent.py <capture.json>
"""

from __future__ import annotations

import json
import sys
from pathlib import Path
from urllib.parse import urlsplit

# Domains this script treats as a non-essential tracking tag rather than a
# page asset. Read requests are still logged either way; this list decides
# only which of them count toward the flag.
TAG_DOMAINS = (
    "googletagmanager.com",
    "google-analytics.com",
    "googleadservices.com",
    "doubleclick.net",
    "connect.facebook.net",
    "facebook.com/tr",
    "analytics.tiktok.com",
    "snap.com/pixel",
    "px.ads.linkedin.com",
    "bat.bing.com",
)


def is_tag_request(url: str) -> bool:
    """Match the request's own host (and path, where the entry has one).

    A tag domain inside another URL's query string is not a request to it.
    """
    parts = urlsplit(url)
    host = parts.hostname or ""
    for entry in TAG_DOMAINS:
        domain, _, path = entry.partition("/")
        if (host == domain or host.endswith("." + domain)) and parts.path.startswith("/" + path if path else ""):
            return True
    return False


def count_tags_before_consent(
    requests: list[dict], consent_time: float
) -> tuple[int, list[str]]:
    """Requests matching a tag domain with `time` strictly before consent.

    Returns the count and the matched URLs, because a bare count without the
    URLs behind it fails `evidence.min_artifacts` on its own output.
    """
    matched = [
        r["url"] for r in requests if is_tag_request(r["url"]) and r["time"] < consent_time
    ]
    return len(matched), matched


def report(capture: dict) -> str:
    requests = capture.get("requests")
    consent_time = capture.get("consent_decision_time")
    if not requests:
        return (
            "needs_data: no network requests were captured; re-run the page "
            "load with the browser's Network panel recording from navigation "
            "start, not from after the banner already rendered"
        )
    if consent_time is None:
        return (
            "needs_data: no consent decision time was recorded; this page may "
            "have no consent banner, which is a different finding for "
            "tracking-tag-presence-astra to state directly, not one this "
            "script can compute a count for"
        )
    unusable = sum(
        1 for r in requests
        if not r.get("url") or not isinstance(r.get("time"), (int, float))
    )
    if unusable:
        return (
            f"needs_data: {unusable} request(s) have no url or no numeric time, so "
            "their order against the consent decision is unknown; complete the capture"
        )
    count, matched = count_tags_before_consent(requests, consent_time)
    if count == 0:
        return "PASS: no configured tracking-domain request observed before the consent decision"
    lines = "; ".join(matched)
    return (
        f"FLAG (tracking.tags_before_consent): {count} configured-domain request(s) "
        f"before consent: {lines}. Inspect consent configuration and request behavior."
    )


def main(argv: list[str]) -> int:
    if len(argv) != 2:
        print("usage: tags_before_consent.py <capture.json>")
        return 2
    capture = json.loads(Path(argv[1]).read_text(encoding="utf-8"))
    print(report(capture))
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))
