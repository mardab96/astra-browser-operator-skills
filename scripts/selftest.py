#!/usr/bin/env python3
"""Structural self-test for the pack's two helper scripts and its worked
examples.

The point of this file is that it computes the same quantities a SECOND
time, by a genuinely different route, and asserts the two agree. A test that
calls a script and checks the script's own output against itself proves only
that the script is deterministic, which is not the claim this pack makes.

- `query_param_loss.py`'s set-difference is recomputed here with a manual
  string split (no `urllib.parse`), so a bug specific to `urllib.parse`'s own
  parsing would not appear in both routes.
- `tags_before_consent.py`'s substring-containment tag match is re-checked
  here against a HOSTNAME match (`urllib.parse.urlparse(url).hostname`),
  which is a stricter, structurally different test: a tag domain appearing
  inside an unrelated URL's path or query string would pass the substring
  check and fail the hostname check, and this test asserts the two still
  agree on the fixture in this pack.
- `references/astra-thresholds.md` is re-parsed here independently of both
  scripts, and the parsed values are asserted equal to the ones hardcoded in
  this file, so a value changed in the thresholds file turns this suite red
  instead of silently changing a script and its own test together.
- Every transcript line quoted in `examples/click-path-output.md` is asserted
  against what running the scripts on `examples/click-path-capture.json`
  actually prints, because quoting a plausible line is the easiest way for
  documentation to drift from the code.
- The refusal paths are asserted to refuse: an input that cannot carry an
  answer must print `needs_data` and must not print `PASS` or `FLAG`.

Run:
    python3 scripts/selftest.py
"""

from __future__ import annotations

import json
import re
import subprocess
import sys
from pathlib import Path
from urllib.parse import parse_qs, urlparse, urlsplit

ROOT = Path(__file__).resolve().parents[1]
SCRIPTS = ROOT / "scripts"
EX = ROOT / "examples"
CAPTURE = EX / "click-path-capture.json"
CLICK_OUTPUT = EX / "click-path-output.md"
THRESHOLDS = ROOT / "references" / "astra-thresholds.md"

sys.path.insert(0, str(SCRIPTS))
import query_param_loss  # noqa: E402
import tags_before_consent  # noqa: E402

failures: list[str] = []


def check(label: str, condition: bool, detail: str = "") -> None:
    if not condition:
        failures.append(f"{label}: {detail}" if detail else label)


# --- 1. query_param_loss.py, recomputed by manual string split -------------

def manual_query_keys(url: str) -> set[str]:
    """Independent route: split on '?' and '&' and '=' by hand, no
    urllib.parse. A bug in urlsplit/parse_qs handling (e.g. a stray '#'
    fragment swallowing part of the query) would not reproduce here.
    """
    if "?" not in url:
        return set()
    query = url.split("?", 1)[1]
    query = query.split("#", 1)[0]
    keys = set()
    for pair in query.split("&"):
        if not pair:
            continue
        key = pair.split("=", 1)[0]
        keys.add(key)
    return keys


def manual_lost_params(click_url: str, landing_url: str) -> set[str]:
    click_keys = manual_query_keys(click_url)
    landing_keys = manual_query_keys(landing_url)
    tracked = {
        k
        for k in click_keys
        if k in query_param_loss.TRACKED_CLICK_IDS or k.startswith("utm_")
    }
    return tracked - landing_keys


capture = json.loads(CAPTURE.read_text(encoding="utf-8"))
click_url = capture["click_url"]
landing_url = capture["landing_url"]

script_lost = set(query_param_loss.lost_params(click_url, landing_url))
manual_lost = manual_lost_params(click_url, landing_url)
check(
    "query_param_loss agrees with the manual-split recount",
    script_lost == manual_lost,
    f"script={sorted(script_lost)} manual={sorted(manual_lost)}",
)
check(
    "the fixture's known lost parameter is gclid",
    script_lost == {"gclid"},
    f"got {sorted(script_lost)}",
)

# Sanity: urlsplit and the manual split agree on the click URL's key set too,
# which confirms the manual route is not itself a no-op.
check(
    "manual query-key split matches urlsplit/parse_qs on the click URL",
    manual_query_keys(click_url)
    == set(parse_qs(urlsplit(click_url).query, keep_blank_values=True).keys()),
)


# --- 2. tags_before_consent.py, recomputed by hostname match ---------------

def hostname_is_tag(url: str) -> bool:
    """Independent route: match the REQUEST'S HOSTNAME against the domain
    list, not a substring search over the whole URL. Stricter by
    construction: a tag domain name appearing inside an unrelated URL's path
    or query string passes the production script's substring check and
    fails this one, so agreement on the fixture is a real assertion, not a
    restatement of the same code.
    """
    host = urlparse(url).hostname or ""
    return any(
        host == domain or host.endswith("." + domain) or domain in host
        for domain in tags_before_consent.TAG_DOMAINS
    )


requests = capture["requests"]
consent_time = capture["consent_decision_time"]

script_count, script_matched = tags_before_consent.count_tags_before_consent(
    requests, consent_time
)
hostname_matched = [
    r["url"] for r in requests if hostname_is_tag(r["url"]) and r["time"] < consent_time
]
check(
    "tags_before_consent agrees with the hostname-match recount",
    sorted(script_matched) == sorted(hostname_matched),
    f"script={sorted(script_matched)} hostname={sorted(hostname_matched)}",
)
check(
    "the fixture's known pre-consent tag count is 3",
    script_count == 3,
    f"got {script_count}",
)

# Independent recount of "after consent": total tag requests minus the
# before-consent count, computed by filtering the FULL request list rather
# than reusing count_tags_before_consent's own before-only filter.
all_tag_requests = [r for r in requests if hostname_is_tag(r["url"])]
after_consent = [r for r in all_tag_requests if r["time"] >= consent_time]
check(
    "total tag requests split cleanly into before/after consent with no overlap",
    len(all_tag_requests) == script_count + len(after_consent),
    f"total={len(all_tag_requests)} before={script_count} after={len(after_consent)}",
)
check(
    "exactly one tag request fires after the consent decision in the fixture",
    len(after_consent) == 1,
    f"got {len(after_consent)}",
)


# Hand-countable cases the fixture does not contain.
check(
    "a tag domain inside another site's query string is not a tag request",
    not tags_before_consent.is_tag_request("https://shop.test/a.css?ref=googletagmanager.com")
    and tags_before_consent.is_tag_request("https://www.facebook.com/tr?id=1")
    and not tags_before_consent.is_tag_request("https://www.facebook.com/somepage"),
)
check(
    "a request without a time is needs_data, not a crash or a PASS",
    tags_before_consent.report(
        {"consent_decision_time": 2, "requests": [{"url": "https://bat.bing.com/x"}]}
    ).startswith("needs_data"),
)
check(
    "a click ID that lands empty, and a lost wbraid, are both reported lost",
    query_param_loss.lost_params(
        "https://a.test/?gclid=1&wbraid=2&utm_source=g", "https://a.test/p?gclid=&utm_source=g"
    )
    == ["gclid", "wbraid"],
)


# --- 3. astra-thresholds.md re-parsed independently of both scripts --------------

def parse_threshold_row(key: str) -> str:
    text = THRESHOLDS.read_text(encoding="utf-8")
    match = re.search(rf"^\|\s*`{re.escape(key)}`\s*\|\s*\*\*(.+?)\*\*", text, re.M)
    if not match:
        raise AssertionError(f"threshold key {key} not found in astra-thresholds.md")
    return match.group(1)


EXPECTED_THRESHOLDS = {
    "page.lcp_flag": "2.5 seconds",
    "page.redirect_hops_flag": "3 redirect hops",
    "page.viewports": "390 px (mobile) and 1440 px (desktop)",
    "tracking.param_loss_flag": "1 parameter lost",
    "tracking.tags_before_consent": "1 tag firing",
    "evidence.min_artifacts": "3 artifacts per output row",
}
for key, expected in EXPECTED_THRESHOLDS.items():
    actual = parse_threshold_row(key)
    check(
        f"astra-thresholds.md value for {key} matches what selftest.py expects",
        actual == expected,
        f"expected {expected!r}, got {actual!r}",
    )

# Every key both scripts read must actually be defined; every key defined
# must be readable by this parser (structure check on the table itself).
all_keys = set(
    re.findall(r"^\|\s*`([a-z_]+\.[a-z_]+)`\s*\|", THRESHOLDS.read_text(encoding="utf-8"), re.M)
)
check(
    "astra-thresholds.md defines exactly the pack's 7 threshold keys",
    all_keys
    == {
        "page.lcp_flag",
        "page.redirect_hops_flag",
        "page.viewports",
        "match.above_fold_rule",
        "tracking.param_loss_flag",
        "tracking.tags_before_consent",
        "evidence.min_artifacts",
    },
    f"got {sorted(all_keys)}",
)


# --- 4. refusal paths must refuse, not silently pass -----------------------

no_tracked_param_report = query_param_loss.report(
    "https://example-plants.test/spring-box?ref=newsletter", landing_url
)
check(
    "query_param_loss refuses on a click URL with no trackable parameter",
    no_tracked_param_report.startswith("needs_data"),
    no_tracked_param_report,
)

empty_requests_report = tags_before_consent.report({"consent_decision_time": 1.0, "requests": []})
check(
    "tags_before_consent refuses when no requests were captured",
    empty_requests_report.startswith("needs_data"),
    empty_requests_report,
)

no_consent_time_report = tags_before_consent.report({"requests": requests})
check(
    "tags_before_consent refuses when no consent decision time was recorded",
    no_consent_time_report.startswith("needs_data"),
    no_consent_time_report,
)

clean_pass_report = query_param_loss.report(
    "https://ad.example.test/click?utm_campaign=x", "https://example-plants.test/x?utm_campaign=x"
)
check(
    "query_param_loss reports PASS, not needs_data, when nothing is lost",
    clean_pass_report.startswith("PASS"),
    clean_pass_report,
)


# --- 5. worked example transcripts must match what the scripts print ------

live_param_output = subprocess.run(
    [sys.executable, str(SCRIPTS / "query_param_loss.py"), click_url, landing_url],
    capture_output=True,
    text=True,
    check=True,
).stdout.strip()
live_tags_output = subprocess.run(
    [sys.executable, str(SCRIPTS / "tags_before_consent.py"), str(CAPTURE)],
    capture_output=True,
    text=True,
    check=True,
).stdout.strip()

worked = CLICK_OUTPUT.read_text(encoding="utf-8")
check(
    "click-path-output.md quotes the live query_param_loss.py transcript verbatim",
    live_param_output in worked,
    f"live output was: {live_param_output!r}",
)
check(
    "click-path-output.md quotes the live tags_before_consent.py transcript verbatim",
    live_tags_output in worked,
    f"live output was: {live_tags_output!r}",
)


# --- results ----------------------------------------------------------------

if failures:
    print("\n".join(failures))
    print(f"\n{len(failures)} failure(s)")
    sys.exit(1)
print("OK: helper scripts, thresholds and worked examples agree")
