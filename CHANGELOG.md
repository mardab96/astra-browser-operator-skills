# Changelog

## 1.0.2 - 2026-12-24

- README now starts with the Codex install (`~/.agents/skills`) and shows how to call a skill by name with `$`. The Claude Code install is still there, below it.

- `query_param_loss.py` also checks Google's `gbraid` and `wbraid`, and counts a click ID that lands empty as lost. Before, both printed PASS.
- `tags_before_consent.py` matches the address a request goes to. Before, a tracking domain inside another link counted as a tag. A request without a time now gives `needs_data`.

## 1.0.1 - 2026-10-12

- README install block no longer copies `AGENTS.md`, `selftest.py` or `validate-skills.py` into `~/.claude/skills`.
- Renamed: `references/thresholds.md` is now `references/astra-thresholds.md`, because other packs ship a file with the old name and a shared install overwrote one with another. Skills, helpers, README and the validator cite the new name; the values are unchanged. Upgrading: before deleting a `thresholds.md` already in `~/.claude/skills/references/`, check which pack it came from (compare with each cloned pack, for example with `shasum`). Nothing here deletes it for you.
- README now documents observed macOS copy behavior and scopes the full install to Claude Code; helper output no longer treats tracking-domain requests as proof of consent or legal failure.

## 1.0.0 - 2026-09-07

Initial release: 12 browser operator skills for GPT-6 Astra, plus the shared
references and scripts they cite.

- Added the ad-versus-landing-page trio: `ad-to-landing-page-match-astra`,
  `landing-page-visual-qa-astra`, `form-and-checkout-walk-astra`.
- Added the click path and measurement group:
  `click-to-session-gap-astra`, `tracking-tag-presence-astra`,
  `consent-banner-impact-astra`, `conversion-settings-read-astra`.
- Added the ad platform screens group: `disapproval-and-policy-read-astra`,
  `campaign-settings-drift-read-astra`, `competitor-ad-library-sweep-astra`.
- Added the boundary and orchestration pair:
  `change-preview-without-submit-astra`, `weekly-browser-readout-astra`.
- Added `references/read-only-contract.md`, the single home for this pack's
  stop-before-mutation contract, quoted by every skill's `Guardrails`
  section.
- Added `references/thresholds.md` with the pack's seven shared threshold
  keys: `page.lcp_flag`, `page.redirect_hops_flag`, `page.viewports`,
  `match.above_fold_rule`, `tracking.param_loss_flag`,
  `tracking.tags_before_consent`, `evidence.min_artifacts`.
- Added `references/evidence-capture.md` defining what counts as evidence
  from a browser run and how to name it.
- Added `scripts/query_param_loss.py` and `scripts/tags_before_consent.py`,
  the two deterministic helpers the tracking-side skills run, plus
  `scripts/validate-skills.py` and `scripts/selftest.py`.
- Added `examples/` with two worked input-and-output pairs: an
  ad-to-landing-page match with the above-the-fold capture, and a
  click-to-session walk with a lost parameter and a before-consent tag
  table.

This release covers all 12 skills the pack ships with; none is planned as a
later addition to this version.
