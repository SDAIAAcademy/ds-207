# /// script
# requires-python = ">=3.11"
# dependencies = ["pandas>=2.2"]
# ///
# %% [markdown]
# # Lab 1.3 · Thirty-seven withdrawals
#
# Day 1 · Session 3 (Withdrawal: what stops, what stays) · 25 min.
#
# In October the Student Success Unit of a public university (the case organisation) ran an optional
# wellbeing survey. Students gave explicit consent on the form,
# and the answers were joined to the evaluation's extract through the project pseudonym. The first
# results were published inside the university. Then 37 respondents withdrew their consent. You sort
# the study's files by legal basis, take the withdrawn students out, decide what happens to the
# published numbers, and log it all.
#
# **Reference state.** `data/d1_study_files.json`, `data/d1_survey_responses.csv`,
# `data/d1_withdrawals.csv`, `data/d1_counselling_contacts.csv`, `data/d1_wellbeing_report.json` and
# `data/analysis_extract.csv`. Nothing from another lab.
#
# **Tasks**
# - [ ] 1 · Sort the study's files by their legal basis (4')
# - [ ] 2 · Remove the withdrawn students from the consent-based files and rerun the analysis (7')
# - [ ] 3 · Decide which released numbers stay and which change at the next refresh (6')
# - [ ] 4 · List the recipients to notify and the destruction requests to send (4')
# - [ ] 5 · Log the withdrawals with their dates (4')
# - [ ] ✱ Stretch · One withdrawing student is also in the registry extract used to evaluate the referral rule: decide what the withdrawal changes there

# %%
import os, sys, subprocess
from pathlib import Path

IN_COLAB = "google.colab" in sys.modules
if IN_COLAB:
    REPO_URL = "https://github.com/SDAIAAcademy/ds-207.git"
    if not Path("/content/ds-207").exists():
        subprocess.run(["git", "clone", "-q", REPO_URL, "/content/ds-207"], check=True)
    os.chdir("/content/ds-207/labs")
else:
    while not Path("university.py").exists() and Path.cwd() != Path.cwd().parent:
        os.chdir("..")  # solutions/ notebooks run from labs/
sys.path.insert(0, os.getcwd())

import pandas as pd
import university as U

study = U.json("d1_study_files.json")
responses = U.load("d1_survey_responses.csv")
withdrawals = U.load("d1_withdrawals.csv")
contacts = U.load("d1_counselling_contacts.csv")
report = U.json("d1_wellbeing_report.json")
extract = U.load("analysis_extract.csv")
print(f"{len(responses)} respondents, {len(withdrawals)} withdrawals, {len(contacts)} asked to be contacted")

# %% [markdown]
# ## 1 · Sort the files by legal basis (4')
#
# Withdrawal stops the processing that rests on consent. Processing on another basis goes on, and so
# does a file that identifies nobody. A backup follows the files it copies.
#
# ✏️ **Exercise** · Fill `sort_by_basis()`: for each file in `study`, one of the four labels in `BASES`.

# %%
BASES = ["consent", "another legal basis", "identifies nobody", "copies of other files"]
U.table(study)[["file", "what", "holder", "basis_stated"]]

# %%
def sort_by_basis() -> dict[str, str]:
    # BEGIN SOLUTION
    return {
        "d1_survey_responses.csv": "consent",
        "survey_linked": "consent",
        "analysis_extract.csv": "another legal basis",
        "d1_counselling_contacts.csv": "consent",
        "d1_wellbeing_report.json": "identifies nobody",
        "unit drive backup": "copies of other files",
    }
    # END SOLUTION

# %%
try:
    basis = sort_by_basis()
except NotImplementedError:
    basis = U.reference("lab13_bases")
U.check(set(basis) == {f["file"] for f in study} and set(basis.values()) <= set(BASES), "every file has one of the four labels")
U.check(basis["analysis_extract.csv"] == "another legal basis", "the registry extract does not rest on the survey's consent")
U.check(basis["survey_linked"] == "consent", "a file made from consent-based answers inherits their basis")
consent_files = sorted(f for f, b in basis.items() if b == "consent")
print("consent-based:", consent_files)

# %% [markdown]
# **Look at** `survey_linked`. Its registry columns came from the extract, but each of its rows exists
# only because a student answered the survey. When the answer goes, the joined row goes with it.

# %% [markdown]
# ## 2 · Remove the withdrawn students and rerun (7')
#
# Consent was the only basis for the survey answers, so the withdrawn students' answers are destroyed,
# not only skipped. Here you build the kept table; in the real folder you would rewrite the file.
#
# ✏️ **Exercise** · Write `remove_withdrawn(responses, withdrawals)`: the responses without the
# withdrawn respondents. The cell after it links the rest to the extract and reruns the summary.

# %%
def remove_withdrawn(responses: pd.DataFrame, withdrawals: pd.DataFrame) -> pd.DataFrame:
    # BEGIN SOLUTION
    return responses[~responses["respondent_id"].isin(withdrawals["respondent_id"])].reset_index(drop=True)
    # END SOLUTION

# %%
def summarise(linked: pd.DataFrame) -> dict:
    """The report's figures: mean wellbeing by referral and the share with high stress by college."""
    score = linked["wellbeing_score"].astype(int)
    out = {"respondents": len(linked), "wellbeing_by_referral": {}, "high_stress_by_college": {}}
    for flag, name in (("yes", "referred"), ("no", "not referred")):
        g = score[linked["rule_referred"] == flag]
        out["wellbeing_by_referral"][name] = {"n": int(len(g)), "mean": round(float(g.mean()), 2)}
    for college in report["high_stress_by_college"]:
        g = linked[linked["college"] == college]
        out["high_stress_by_college"][college] = {"n": int(len(g)), "share": round(float((g["high_stress"] == "yes").mean()), 3)}
    return out

try:
    kept = remove_withdrawn(responses, withdrawals)
except NotImplementedError:
    kept = responses[responses["respondent_id"].isin(U.reference("lab13_kept"))].reset_index(drop=True)
survey_linked = kept.merge(extract[["pid", "college", "rule_referred"]], on="pid", how="left")
refresh = summarise(survey_linked)
U.check(len(kept) == 1163, "1,200 respondents less 37 withdrawals leaves 1,163")
U.check(not kept["respondent_id"].isin(withdrawals["respondent_id"]).any(), "no withdrawn respondent is left")
U.check(survey_linked["college"].notna().all(), "every kept answer still links to the extract")
print(refresh["wellbeing_by_referral"])

# %% [markdown]
# ## 3 · What stays and what changes (6')
#
# Withdrawal does not make earlier processing unlawful. The report was published before the first
# withdrawal arrived, so it stays as published. From now on, any new figure is computed without the
# withdrawn students: that is the next refresh.
#
# ✏️ **Exercise** · Write `compare(old, new)`: one row per figure with `figure`, `published`,
# `refresh` and `change` (refresh minus published), for the two means and the six shares.

# %%
first_withdrawal = withdrawals["received"].min()
print(f"report published {report['published']}; first withdrawal {first_withdrawal}")

def compare(old: dict, new: dict) -> pd.DataFrame:
    # BEGIN SOLUTION
    rows = []
    for g in old["wellbeing_by_referral"]:
        a, b = old["wellbeing_by_referral"][g]["mean"], new["wellbeing_by_referral"][g]["mean"]
        rows.append({"figure": f"mean wellbeing, {g}", "published": a, "refresh": b, "change": round(b - a, 3)})
    for g in old["high_stress_by_college"]:
        a, b = old["high_stress_by_college"][g]["share"], new["high_stress_by_college"][g]["share"]
        rows.append({"figure": f"high stress, {g}", "published": a, "refresh": b, "change": round(b - a, 3)})
    return pd.DataFrame(rows)
    # END SOLUTION

# %%
try:
    changes = compare(report, refresh)
except NotImplementedError:
    changes = U.table(U.reference("lab13_compare"))
DECISION = {
    "published report": "stays: it was published before every withdrawal, and withdrawal does not undo earlier lawful processing",
    "next refresh": f"computed on {refresh['respondents']} respondents; it replaces the figures when it is released",
}
U.check(first_withdrawal > report["published"], "every withdrawal arrived after the report was published")
U.check(len(changes) == 8, "two means and six shares")
U.check(changes["change"].abs().max() <= 0.02, "no figure moves by more than 0.02")
changes

# %% [markdown]
# **Look at** the size of the changes. They are small, and that is not the reason the report stays.
# It stays because it was lawful when it was made. A large change would mean a new version at the next
# refresh, with a note on why the figures moved, not a recall of the old one.

# %% [markdown]
# ## 4 · Who to notify (4')
#
# The withdrawing student's data also went somewhere else. The controller tells each party it disclosed
# the data to, and asks them to destroy it.
#
# ✏️ **Exercise** · Write `notices(withdrawals, contacts)`: one notice per recipient that holds rows of
# withdrawn respondents, as `{"to", "rows", "request"}`.

# %%
def notices(withdrawals: pd.DataFrame, contacts: pd.DataFrame) -> list[dict]:
    # BEGIN SOLUTION
    held = contacts[contacts["respondent_id"].isin(withdrawals["respondent_id"])]
    if held.empty:
        return []
    return [{"to": "the counselling service", "rows": int(len(held)),
             "request": "stop using these contact rows and destroy them; confirm when done"}]
    # END SOLUTION

# %%
try:
    sent = notices(withdrawals, contacts)
except NotImplementedError:
    sent = U.reference("lab13_notices")
U.check(len(sent) == 1 and sent[0]["rows"] == 9, "9 withdrawn respondents had asked to be contacted: one notice, 9 rows")
BACKUP_NOTE = "The unit drive backup is not edited: the destroyed answers age out of it on the IT service's 90-day cycle."
print(sent, "\n" + BACKUP_NOTE)

# %% [markdown]
# ## 5 · The withdrawal log (4')
#
# ✏️ **Exercise** · Write `withdrawal_log(withdrawals, contacts)`: one row per withdrawal with
# `respondent_id`, `received`, `channel`, `survey_answers` ("destroyed") and `counselling`
# ("asked to destroy" or "not held").

# %%
def withdrawal_log(withdrawals: pd.DataFrame, contacts: pd.DataFrame) -> pd.DataFrame:
    # BEGIN SOLUTION
    log = withdrawals[["respondent_id", "received", "channel"]].copy()
    log["survey_answers"] = "destroyed"
    log["counselling"] = log["respondent_id"].isin(contacts["respondent_id"]).map({True: "asked to destroy", False: "not held"})
    return log.reset_index(drop=True)
    # END SOLUTION

# %%
try:
    wlog = withdrawal_log(withdrawals, contacts)
except NotImplementedError:
    wlog = U.table(U.reference("lab13_log"))
U.check(len(wlog) == 37, "one line per withdrawal")
U.check((wlog["counselling"] == "asked to destroy").sum() == 9, "the 9 contact rows are tracked")
print(wlog["channel"].value_counts().to_dict())
out = Path("artifacts"); out.mkdir(exist_ok=True)
wlog.to_csv(out / "lab13_withdrawal_log.csv", index=False)
wlog.head()

# %% [markdown]
# **Look at** the channels. Consent was given on an online form; many withdrawals came at the
# advising desk. Withdrawing must be as easy as consenting, or easier, through any available means.
# A desk request counts the day it is made.

# %% [markdown]
# ## ✱ Stretch · The same student in the registry extract
#
# Every respondent also has a row in `analysis_extract.csv`, which feeds the evaluation of the referral rule. Pick one
# withdrawn respondent and decide what changes for that row, and what does not. Write one log line.

# %% [markdown]
# ## Check yourself
#
# 1. A student withdraws a week after the report was published. Is the report withdrawn?
# 2. Why does the same student's row stay in the registry extract?
# 3. The survey used an online form. A student withdraws by telling an advisor. Does that count?
#
# <details><summary>Answers</summary>
#
# 1. No. Withdrawal does not affect processing done before it. The figures change at the next refresh.
# 2. The extract rests on another legal basis, the university's support duties in the privacy notice.
#    Withdrawing consent to the survey does not touch it; only the survey link goes.
# 3. Yes. Withdrawal may be made through any available means, and must be no harder than consent was.
# </details>
#
# **Carry forward.** The withdrawal log joins the request log of Lab 1.2 in the capstone's rights log.
