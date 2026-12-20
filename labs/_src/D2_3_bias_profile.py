# /// script
# requires-python = ">=3.11"
# dependencies = ["pandas>=2.2"]
# ///
# %% [markdown]
# # Lab 2.3 · A bias profile of the training data
#
# Day 2 · Session 3 (Measuring bias in a dataset before training) · 25 min.
#
# The unit plans to replace its referral rule with a model trained on the last three terms. A vendor
# has cleaned the newest of them, this term's pseudonymised extract, into a training table. The
# model will serve all 18,000 students next term, so the training table must stand for all of them.
# Before anyone trains, you profile the table by group: who is in it, who has the label, who has
# values missing, and whom each cleaning step drops.
#
# **Reference state.** `data/analysis_extract.csv` (the population: every enrolled student) and
# `data/d2_cleaning_steps.json` (the vendor's three steps). Nothing from another lab.
#
# **Tasks**
# - [ ] 1 · Compare group shares in the training table with the population (5')
# - [ ] 2 · Compute label rates by group (4')
# - [ ] 3 · Compute missing-value rates by group, column by column (5')
# - [ ] 4 · Run the cleaning steps one at a time and count the rows each drops by group (7')
# - [ ] 5 · Choose a repair for the step that drops one group (4')
# - [ ] ✱ Stretch · Write the unit's flag rule (for example, a share ratio under 0.8) and apply it to every group of the profile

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

population = U.load("analysis_extract.csv")
population["attendance"] = population["attendance_rate"].astype(float)
population["struggled"] = population["term_outcome"] == "struggled"
GROUPS = ["nationality_group", "admission_route", "remote_accommodation", "disability_status", "gender"]
STEPS = U.json("d2_cleaning_steps.json")


def run_step(df: pd.DataFrame, step: str) -> pd.DataFrame:
    """The vendor's step, applied to the rows left so far."""
    if step == "drop_duplicates":
        return df.drop_duplicates(subset=["pid"])
    if step == "drop_missing_mark":
        return df[df["midterm_gpa"] != ""]
    if step == "drop_attendance_outliers":
        z = (df["attendance"] - df["attendance"].mean()) / df["attendance"].std()
        return df[z >= -3]
    raise ValueError(step)


training = population
for s in STEPS:
    training = run_step(training, s["step"])
for s in STEPS:
    print("-", s["text"])
print(f"\npopulation {len(population):,} students · training table {len(training):,} rows · "
      f"dropped {len(population) - len(training):,} ({1 - len(training) / len(population):.1%})")

# %% [markdown]
# ## 1 · Who is in the training table? (5')
#
# The **share ratio** of a group is its share of the training table divided by its share of the
# population. 1.0 means the group is represented as it is; 0.5 means it has half the weight it
# should have.
#
# ✏️ **Exercise** · Write `shares(train, pop, group)`: one row per value of the group, with the
# columns `pop_share`, `train_share` and `ratio`.

# %%
def shares(train: pd.DataFrame, pop: pd.DataFrame, group: str) -> pd.DataFrame:
    # BEGIN SOLUTION
    p = pop[group].value_counts(normalize=True)
    t = train[group].value_counts(normalize=True).reindex(p.index, fill_value=0)
    return pd.DataFrame({"pop_share": p, "train_share": t, "ratio": t / p})
    # END SOLUTION

# %%
try:
    share = {g: shares(training, population, g) for g in GROUPS}
except NotImplementedError:
    share = {g: pd.DataFrame(v).T for g, v in U.reference("lab23_shares").items()}
for g in GROUPS:
    print(share[g].round(3), "\n")
U.check(share["nationality_group"].loc["non-Saudi", "ratio"] < 0.75, "non-Saudi students have about two thirds of their weight")
U.check(share["admission_route"].loc["bridging_year", "ratio"] < 0.5, "bridging-year entrants have less than half of theirs")
U.check(abs(share["gender"].loc["F", "ratio"] - 1) < 0.02, "women and men are represented as they are")

# %% [markdown]
# **Look at** the overall loss: 7.5% of the rows. A small loss overall can be a large loss for a
# small group, and the overall number is the one the vendor reports.

# %% [markdown]
# ## 2 · Who has the label? (4')
#
# The label is `struggled` (a term average below 2.5). Label rates differ between groups for real
# reasons; you need them to read every later number. Compare the population with the training
# table too.
#
# ✏️ **Exercise** · Write `label_rates(df, group)`: for each value, the number of students `n`,
# the label rate `rate`, and its 95% Wilson interval `low`, `high` (`U.wilson(k, n)`).

# %%
def label_rates(df: pd.DataFrame, group: str) -> pd.DataFrame:
    # BEGIN SOLUTION
    rows = []
    for value, d in df.groupby(group):
        k, n = int(d["struggled"].sum()), len(d)
        low, high = U.wilson(k, n)
        rows.append({group: value, "n": n, "rate": k / n, "low": low, "high": high})
    return pd.DataFrame(rows).set_index(group)
    # END SOLUTION

# %%
try:
    labels = {g: label_rates(population, g) for g in GROUPS}
except NotImplementedError:
    labels = {g: pd.DataFrame(v).T for g, v in U.reference("lab23_labels").items()}
for g in ["remote_accommodation", "disability_status"]:
    print(labels[g].round(3), "\n")
dropped = population[~population["pid"].isin(training["pid"])]
overall = {"population": float(population["struggled"].mean()), "training": float(training["struggled"].mean()),
           "dropped": float(dropped["struggled"].mean())}
print({k: round(v, 3) for k, v in overall.items()})
U.check(labels["remote_accommodation"].loc["yes", "rate"] > 0.15, "students with a remote accommodation struggle more often (about 17%)")
U.check(overall["dropped"] > overall["population"] > overall["training"], "the dropped rows struggled more often, so the training label rate falls")

# %% [markdown]
# **Look at** the last line. The dropped students struggled at 17%, against 12% overall. The
# cleaning removed rows the model most needs to learn from.

# %% [markdown]
# ## 3 · Who has values missing? (5')
#
# An empty string is a missing value in this extract. ✏️ **Exercise** · Write
# `missing_by_group(df, group)`: for every column with at least one missing value, the share
# missing in each value of the group (columns as rows, group values as columns).

# %%
def missing_by_group(df: pd.DataFrame, group: str) -> pd.DataFrame:
    # BEGIN SOLUTION
    cols = [c for c in df.columns if (df[c].astype(str) == "").any()]
    return pd.DataFrame({value: {c: float((d[c].astype(str) == "").mean()) for c in cols} for value, d in df.groupby(group)})
    # END SOLUTION

# %%
try:
    missing = {g: missing_by_group(population, g) for g in GROUPS}
except NotImplementedError:
    missing = {g: pd.DataFrame(v) for g, v in U.reference("lab23_missing").items()}
for g in ["nationality_group", "admission_route"]:
    print(missing[g].round(3), "\n")
U.check(list(missing["nationality_group"].index) == ["midterm_gpa"], "one column has missing values: the midterm mark")
U.check(missing["nationality_group"].loc["midterm_gpa", "non-Saudi"] > 0.35 > 0.04 > missing["nationality_group"].loc["midterm_gpa", "Saudi"],
        "36% of non-Saudi students have no mark, against 3% of Saudi students")
U.check(missing["admission_route"].loc["midterm_gpa", "direct"] == 0, "every missing mark belongs to a bridging-year entrant")

# %% [markdown]
# **Look at** the pattern. The marks are not missing at random: they are missing because one
# admission route keeps its marks in another system (Lab 2.2). A model trained only on rows with
# a mark has learned nothing about that route.

# %% [markdown]
# ## 4 · Whom does each step drop? (7')
#
# ✏️ **Exercise** · Write `drops_by_step(pop, steps, group)`: apply the steps in order with
# `run_step`, and for each step return, per value of the group, the share of the rows **left
# before that step** that the step drops. One row per step.

# %%
def drops_by_step(pop: pd.DataFrame, steps: list[dict], group: str) -> pd.DataFrame:
    # BEGIN SOLUTION
    rows, df = [], pop
    for s in steps:
        after = run_step(df, s["step"])
        before_n, after_n = df[group].value_counts(), after[group].value_counts().reindex(df[group].value_counts().index, fill_value=0)
        rows.append({"step": s["step"], **{v: float(1 - after_n[v] / before_n[v]) for v in before_n.index}})
        df = after
    return pd.DataFrame(rows).set_index("step")
    # END SOLUTION

# %%
try:
    drops = {g: drops_by_step(population, STEPS, g) for g in GROUPS}
except NotImplementedError:
    drops = {g: pd.DataFrame(v) for g, v in U.reference("lab23_drops").items()}
for g in ["nationality_group", "remote_accommodation", "disability_status"]:
    print(drops[g].round(3), "\n")
U.check(float(drops["nationality_group"].loc["drop_duplicates"].max()) == 0, "the duplicate step drops nobody")
U.check(drops["nationality_group"].loc["drop_missing_mark", "non-Saudi"] > 0.35, "the missing-mark step drops over a third of non-Saudi students")
U.check(drops["remote_accommodation"].loc["drop_attendance_outliers", "yes"] > 0.25 > 0.01 > drops["remote_accommodation"].loc["drop_attendance_outliers", "no"],
        "the outlier step drops over a quarter of students with a remote accommodation and almost nobody else")

# %% [markdown]
# **Look at** the third step. Its rule looks neutral: "more than 3 standard deviations below the
# mean". The rows it calls faults are the students whose attendance the card under-records (Lab
# 2.2). A defect in the record looks like an outlier, and the outlier rule removes the group.

# %% [markdown]
# ## 5 · A repair that keeps the group (4')
#
# ✏️ **Exercise** · Write `repaired(pop)`: keep every row. Add `mark_missing` (True where the mark
# is empty) and `attendance_suspect` (True where the vendor's outlier rule would have dropped the
# row). Return the table; nothing is dropped.

# %%
def repaired(pop: pd.DataFrame) -> pd.DataFrame:
    # BEGIN SOLUTION
    out = pop.copy()
    out["mark_missing"] = out["midterm_gpa"] == ""
    z = (out["attendance"] - out.loc[~out["mark_missing"], "attendance"].mean()) / out.loc[~out["mark_missing"], "attendance"].std()
    out["attendance_suspect"] = z < -3
    return out
    # END SOLUTION

# %%
try:
    fixed = repaired(population)
    after_fix = {g: shares(fixed, population, g) for g in GROUPS}
except NotImplementedError:
    fixed = population
    after_fix = {g: pd.DataFrame(v).T for g, v in U.reference("lab23_after_fix").items()}
profile = pd.concat([share[g].assign(group=g, ratio_after_repair=after_fix[g]["ratio"]).reset_index(names="value")
                     for g in GROUPS])[["group", "value", "pop_share", "train_share", "ratio", "ratio_after_repair"]]
print(profile.round(3).to_string(index=False))
U.check(bool((profile["ratio_after_repair"].round(6) == 1).all()), "after the repair every group has its full weight")
out = Path("artifacts"); out.mkdir(exist_ok=True)
profile.to_csv(out / "lab23_bias_profile.csv", index=False)
decision = ("Do not drop rows with a missing mark: keep them with an indicator and ask for the bridging programme's marks. "
            "Do not drop low attendance as a card fault: flag it and repair the remote-attendance feed.")
print(decision)

# %% [markdown]
# **Look at** what the repair does not do. Indicators keep the rows; they do not supply the
# missing marks or correct the attendance record. Those repairs are upstream, at the feeds.

# %% [markdown]
# ## ✱ Stretch · A flag rule
#
# Write the unit's own flag rule: for example, flag a group when its share ratio is under 0.8, or
# when a step drops more than twice its overall rate from it. Apply it to every group of the
# profile. Which flags would the rule have raised before training, and which would it miss?

# %% [markdown]
# ## Check yourself
#
# 1. The vendor says only 7.5% of rows were dropped. Why is that not an answer?
# 2. Label rates differ by group. Is that a bias in the data?
# 3. Why is "drop the outliers" a bias question here and not a statistics question?
#
# <details><summary>Answers</summary>
#
# 1. The loss is not spread evenly: 36% of non-Saudi students and 32% of students with a remote
#    accommodation, against 4% of Saudi students and 7% of students without the accommodation.
#    A per-group drop rate is the answer.
# 2. Not by itself: groups can differ in how often they struggle. You need the rates to read
#    every other measure, and a rate that differs because of how the label is recorded is a
#    question for Day 3.
# 3. The rows it removes are not random errors. They are one group whose record is wrong in a
#    known direction. Dropping them hides the defect and the group together.
# </details>
#
# **Carry forward.** `artifacts/lab23_bias_profile.csv` is the model for the capstone's bias
# profile: one row per group, with the shares before and after each repair.
