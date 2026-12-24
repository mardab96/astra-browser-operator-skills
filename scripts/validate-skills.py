#!/usr/bin/env python3
"""Structural gate for the astra-browser-operator-skills pack.

Checks what actually breaks for a reader: a missing or reordered section, a
description two skills share, a relative path a SKILL.md cites that does not
resolve, a threshold restated as prose instead of cited by key, and the one
check unique to this pack: that every skill's `Guardrails` section names the
three forbidden actions (`submit`, `publish`, `account change`) and quotes
the read-only contract by citing it.

This gate passes falsely when a SKILL.md is well-formed and wrong: correct
sections, unique description, a numbered workflow, a worked example that
declines something. Structure is checkable; judgement is not. `selftest.py`
covers the arithmetic the two helper scripts perform.

Run:
    python3 scripts/validate-skills.py
"""

from __future__ import annotations

import re
import sys
from itertools import combinations
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]

PLACEHOLDERS = [
    "Add the inputs", "Step one", "Step two", "Step three",
    "Column 1", "Column 2", "Column 3", "TODO", "TBD", "Lorem ipsum",
]

REQUIRED_SECTIONS = [
    "## Use this skill when",
    "## Required access",
    "## Browser workflow",
    "## Decision rules",
    "## Output format",
    "## Practical example",
    "## Guardrails",
]

# The three actions this pack forbids in every skill with no exception. Named
# in `references/read-only-contract.md` and required, verbatim, in every
# skill's own Guardrails section, so a reader never has to trust that a
# skill honours the contract; the words are on the page.
FORBIDDEN_ACTIONS = ["submit", "publish", "account change"]

# A worked example has to show the skill declining something, or it teaches
# the model that every input yields a confident answer. Mirrors the same
# gate in this pack's sibling creative pack, tuned to this pack's own refusal
# vocabulary (`needs_data`, `STOPPED`, and the like).
REFUSAL_MARKERS = [
    "not conclude", "cannot conclude", "declined", "needs_data", "stopped",
    "does not state", "does not read", "outside what", "not this skill",
    "hypothesis", "unknown", "not available", "no measurement",
]

FALSE_REFUSALS = [
    "nothing is missing", "no data is missing", "nothing else is needed",
    "no caveats",
]

ILLUSTRATIVE_DISCLAIMER = "Illustrative made-up account data, not a real advertiser."

TRIGGER_OVERLAP_LIMIT = 0.60
MIN_WORDS = 250
MIN_WORKFLOW_STEPS = 5

STOP = {
    "use", "when", "a", "an", "the", "is", "are", "or", "and", "to", "of",
    "on", "in", "for", "with", "that", "this", "it", "its", "as", "at",
    "by", "be", "has", "have", "does", "do", "not", "no", "you", "your",
    "screen", "skill", "them", "their", "one", "two", "if", "into", "read",
    "reads", "page", "ad", "ads", "own",
}


def section(text: str, heading: str) -> str:
    match = re.search(rf"## {re.escape(heading)}\n(.*?)(?=\n## |\Z)", text, re.S)
    return match.group(1).strip() if match else ""


def description_of(text: str) -> str:
    if not text.startswith("---"):
        return ""
    frontmatter = text.split("---", 2)[1] if text.count("---") >= 2 else ""
    for line in frontmatter.splitlines():
        if line.startswith("description:"):
            return line[len("description:"):].strip()
    return ""


BOUNDARY_OPENERS = [
    "boundary against", "not for", "this is the one skill",
    "this skill only", "this is the only skill",
]


def trigger_clause(description: str) -> str:
    """The half of the description Claude routes on, minus the boundary
    clause that exists to separate two skills rather than to attract either.
    """
    lowered = description.lower()
    idx = lowered.find("use when")
    clause = lowered[idx:] if idx != -1 else lowered
    cut = len(clause)
    for opener in BOUNDARY_OPENERS:
        found = clause.find(opener)
        if found != -1:
            cut = min(cut, found)
    return clause[:cut]


def tokens(clause: str) -> set[str]:
    words = re.findall(r"[a-z]+", clause)
    return {w for w in words if w not in STOP and len(w) > 2}


def overlap(a: set[str], b: set[str]) -> float:
    if not a or not b:
        return 0.0
    return len(a & b) / min(len(a), len(b))


# --- threshold-restatement gate ----------------------------------------------
# Two failures this exists for:
#   1. A skill restating a threshold value as prose. The number then drifts on
#      the next edit and two skills disagree while both look authoritative.
#   2. A skill citing `../references/...` or `../scripts/...` that the install
#      command never copies.

NUMBER_WORDS = {
    "zero": "0", "one": "1", "two": "2", "three": "3", "four": "4",
    "five": "5", "six": "6", "seven": "7", "eight": "8", "nine": "9",
    "ten": "10", "eleven": "11", "twelve": "12",
}


def normalise(text: str) -> str:
    lowered = text.lower()
    lowered = re.sub(r"(?<=\d),(?=\d{3})", "", lowered)
    lowered = lowered.replace("per cent", "%").replace("percent", "%")
    for word, digit in sorted(NUMBER_WORDS.items(), key=lambda kv: -len(kv[0])):
        lowered = re.sub(rf"\b{re.escape(word)}\b", digit, lowered)
    lowered = re.sub(r"(?<=\d)\s+%", "%", lowered)
    lowered = re.sub(r"\s+", " ", lowered)
    return lowered


def value_restated(value: str, normalised: str) -> bool:
    if value[0].isdigit():
        return re.search(r"(?<!\d)" + re.escape(value), normalised) is not None
    return value in normalised


def without_transcripts(text: str) -> str:
    """Drop fenced blocks: a transcript is what a script printed, and the
    script read the number from astra-thresholds.md at run time, so it is not a
    restatement to check against.
    """
    return re.sub(r"```.*?```", " ", text, flags=re.S)


UNITS = (
    r"seconds|redirect hops|px|parameters|parameter|tags|tag|artifacts"
)


def protected_values(thresholds_text: str) -> dict[str, str]:
    """Every bolded value in the thresholds table that carries a unit.

    Unit-bearing only, deliberately: a bare number cannot be protected
    without firing on unrelated prose elsewhere in the pack.
    """
    protected: dict[str, str] = {}
    for match in re.finditer(
        r"^\|\s*`([a-z_]+\.[a-z_]+)`\s*\|\s*\*\*(.+?)\*\*", thresholds_text, re.M
    ):
        key, value = match.group(1), match.group(2)
        for figure in re.findall(rf"\d[\d,]*(?:\.\d+)?\s*(?:{UNITS})", value):
            protected.setdefault(normalise(figure.strip()), key)
    return protected


def pack_gates(paths: list[Path], root: Path) -> list[str]:
    problems: list[str] = []
    thresholds = root / "references" / "astra-thresholds.md"
    if not thresholds.exists():
        return ["references/astra-thresholds.md is missing; every skill cites it"]

    thresholds_text = thresholds.read_text(encoding="utf-8")
    known_keys = {
        m.group(1)
        for m in re.finditer(r"^\|\s*`([a-z_]+\.[a-z_]+)`\s*\|", thresholds_text, re.M)
    }
    protected = protected_values(thresholds_text)
    if len(protected) < 5:
        problems.append(
            f"only {len(protected)} protected values parsed from the thresholds "
            "table; the bolded-value format has changed and this gate is blind"
        )
    if len(known_keys) < 7:
        problems.append(
            f"only {len(known_keys)} threshold keys parsed from the key column; "
            "this pack defines 7 and the table format may have changed"
        )

    contract = root / "references" / "read-only-contract.md"
    if not contract.exists():
        problems.append("references/read-only-contract.md is missing; every skill quotes it")

    for path in paths:
        text = path.read_text(encoding="utf-8")
        rel = str(path.relative_to(root))

        for cited in set(re.findall(r"`(\.\./[A-Za-z0-9_./-]+)`", text)):
            if not (path.parent / cited).resolve().exists():
                problems.append(f"{rel}: cites {cited} which does not resolve on disk")

        for key in set(re.findall(r"`([a-z_]+\.[a-z_]+)`", text)):
            if key in known_keys:
                continue
            if key.split(".")[-1] in {"py", "md", "csv", "sh", "json"}:
                continue
            problems.append(f"{rel}: cites unknown threshold key `{key}`")

        normalised = normalise(without_transcripts(text))
        for value, owner in protected.items():
            if value_restated(value, normalised):
                problems.append(
                    f"{rel}: restates the value '{value}', which belongs to "
                    f"`{owner}` in references/astra-thresholds.md. Cite the key instead"
                )

        guardrails = section(text, "Guardrails")
        guardrails_lower = guardrails.lower()
        for action in FORBIDDEN_ACTIONS:
            if action not in guardrails_lower:
                problems.append(
                    f"{rel}: Guardrails section never names the forbidden "
                    f"action '{action}'"
                )
        if "read-only-contract.md" not in guardrails:
            problems.append(
                f"{rel}: Guardrails section does not cite "
                "../references/read-only-contract.md"
            )

    required = [root / "AGENTS.md", root / "references" / "read-only-contract.md"]
    optional = [
        root / "README.md",
        root / "CHANGELOG.md",
        *sorted((root / "examples").glob("*.md")),
    ]
    for path in required:
        if not path.exists():
            problems.append(f"{path.name} is missing and the skills cite it")
    for path in [*required, *optional]:
        if not path.exists():
            continue
        text = path.read_text(encoding="utf-8")
        rel = str(path.relative_to(root))
        for key in set(re.findall(r"`([a-z_]+\.[a-z_]+)`", text)):
            if key in known_keys:
                continue
            if key.split(".")[-1] in {"py", "md", "csv", "sh", "json"}:
                continue
            problems.append(f"{rel}: cites unknown threshold key `{key}`")
        for cited in set(re.findall(r"`(\.\./[A-Za-z0-9_./-]+)`", text)):
            if not (path.parent / cited).resolve().exists():
                problems.append(f"{rel}: cites {cited} which does not resolve on disk")
        # Three exemptions, each for a stated reason. CHANGELOG.md: recording
        # a past value is its job. README.md: the document a reader meets
        # before they have any keys to follow. examples/: a worked example
        # exists to put the observation and the threshold side by side.
        exempt = path.name in {"CHANGELOG.md", "README.md"} or path.parent.name == "examples"
        if not exempt:
            normalised = normalise(without_transcripts(text))
            for value, owner in protected.items():
                if value_restated(value, normalised):
                    problems.append(
                        f"{rel}: restates the value '{value}', which belongs to "
                        f"`{owner}` in references/astra-thresholds.md. Cite the key instead"
                    )

    cited: set[str] = set()
    for path in [*paths, root / "AGENTS.md", root / "README.md"]:
        if path.exists():
            cited |= set(re.findall(r"`([a-z_]+\.[a-z_]+)`", path.read_text(encoding="utf-8")))
    for key in sorted(known_keys - cited):
        problems.append(
            f"references/astra-thresholds.md defines `{key}` and no skill, AGENTS.md "
            "or README.md cites it. Wire it in or delete it"
        )

    return problems


def main() -> int:
    errors: list[str] = []
    descriptions: dict[str, str] = {}
    triggers: dict[str, set[str]] = {}

    paths = sorted(ROOT.glob("*-astra/SKILL.md"))
    if len(paths) != 12:
        errors.append(
            f"found {len(paths)} *-astra/SKILL.md files; this pack ships exactly 12"
        )

    for path in paths:
        text = path.read_text(encoding="utf-8")
        rel = str(path.relative_to(ROOT))
        slug = path.parent.name

        for token in PLACEHOLDERS:
            if token in text:
                errors.append(f"{rel}: placeholder token: {token}")

        positions = []
        for heading in REQUIRED_SECTIONS:
            idx = text.find(heading)
            if idx == -1:
                errors.append(f"{rel}: missing section: {heading}")
            else:
                positions.append((idx, heading))
        ordered = [h for _, h in sorted(positions)]
        expected = [h for h in REQUIRED_SECTIONS if h in ordered]
        if ordered != expected:
            errors.append(
                f"{rel}: sections out of order: {' then '.join(h[3:] for h in ordered)}"
            )

        description = description_of(text)
        if not description:
            errors.append(f"{rel}: no description in frontmatter")
        else:
            if "Use when" not in description:
                errors.append(f"{rel}: description needs an activation phrase with 'Use when'")
            descriptions[slug] = description
            triggers[slug] = tokens(trigger_clause(description))

        name_match = re.search(r"^name:\s*(\S+)", text, re.M)
        if name_match and name_match.group(1) != slug:
            errors.append(
                f"{rel}: frontmatter name '{name_match.group(1)}' does not match folder '{slug}'"
            )
        if not slug.endswith("-astra"):
            errors.append(f"{rel}: folder name does not carry the pack's '-astra' suffix")

        steps = re.findall(r"^\d+\.\s+", section(text, "Browser workflow"), re.M)
        if len(steps) < MIN_WORKFLOW_STEPS:
            errors.append(
                f"{rel}: browser workflow has {len(steps)} steps, needs {MIN_WORKFLOW_STEPS}"
            )

        example = section(text, "Practical example")
        if not re.search(r"\d", example):
            errors.append(
                f"{rel}: practical example contains no number. An example without data "
                "teaches the model to answer without data"
            )
        if ILLUSTRATIVE_DISCLAIMER not in example:
            errors.append(
                f"{rel}: practical example is missing the required disclaimer "
                f"sentence: {ILLUSTRATIVE_DISCLAIMER!r}"
            )
        example_lower = example.lower()
        if not any(marker in example_lower for marker in REFUSAL_MARKERS):
            errors.append(
                f"{rel}: practical example never declines anything. It must show what "
                "the skill refuses to conclude from the input given"
            )
        elif not re.search(r"`[a-z_]+\.[a-z_]+`", example):
            errors.append(
                f"{rel}: practical example uses refusal language but cites no threshold "
                "key. A refusal has to name the rule it refuses under"
            )
        for phrase in FALSE_REFUSALS:
            if phrase in example_lower:
                errors.append(
                    f"{rel}: practical example asserts completeness ({phrase!r}). "
                    "No answer in this pack knows that nothing is missing"
                )

        if len(text.split()) < MIN_WORDS:
            errors.append(f"{rel}: SKILL.md is too short to be useful")

    seen: dict[str, str] = {}
    for slug, description in descriptions.items():
        key = re.sub(r"[^a-z ]", "", description.lower())
        if key in seen:
            errors.append(
                f"{slug}: description is identical to {seen[key]}. This is the defect "
                "that made routing arbitrary once already"
            )
        seen[key] = slug

    for a, b in combinations(sorted(triggers), 2):
        score = overlap(triggers[a], triggers[b])
        if score > TRIGGER_OVERLAP_LIMIT:
            errors.append(
                f"{a} and {b}: trigger clauses overlap {score:.0%} "
                f"(limit {TRIGGER_OVERLAP_LIMIT:.0%}). Claude would be guessing between "
                "them; give at least one a boundary clause naming the other"
            )

    errors.extend(pack_gates(paths, ROOT))

    if errors:
        print("\n".join(errors))
        print(f"\n{len(errors)} problem(s) across {len(paths)} skills")
        return 1
    print(f"OK: {len(paths)} skills passed validation")
    return 0


if __name__ == "__main__":
    sys.exit(main())
