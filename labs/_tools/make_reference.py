"""Write labs/data/reference/*.json, the results the safety-net cells fall back on.

    cd labs
    uv run python _tools/make_reference.py            # every lab
    uv run python _tools/make_reference.py D1_2       # the labs whose name starts so

Each lab source in _src/ is run with its solutions, as the solution notebook runs, and the
values named below are read from it and saved. Run it after changing a lab or the data.
"""

from __future__ import annotations

import json
import os
import sys
from pathlib import Path

LABS = Path(__file__).resolve().parents[1]
REF = LABS / "data" / "reference"

# lab source -> {reference name: expression evaluated after the lab ran}
REFS = {
    "D1_1_cut_extract": {
        "lab11_decision": "decision", "lab11_note_counts": "counts", "lab11_extract": "{'columns': list(extract.columns)}",
    },
    "D1_2_rights_requests": {
        "lab12_found": "{'rq1': found_a, 'rq2': found_b, 'rq1_ids': {f: list(d[ident]) for f, d in rows_a.items() for ident in [next(c['identifier'] for c in case['copies'] if c['file'] == f)] if len(d)}}",
        "lab12_answer": "answer.to_dict('records')", "lab12_corrected": "{'corrected': corrected, 'notify': notify}",
        "lab12_log": "request_log.to_dict('records')",
    },
    "D1_3_consent_withdrawal": {
        "lab13_bases": "basis", "lab13_kept": "list(kept['respondent_id'])", "lab13_compare": "changes.to_dict('records')",
        "lab13_notices": "sent", "lab13_log": "wlog.to_dict('records')",
    },
    "D1_4_destroy_or_retain": {
        "lab14_verdicts": "verdict", "lab14_missed": "list(extra['path'])", "lab14_log": "dlog.to_dict('records')",
        "lab14_last": "{'date': last}",
    },
    "D2_1_small_cells": {
        "lab21_small": "small", "lab21_leaked": "leaked", "lab21_after": "after",
        "lab21_mask3": "full3.to_dict()", "lab21_redesign": "redesign",
    },
    "D2_2_bias_entry_points": {
        "lab22_points": "points", "lab22_gap": "gap", "lab22_missing": "missing", "lab22_order": "order",
    },
    "D2_3_bias_profile": {
        "lab23_shares": "{g: t.T.to_dict() for g, t in share.items()}",
        "lab23_labels": "{g: t.T.to_dict() for g, t in labels.items()}",
        "lab23_missing": "{g: t.to_dict() for g, t in missing.items()}",
        "lab23_drops": "{g: t.to_dict() for g, t in drops.items()}",
        "lab23_after_fix": "{g: t.T.to_dict() for g, t in after_fix.items()}",
    },
    "D2_4_name_the_bias": {
        "lab24_candidates": "cand", "lab24_designs": "design", "lab24_check_a": "check_a",
        "lab24_check_b": "{' | '.join(k): v for k, v in check_b.items()}", "lab24_conclusions": "concl",
    },
    "D3_1_proxy_target": {
        "lab31_labels": "base", "lab31_cross": "xt", "lab31_misses": "{g: t.to_dict('records') for g, t in miss.items()}",
        "lab31_lists": "{s: t.to_dict('records') for s, t in lists.items()}", "lab31_overall": "overall",
        "lab31_recommendation": "rec",
    },
    "D3_2_feedback_loop": {
        "lab32_term_one": "t1.to_dict('index')", "lab32_loop": "loop.to_dict('records')", "lab32_track": "tr.to_dict('records')",
        "lab32_lottery": "lot.astype(object).where(lot.notna(), None).to_dict('records')", "lab32_cost": "cost",
    },
    "D3_3_review_log": {
        "lab33_setup": "st", "lab33_advisors": "adv.to_dict('index')",
        "lab33_timing": "tm.astype(object).where(tm.notna(), None).to_dict('index')",
        "lab33_seeded": "sc.to_dict('index')", "lab33_verdict": "verdict", "lab33_changes": "ch",
    },
    "D3_4_impact_assessment": {
        "lab34_triggers": "trig", "lab34_elements": "el", "lab34_rated": "rated", "lab34_residual": "res",
        "lab34_reassess": "again", "lab34_capstone": "cap",
    },
}


def run(name: str, wanted: dict[str, str]) -> None:
    src = LABS / "_src" / f"{name}.py"
    ns: dict = {"__name__": "__lab__"}
    cwd = os.getcwd()
    os.chdir(LABS)
    try:
        exec(compile(src.read_text(encoding="utf-8"), str(src), "exec"), ns)
    finally:
        os.chdir(cwd)
    for ref, expr in wanted.items():
        value = eval(expr, ns)
        (REF / f"{ref}.json").write_text(json.dumps(value, ensure_ascii=False, indent=1, default=str) + "\n",
                                         encoding="utf-8", newline="\n")
        print("wrote", ref)


if __name__ == "__main__":
    sys.path.insert(0, str(LABS))
    REF.mkdir(parents=True, exist_ok=True)
    prefixes = sys.argv[1:]
    for name, wanted in REFS.items():
        if not prefixes or any(name.startswith(p) for p in prefixes):
            run(name, wanted)
