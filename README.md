# 12 GPT-6 Astra Skills for Marketers

Full guide: [12 GPT-6 Astra Skills for Marketers](https://adlume.co/blog/gpt-6-astra-skills-for-marketers/) on the AdLume blog.

Twelve browser-operator skills written for GPT-6 Astra. Read-only by default.

A pack of 12 skills for the half of paid media that lives in a browser, not
in an exported spreadsheet: checking an ad against the page it sends people
to, walking a form up to its last screen, reading a redirect chain live,
confirming which tags actually fire, reading a policy flag off the
platform's own screen, and composing a week of that work into one readout.

Every skill in this pack is read-only by default and stops before an
irreversible click. None of the 12 skills logs in and submits a form,
publishes a container or a campaign, or changes a budget, a bid, a status, an
audience, a permission, or a payment method. One skill,
`consent-banner-impact-astra`, clicks a consent banner's own choices in a
disposable session, because that is the only way to test what the banner
actually does; every other skill only opens and reads.

## Why a browser-operator pack, and why now

GPT-6 Astra is an OpenAI model with computer-use and browser-use capability when
its client gives it those tools. It can read a screen and act through a browser
interface. This pack still treats the stop-before-mutation boundary as
load-bearing: browser control does not establish permission to change an
audience, a budget, a tag, or a payment method.

OpenAI says GPT-6 Astra meets the Critical threshold in cybersecurity under its
Preparedness Framework. That is another reason the pack is read-only by default
and requires a person before every consequential action.

Sources reviewed 2026-10-12: [OpenAI's GPT-6 Astra launch page](https://openai.com/index/gpt-6-astra/)
and the [Codex models documentation](https://learn.chatgpt.com/docs/models).
OpenAI's launch page records later GPT-6 Sol and GPT-6.1 Sol updates. This pack
does not promise that Astra is available to every account, client, or tool
configuration. Every number inside a skill is this pack's own heuristic or a
cited platform threshold, never a claim about the model itself.

## What is inside

### Ad versus landing page

| # | Skill | Folder | What it answers |
|---|---|---|---|
| 1 | Ad To Landing Page Match Walk | `ad-to-landing-page-match-astra` | Does the page still say what the ad said, read from both live screens at once? |
| 2 | Landing Page Visual QA Pass | `landing-page-visual-qa-astra` | Does the page render cleanly at the widths paid traffic actually arrives on? |
| 3 | Form And Checkout Walk | `form-and-checkout-walk-astra` | Where does the form or checkout break, walked field by field up to the last screen before it completes? |

### Click path and measurement

| # | Skill | Folder | What it answers |
|---|---|---|---|
| 4 | Click To Session Gap Walk | `click-to-session-gap-astra` | Where in the redirect chain does the click, and its tracking parameters, actually get lost? |
| 5 | Tracking Tag Presence Check | `tracking-tag-presence-astra` | Which tags actually fire on this page, read off the browser itself? |
| 6 | Consent Banner Impact Walk | `consent-banner-impact-astra` | Does the consent banner's reject choice actually change tag behaviour, or only its own label? |
| 7 | Conversion Settings Screen Read | `conversion-settings-read-astra` | What counting method, attribution window, and primary status sit behind a reported conversion number? |

### Ad platform screens

| # | Skill | Folder | What it answers |
|---|---|---|---|
| 8 | Disapproval And Policy Screen Read | `disapproval-and-policy-read-astra` | What does the platform's own policy screen say the actual reason and scope are? |
| 9 | Campaign Settings Drift Read | `campaign-settings-drift-read-astra` | What changed in this campaign's settings, when, and by whom, against the platform's own change history? |
| 10 | Competitor Ad Library Sweep | `competitor-ad-library-sweep-astra` | What is a named competitor actually running right now, read off a public ad library? |

### Boundary and orchestration

| # | Skill | Folder | What it answers |
|---|---|---|---|
| 11 | Change Preview Without Submit | `change-preview-without-submit-astra` | What exactly would this pending change do, read off its own preview screen before anyone clicks confirm? |
| 12 | The Weekly Browser Readout | `weekly-browser-readout-astra` | What did this week's browser checks find, once the flagged screens are re-opened to confirm they still hold? |

## Read-only by default

Every one of these 12 skills follows one contract, written out in full in
`references/read-only-contract.md` and quoted, not restated, in each
`SKILL.md`'s own `Guardrails` section. In short: a skill may look, scroll,
and run the browser's own read-only panels; it advances only as far as the
last screen before an irreversible click; on that screen it captures a
screenshot, names the exact control it left untouched, and hands the
decision to a person. Three actions are forbidden everywhere, by name, with
no exception: `submit`, `publish`, and `account change`. The one sanctioned
exception across all 12 skills, clicking a consent banner's own choices in a
disposable session, is named once, in the contract itself, and belongs to
exactly one skill.

## How to install

### You do not need Claude Code, or any particular agent

Every skill is a markdown file and a markdown file is a prompt. Open any
`SKILL.md` on GitHub, copy the whole thing, paste it into whatever agent you
already run that can operate a browser, then describe the screen in front of
it. That is most of the value with none of the setup below.

### Full install for Codex

Codex reads personal skills from `~/.agents/skills`
([OpenAI docs](https://learn.chatgpt.com/docs/build-skills)). This copies the
pack there. It does not select Astra, and it does not provide browser tools; the
client and the running agent still need their own compatible browser access.

```bash
git clone https://github.com/mardab96/astra-browser-operator-skills.git
mkdir -p ~/.agents/skills/scripts
cp -r astra-browser-operator-skills/*-astra \
      astra-browser-operator-skills/references \
      astra-browser-operator-skills/examples \
      ~/.agents/skills/
cp astra-browser-operator-skills/scripts/query_param_loss.py \
   astra-browser-operator-skills/scripts/tags_before_consent.py \
   ~/.agents/skills/scripts/
```

Then name the skill you want with a `$`, for example
`$ad-to-landing-page-match-astra`, and describe the job. Since Codex CLI 0.176.0
the starting list shows skill names but not descriptions, so a plain request can
miss the right skill.

### Full install for Claude Code

The same copy into Claude Code's `~/.claude/skills/`, with the same limits.
```bash
git clone https://github.com/mardab96/astra-browser-operator-skills.git
mkdir -p ~/.claude/skills/scripts
cp -r astra-browser-operator-skills/*-astra \
      astra-browser-operator-skills/references \
      astra-browser-operator-skills/examples \
      ~/.claude/skills/
cp astra-browser-operator-skills/scripts/query_param_loss.py \
   astra-browser-operator-skills/scripts/tags_before_consent.py \
   ~/.claude/skills/scripts/
```

Note the glob: `*-astra`, with no trailing slash. On macOS, verified with two
source folders and an existing explicit destination, the no-slash form copies
each source folder (so each keeps its own `SKILL.md`). Adding `/` copies each
folder's contents into that one destination; same-named contents such as
`SKILL.md` collide and the later source can replace the earlier one. The three
extra lines are not optional:

- `references/` holds every threshold the skills cite, the read-only
  contract they all quote, and `composition.md`, which says how the 12 skills
  compose and which finding caps which other skill's confidence. Without it
  the thresholds do not resolve and you have 12 prompts rather than a system.
- `scripts/` holds the two helpers (`query_param_loss.py`,
  `tags_before_consent.py`) that two skills call. The self-test and the
  validator are not copied: run them from the cloned folder, so they never
  overwrite another pack's files in your skills folder.
- `examples/` holds the worked input-and-output pairs cited from the practical
  example sections of `ad-to-landing-page-match-astra` and
  `click-to-session-gap-astra`.

**Upgrading from an earlier install.** This version renames `references/thresholds.md` to `references/astra-thresholds.md`. Several packs in this series used the plain name, and a shared `~/.claude/skills/references/` kept whichever pack was installed last. The `cp` commands above add the new file and remove nothing, so an older `~/.claude/skills/references/thresholds.md` stays in place. Do not delete it blindly: it may belong to another pack or be your own edit.

1. Hash the installed file: `shasum -a 256 ~/.claude/skills/references/thresholds.md`.
2. Hash this pack's earlier copy from the repo history: `git -C astra-browser-operator-skills show $(git -C astra-browser-operator-skills rev-list -1 HEAD -- references/thresholds.md)~1:references/thresholds.md | shasum -a 256`.
3. Same hash: it is this pack's earlier file and this pack no longer cites it, so you may delete it by hand. Different hash, or you edited it: keep it, or move it to a backup folder.

### Other clients

Use another client only when its documented loader accepts this pack's
`SKILL.md` layout and its running agent provides compatible browser and helper
support. Point that client at the cloned folder, keeping `references/` and
`scripts/` as siblings of the skill folders; this pack does not add those
capabilities automatically.

## How thresholds work

Every number in this pack lives in exactly one place:
`references/astra-thresholds.md`. Skills cite it by key rather than restating the
value, so a threshold cannot drift between two of the 12 skills. The pack's
validator fails the build if a skill restates a pinned value instead of
citing its key.

Each entry is tagged:

- `[platform guidance]` - stated by a browser vendor, an ad platform, or a
  published web-performance standard.
- `[heuristic]` - a practitioner starting point. Recalibrate against the
  account's own history, and say which one moved and why.

## What these skills will not do

- They will not submit a form, publish a container or a campaign, or change
  a budget, a bid, a status, an audience, a permission, or a payment method.
- They will not treat a competitor's ad running for months as proof it
  performs. A public ad library shows that an ad ran, and nothing else.
- They will not state a compliance verdict on a policy flag. They route it
  to the platform's own policy page.
- They will not report a finding without a URL, a timestamp, and a
  screenshot behind it.

## Running the gates yourself

Run these from inside the cloned folder. The install commands above do not copy
them into your skills folder, because other packs ship files with the same names.

```bash
cd astra-browser-operator-skills
python3 scripts/validate-skills.py   # structure, unique triggers, threshold citations, forbidden-action check
python3 scripts/selftest.py          # scripts, thresholds, and the worked examples agree
```

`selftest.py` recomputes each helper script's output by an independent
route, rather than re-calling the script and checking its output against
itself, and re-parses `references/astra-thresholds.md` independently so a value
changed there turns the suite red rather than silently changing a script and
its own test together.

## Licence

MIT. Use them, change them, ship them inside your own process.
