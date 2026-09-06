# Changelog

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
