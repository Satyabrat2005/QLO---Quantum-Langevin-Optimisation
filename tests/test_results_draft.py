"""Phase 8: every number in the drafts written for the manuscript traces to a committed file.

Drafts: the B1-B4 results (Shravan section 8 item 2) and the Section 2.4 note on the normal and Skellam
approximations (task list of 25 November 2026). Each draft has a ledger CSV next to it."""

from __future__ import annotations

import csv
import re
from pathlib import Path

import pandas as pd
import pytest

ROOT = Path(__file__).resolve().parents[1]
DRAFTS = ("results_b1_b4", "sec2_4_approximations")   # paper/drafts/<name>.tex with ledger <name>_numbers.csv
DIR = ROOT / "paper" / "drafts"
# decimals (0.376, 1.75) and comma-grouped counts (6,740,000); bare small integers are structure (n, depth, seeds)
NUMBER = re.compile(r"(?<![\w.])\d{1,3}(?:,\d{3})+(?:\.\d+)?|(?<![\w.,])\d+\.\d+")


def _ledger(name: str) -> list[dict]:
    with open(DIR / f"{name}_numbers.csv", encoding="utf-8", newline="") as f:
        return list(csv.DictReader(f))


def _draft_numbers(name: str) -> set[str]:
    text = "\n".join(l for l in (DIR / f"{name}.tex").read_text(encoding="utf-8").splitlines() if not l.lstrip().startswith("%"))
    text = re.sub(r"\\(?:label|ref)\{[^}]*\}", "", text)
    text = re.sub(r"(?<=\d)\\,(?=\d{3})", ",", text)                     # IOP thin-space separators: 25\,000 -> 25,000
    return set(NUMBER.findall(text))


@pytest.mark.parametrize("name", DRAFTS)
def test_every_number_in_the_draft_has_a_source(name):
    missing = _draft_numbers(name) - {r["token"] for r in _ledger(name)}
    assert not missing, f"numbers without a ledger row: {sorted(missing)}"


@pytest.mark.parametrize("name", DRAFTS)
def test_ledger_has_no_stale_rows(name):
    stale = {r["token"] for r in _ledger(name)} - _draft_numbers(name)
    assert not stale, f"ledger rows for numbers no longer in the draft: {sorted(stale)}"


@pytest.mark.parametrize("name", DRAFTS)
def test_text_sources_contain_the_quoted_number(name):
    for r in (r for r in _ledger(name) if r["kind"] == "text"):
        src = (ROOT / r["source"]).read_text(encoding="utf-8").replace("\r\n", "\n")
        assert r["locator"] in src, (r["token"], r["source"], r["locator"])
        assert r["token"] in r["locator"], (r["token"], r["locator"])


@pytest.mark.parametrize("name", DRAFTS)
def test_csv_sources_reproduce_the_number(name):
    # locator: query|column|agg|digits[|scale]; scale turns a fraction into a percentage (100)
    for r in (r for r in _ledger(name) if r["kind"] == "csv"):
        query, column, agg, digits, *scale = r["locator"].split("|")
        rows = pd.read_csv(ROOT / r["source"]).query(query)[column]
        assert len(rows) and (agg != "value" or len(rows) == 1), (r["token"], r["locator"], len(rows))
        v = {"min": rows.min(), "max": rows.max(), "value": rows.iloc[0]}[agg] * float(scale[0] if scale else 1)
        assert f"{v:.{int(digits)}f}" == r["token"], (r["token"], r["locator"], v)
