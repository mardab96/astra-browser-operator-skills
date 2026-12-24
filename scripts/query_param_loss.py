#!/usr/bin/env python3
"""Compare query parameters between a click URL and the URL a session finally
landed on, and report which keys were lost on the way.

Owning skill: `../click-to-session-gap-astra/SKILL.md`, which runs this
against the ad platform's own click-tracking URL and the address bar reading
taken once the page settles, and reports the lost keys under
`tracking.param_loss_flag` (`../references/astra-thresholds.md`).

A lost click identifier (`gclid`, `gbraid`, `wbraid`, `fbclid`, `msclkid`,
`ttclid`, `li_fat_id`, `twclid`) or lost `utm_*` parameter can prevent landing-side attribution
matching. It is a routing signal to inspect the redirect and tracking setup,
not proof of the platform's reported attribution outcome.

Run:
    python3 scripts/query_param_loss.py <click_url> <landing_url>
"""

from __future__ import annotations

import sys
from urllib.parse import parse_qs, urlsplit

TRACKED_PREFIXES = ("utm_",)
TRACKED_CLICK_IDS = {
    "gclid", "gbraid", "wbraid", "fbclid", "msclkid", "ttclid", "li_fat_id", "twclid",
}


def is_tracked_key(key: str) -> bool:
    """A key this pack cares about losing: a click identifier or a utm_* param.

    Other query parameters (a product id, a locale flag) are not attribution
    carriers and their loss is not this skill's question, so they are read but
    never reported as a flag.
    """
    return key in TRACKED_CLICK_IDS or key.startswith(TRACKED_PREFIXES)


def query_keys(url: str) -> set[str]:
    query = urlsplit(url).query
    return set(parse_qs(query, keep_blank_values=True).keys())


def lost_params(click_url: str, landing_url: str) -> list[str]:
    """Tracked keys with a value on the click URL and none on the landing URL.

    A key that lands empty (`gclid=`) carries nothing, so it counts as lost. A
    key surviving with a rewritten value is a different (rarer) defect and is
    not reported here.
    """
    sent = parse_qs(urlsplit(click_url).query)
    landed = parse_qs(urlsplit(landing_url).query)
    return sorted(k for k in sent if is_tracked_key(k) and k not in landed)


def report(click_url: str, landing_url: str) -> str:
    click_keys = query_keys(click_url)
    if not any(is_tracked_key(k) for k in click_keys):
        return (
            "needs_data: the click URL carries no click identifier or utm_* "
            "parameter to track in the first place; capture the ad platform's "
            "own click-tracking URL, not a bare landing address"
        )
    lost = lost_params(click_url, landing_url)
    if not lost:
        return "PASS: no tracked parameter lost between click and landing URL"
    flagged = ", ".join(lost)
    return (
        f"FLAG (tracking.param_loss_flag): {len(lost)} parameter(s) lost: "
        f"{flagged}"
    )


def main(argv: list[str]) -> int:
    if len(argv) != 3:
        print("usage: query_param_loss.py <click_url> <landing_url>")
        return 2
    print(report(argv[1], argv[2]))
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))
