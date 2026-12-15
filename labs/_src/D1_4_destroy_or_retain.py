# /// script
# requires-python = ">=3.11"
# dependencies = ["pandas>=2.2"]
# ///
# %% [markdown]
# # Lab 1.4 · Twelve copies, three verdicts
#
# Day 1 · Session 4 (Destroy or retain) · 25 min.
#
# The evaluation report on the unit's referral rule was approved. The purpose is met, so the data that served it must go,
# unless a rule says to keep it. The unit's inventory lists twelve copies. The project folder holds
# more. You give each copy a verdict, find the copies nobody listed, write a destruction log a
# reviewer can check, and work out when the last identifying copy is gone.
#
# **Reference state.** `data/d1_copies.csv` (the inventory), `data/d1_retention_rules.json` (the unit's
# rules, fictional) and `data/d1_project_folder.csv` (a listing of the folders, not real files).
# Nothing from another lab.
#
# **Tasks**
# - [ ] 1 · Read the inventory of copies and the retention rules (4')
# - [ ] 2 · Give each copy a verdict with its reason (8')
# - [ ] 3 · Find the copies the inventory missed in the project folder (5')
# - [ ] 4 · Write the destruction log (5')
# - [ ] 5 · Compute the date the last identifying copy goes (3')
# - [ ] ✱ Stretch · A student's appeal reaches a court: decide which copies the case puts on hold and until when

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

import datetime as dt
import pandas as pd
import university as U

copies = U.load("d1_copies.csv")
rules = U.json("d1_retention_rules.json")
folder = U.load("d1_project_folder.csv")

# %% [markdown]
# ## 1 · The inventory and the rules (4')

# %%
print(f"Report approved {rules['report_approved']}.")
for k, v in rules["rules"].items():
    print(f"  {k}: {v}")
pd.set_option("display.max_colwidth", 70)
copies[["copy", "description", "place", "holds", "made_for", "made_on"]]

# %% [markdown]
# The law gives three outcomes. Data no longer needed for its purpose is destroyed. Data that a legal
# basis requires the controller to keep is kept for that period, then destroyed. Data that contains
# nothing that could identify a person may be kept.

# %% [markdown]
# ## 2 · A verdict for each copy (8')
#
# ✏️ **Exercise** · Fill `verdicts()`: for each copy, `(verdict, rule)` where the verdict is one of
# `VERDICTS` and the rule is the letter in `rules["rules"]` that decides it.

# %%
VERDICTS = ["destroy", "retain for a set period", "keep: identifies nobody"]

def verdicts() -> dict[str, tuple[str, str]]:
    # BEGIN SOLUTION
    return {
        "C01": ("destroy", "W"), "C02": ("destroy", "W"), "C03": ("destroy", "W"), "C04": ("destroy", "W"),
        "C05": ("retain for a set period", "S"), "C06": ("destroy", "D"), "C07": ("destroy", "D"),
        "C08": ("retain for a set period", "Q"), "C09": ("keep: identifies nobody", "L"),
        "C10": ("keep: identifies nobody", "P"), "C11": ("keep: identifies nobody", "P"), "C12": ("destroy", "B"),
    }
    # END SOLUTION

# %%
try:
    verdict = verdicts()
except NotImplementedError:
    verdict = {k: tuple(v) for k, v in U.reference("lab14_verdicts").items()}
table = copies[["copy", "description", "holds"]].assign(
    verdict=copies["copy"].map(lambda c: verdict[c][0]), rule=copies["copy"].map(lambda c: verdict[c][1]))
U.check(set(verdict) == set(copies["copy"]) and all(v in VERDICTS for v, _ in verdict.values()), "twelve copies, each with a verdict")
U.check(table["verdict"].value_counts().to_dict() == {"destroy": 7, "keep: identifies nobody": 3, "retain for a set period": 2},
        "seven to destroy, two to retain, three to keep")
U.check(verdict["C05"][0] != "destroy", "the worklist belongs to the advising record, kept under the records schedule")
table

# %% [markdown]
# **Look at** C06 and C07. The unit cannot delete files another office holds. Its duty is to ask the
# recipient to destroy them, and to record the answer.

# %% [markdown]
# ## 3 · The copies nobody listed (5')
#
# The listing covers the project folder on the unit drive and the Downloads folder of the analyst's
# laptop. A file is a copy of student data if its header has an identifier (`student_id`, `pid` or
# `pid_b`) or if it is a notebook that prints rows.
#
# ✏️ **Exercise** · Write `missed(folder, copies)`: the listing's rows that hold student data and whose
# path appears in no copy's `place`.

# %%
IDENTIFIERS = {"student_id", "pid", "pid_b"}

def missed(folder: pd.DataFrame, copies: pd.DataFrame) -> pd.DataFrame:
    # BEGIN SOLUTION
    places = " | ".join(copies["place"])
    holds = folder.apply(lambda r: bool(IDENTIFIERS & set(r["header"].split(","))) or int(r["printed_rows"]) > 0, axis=1)
    listed = folder["path"].map(lambda p: p in places)
    return folder[holds & ~listed].reset_index(drop=True)
    # END SOLUTION

# %%
try:
    extra = missed(folder, copies)
except NotImplementedError:
    extra = folder[folder["path"].isin(U.reference("lab14_missed"))].reset_index(drop=True)
U.check(len(extra) == 4, "four copies the inventory missed")
U.check("referral_eval/scratch/merge_debug.csv" in set(extra["path"]), "including a table that links student numbers to pseudonyms")
extra[["path", "modified", "header", "printed_rows"]]

# %% [markdown]
# **Look at** `merge_debug.csv`. It pairs each student number with the project pseudonym: a copy of
# the key's output, sitting in a scratch folder. Of all the copies, it is the one that most needs to go.

# %% [markdown]
# ## 4 · The destruction log (5')
#
# A reviewer should be able to check each line: what goes, under which rule, by when, how, and who
# confirms it.
#
# ✏️ **Exercise** · Write `destruction_log(verdict, extra)`: one row per copy to destroy (the seven
# inventory copies and the four missed ones) with `item`, `rule`, `due`, `how` and `confirmed_by`
# (left empty). Working files and disclosed copies are due 30 days after approval; the backup is due
# 90 days after that.

# %%
APPROVED = dt.date.fromisoformat(rules["report_approved"])
HOW = {"W": "delete the file", "D": "ask the recipient to destroy it and confirm in writing",
       "B": "no edit: the files age out of the nightly backups"}

def destruction_log(verdict: dict, extra: pd.DataFrame) -> pd.DataFrame:
    # BEGIN SOLUTION
    due = APPROVED + dt.timedelta(days=rules["working_days"])
    rows = []
    for c, (v, rule) in verdict.items():
        if v == "destroy":
            when = due + dt.timedelta(days=rules["backup_days"]) if rule == "B" else due
            rows.append({"item": c, "rule": rule, "due": str(when), "how": HOW[rule], "confirmed_by": ""})
    for p in extra["path"]:
        rows.append({"item": p, "rule": "W", "due": str(due), "how": HOW["W"], "confirmed_by": ""})
    return pd.DataFrame(rows)
    # END SOLUTION

# %%
try:
    dlog = destruction_log(verdict, extra)
except NotImplementedError:
    dlog = U.table(U.reference("lab14_log"))
U.check(len(dlog) == 11, "seven inventory copies and four missed ones")
U.check(set(dlog.loc[dlog["rule"] != "B", "due"]) == {"2027-01-09"}, "working files and disclosed copies are due 30 days after approval")
out = Path("artifacts"); out.mkdir(exist_ok=True)
dlog.to_csv(out / "lab14_destruction_log.csv", index=False)
dlog

# %% [markdown]
# ## 5 · When is the last identifying copy gone? (3')
#
# ✏️ **Exercise** · Write `last_copy_gone(dlog)`: the latest `due` date in the log.

# %%
def last_copy_gone(dlog: pd.DataFrame) -> str:
    # BEGIN SOLUTION
    return max(dlog["due"])
    # END SOLUTION

# %%
try:
    last = last_copy_gone(dlog)
except NotImplementedError:
    last = U.reference("lab14_last")["date"]
U.check(last == "2027-04-09", "the backups hold the destroyed files until 9 April 2027")
print(f"The last destroyed copy leaves the backups on {last}. Two copies stay on purpose: "
      "the worklist under the records schedule and the request log for 5 years.")

# %% [markdown]
# **Look at** the gap between approval and the last date: four months. "We deleted it" on the day of
# approval would have been untrue for most of that time. The log says what is true and when.

# %% [markdown]
# ## ✱ Stretch · An appeal reaches a court
#
# A referred student appeals a decision about their studies and the case reaches a court. Which copies
# are closely related to the case? Put them on hold, say until when, and add the hold to the log.

# %% [markdown]
# ## Check yourself
#
# 1. The report is approved. Why is the analysis extract destroyed but the released table kept?
# 2. The bridging office still has its copy. Whose duty is it, and what does the unit do?
# 3. Why is the request log kept although it names students?
#
# <details><summary>Answers</summary>
#
# 1. The extract was needed only for the evaluation, which is done. The released table holds checked
#    aggregates that identify nobody, and such data may be kept.
# 2. The unit disclosed it, so the unit notifies the office, asks it to destroy the copy, and records
#    the confirmation.
# 3. A rule requires it to be kept for a set period: the records of requests show the rights were
#    answered. After that period it is destroyed too.
# </details>
#
# **Carry forward.** The destruction log is the last section of the capstone's rights log.
