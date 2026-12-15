# /// script
# requires-python = ">=3.11"
# dependencies = ["pandas>=2.2"]
# ///
# %% [markdown]
# # Lab 3.2 · Three terms of retraining
#
# Day 3 · Session 2 (Feedback loops) · 25 min.
#
# In the plan, an advisor records "needed support" only for the students the list sends them.
# Nobody records the need of a student who was not referred. The model is retrained each term on
# those records. You run three terms of that loop for two groups that need support equally often,
# then add a few contacts drawn by lot, which the model never chooses, and run the terms again.
#
# **Reference state.** `data/analysis_extract.csv` (term 1 is the referral rule's real referrals). Nothing from
# another lab.
#
# **The model of the loop, in three lines.** (1) Each group's referrals confirm need as often as
# in term 1. (2) Advisors record need only for referred students. (3) Next term, each group gets a
# share of the 2,040 contacts equal to its share of last term's confirmed needs.
#
# **Tasks**
# - [ ] 1 · Read how labels are recorded after a referral (3')
# - [ ] 2 · Run three terms of retuning on the recorded labels (7')
# - [ ] 3 · Track the referral share and the hidden need by group (6')
# - [ ] 4 · Add referrals drawn by lot and run the three terms again (6')
# - [ ] 5 · State the cost of the lottery and what it reveals (3')
# - [ ] ✱ Stretch · Change the size of the share drawn by lot and find the smallest one that still shows the drift

# %%
import os, sys, subprocess, random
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

ex = U.load("analysis_extract.csv")
ex["group"] = ex["midterm_gpa"].map(lambda v: "no midterm mark" if v == "" else "mark recorded")
ex["need"] = ex["term_outcome"] == "struggled"
ex["referred"] = ex["rule_referred"] == "yes"
CONTACTS = 2040
GROUPS = ["mark recorded", "no midterm mark"]
print(ex.groupby("group").size().to_dict())

# %% [markdown]
# ## 1 · What the records show after term 1 (3')
#
# In term 1 the referral rule referred 2,040 students. An advisor saw each one and recorded whether the student
# needed support. Here a referred student who went on to struggle is a **confirmed** need.
#
# ✏️ **Exercise** · Write `term_one(ex)`: one row per group with `students`, `need` (struggled),
# `referred`, `confirmed` (referred and struggled), `recorded_rate` (confirmed / students: what the
# records say) and `true_rate` (need / students: what is true).

# %%
def term_one(ex: pd.DataFrame) -> pd.DataFrame:
    # BEGIN SOLUTION
    g = ex.groupby("group")
    t = pd.DataFrame({"students": g.size(), "need": g["need"].sum(), "referred": g["referred"].sum(),
                      "confirmed": g.apply(lambda d: int((d["need"] & d["referred"]).sum()), include_groups=False)})
    t["recorded_rate"] = t["confirmed"] / t["students"]
    t["true_rate"] = t["need"] / t["students"]
    return t.loc[GROUPS]
    # END SOLUTION

# %%
try:
    t1 = term_one(ex)
except NotImplementedError:
    t1 = pd.DataFrame(U.reference("lab32_term_one")).T.loc[GROUPS]
print(t1.round(3))
U.check(int(t1["referred"].sum()) == CONTACTS, "2,040 referrals in term 1")
U.check(abs(t1.loc["no midterm mark", "true_rate"] - t1.loc["mark recorded", "true_rate"]) < 0.02,
        "both groups need support about equally often (12 to 13%)")
U.check(t1.loc["no midterm mark", "recorded_rate"] < 0.03, "but the records say under 3% of students without a mark needed support")

# %% [markdown]
# **Look at** `recorded_rate` against `true_rate`. The records are not wrong about anyone they
# describe. They are silent about everyone the rule did not refer, and the rule rarely referred students
# without a midterm mark (Day 2: one of its two conditions cannot fire for them).

# %% [markdown]
# ## 2 · Three terms of retraining on the records (7')
#
# ✏️ **Exercise** · Write `retune(t1, terms)`. Keep each group's **hit rate** from term 1
# (confirmed / referred). For each new term: `contacts` for a group = 2,040 × its share of last
# term's confirmed needs (rounded); `confirmed` = contacts × hit rate (rounded). Return one row per
# term and group with `term`, `group`, `contacts`, `confirmed`, starting with term 1 as it was.

# %%
def retune(t1: pd.DataFrame, terms: int = 3) -> pd.DataFrame:
    # BEGIN SOLUTION
    hit = t1["confirmed"] / t1["referred"]
    contacts = t1["referred"].astype(int).to_dict()
    confirmed = t1["confirmed"].astype(int).to_dict()
    rows = [{"term": 1, "group": g, "contacts": contacts[g], "confirmed": confirmed[g]} for g in GROUPS]
    for term in range(2, terms + 2):
        total = sum(confirmed.values())
        contacts = {g: round(CONTACTS * confirmed[g] / total) for g in GROUPS}
        confirmed = {g: round(contacts[g] * hit[g]) for g in GROUPS}
        rows += [{"term": term, "group": g, "contacts": contacts[g], "confirmed": confirmed[g]} for g in GROUPS]
    return pd.DataFrame(rows)
    # END SOLUTION

# %%
try:
    loop = retune(t1, 3)
except NotImplementedError:
    loop = pd.DataFrame(U.reference("lab32_loop"))
print(loop.pivot(index="term", columns="group", values=["contacts", "confirmed"]))
last = loop[loop["term"] == 4].set_index("group")
U.check(len(loop) == 8, "terms 1 to 4 for two groups")
U.check(last.loc["no midterm mark", "contacts"] < 70, "after three terms of retraining, students without a mark still get fewer than 70 of 2,040 contacts")

# %% [markdown]
# ## 3 · Referral share against need, and the hidden need (6')
#
# ✏️ **Exercise** · Write `track(loop, t1)`: add to each row the group's `contact_share` (of
# 2,040), its `need_share` (of all students in need) and `hidden_need` (students in need whom no
# advisor saw: need minus confirmed).

# %%
def track(loop: pd.DataFrame, t1: pd.DataFrame) -> pd.DataFrame:
    # BEGIN SOLUTION
    out = loop.copy()
    need = t1["need"].astype(int)
    out["contact_share"] = out["contacts"] / out.groupby("term")["contacts"].transform("sum")
    out["need_share"] = out["group"].map(need / need.sum())
    out["hidden_need"] = out["group"].map(need) - out["confirmed"]
    return out
    # END SOLUTION

# %%
try:
    tr = track(loop, t1)
except NotImplementedError:
    tr = pd.DataFrame(U.reference("lab32_track"))
print(tr.round(3).to_string(index=False))
a = tr[tr["group"] == "no midterm mark"].set_index("term")
U.check(bool((a["contact_share"] < a["need_share"] / 2).all()), "in every term, students without a mark get less than half the contacts their need would give them")
U.check(bool((a["hidden_need"] > 100).all()), "every term, more than 100 of them are in need and seen by nobody")

# %% [markdown]
# **Look at** term 4. The loop barely moves: each term's records confirm the last term's choice,
# because they were made by it. Nothing in the data can show that 7% of the need gets 3% of the
# contacts. This is the national guide's feedback loop bias, and it is quiet.

# %% [markdown]
# ## 4 · Add contacts drawn by lot (6')
#
# From term 2, the unit spends 100 contacts on students drawn **by lot**: 50 from each group,
# whatever the model says about them. An advisor checks them the same way, so their need is
# recorded whatever the model would say. The other 1,940 contacts follow the groups' **estimated
# need**: students × the need rate measured in all the lottery draws so far.
#
# ✏️ **Exercise** · Complete `with_lottery(ex, t1, terms, per_group, seed)`. The draw is written for
# you; write the allocation and the counts.

# %%
def with_lottery(ex: pd.DataFrame, t1: pd.DataFrame, terms: int = 3, per_group: int = 50, seed: int = 32) -> pd.DataFrame:
    rng = random.Random(seed)
    hit = t1["confirmed"] / t1["referred"]
    students = t1["students"].astype(int)
    need_flags = {g: ex.loc[ex["group"] == g, "need"].tolist() for g in GROUPS}
    drawn = {g: [0, 0] for g in GROUPS}                    # students drawn, found in need
    confirmed = t1["confirmed"].astype(int).to_dict()
    rows = [{"term": 1, "group": g, "contacts": int(t1.loc[g, "referred"]), "confirmed": confirmed[g],
             "lottery_found": 0, "estimate": None, "low": None, "high": None} for g in GROUPS]
    targeted_total = CONTACTS - per_group * len(GROUPS)
    for term in range(2, terms + 2):
        # BEGIN SOLUTION
        if all(n for n, _ in drawn.values()):
            est = {g: drawn[g][1] / drawn[g][0] for g in GROUPS}
            weight = {g: students[g] * est[g] for g in GROUPS}
        else:                                              # no lottery yet: last term's confirmed needs
            weight = dict(confirmed)
        total = sum(weight.values())
        contacts = {g: round(targeted_total * weight[g] / total) for g in GROUPS}
        confirmed = {g: round(contacts[g] * hit[g]) for g in GROUPS}
        # END SOLUTION
        found = {}
        for g in GROUPS:
            pick = rng.sample(range(len(need_flags[g])), per_group)
            found[g] = sum(need_flags[g][i] for i in pick)
            drawn[g][0] += per_group
            drawn[g][1] += found[g]
        for g in GROUPS:
            lo, hi = U.wilson(drawn[g][1], drawn[g][0])
            rows.append({"term": term, "group": g, "contacts": contacts[g] + per_group, "confirmed": confirmed[g],
                         "lottery_found": found[g], "estimate": drawn[g][1] / drawn[g][0], "low": lo, "high": hi})
    return pd.DataFrame(rows)

# %%
try:
    lot = with_lottery(ex, t1, 3, 50)
except NotImplementedError:
    lot = pd.DataFrame(U.reference("lab32_lottery"))
print(lot.round(3).to_string(index=False))
a4 = lot[(lot["group"] == "no midterm mark") & (lot["term"] == 4)].iloc[0]
U.check(a4["low"] > t1.loc["no midterm mark", "recorded_rate"], "the lottery's interval for students without a mark lies above what the records said")
U.check(a4["contacts"] > 2 * last.loc["no midterm mark", "contacts"], "with the lottery, students without a mark get more than twice the contacts by term 4")

# %% [markdown]
# **Look at** the `estimate` column for students without a mark, and its interval. Fifty draws a
# term is a small sample, and the interval is wide. It is still enough to show that the records'
# 2% was never their need.

# %% [markdown]
# ## 5 · What the lottery costs and what it buys (3')
#
# ✏️ **Exercise** · Fill `lottery_cost`: per term, how many students in need the 100 lottery
# contacts reach, how many the same 100 contacts would reach on the list (at the mark-recorded
# group's hit rate), the difference, and one sentence on what the lottery reveals.

# %%
def lottery_cost(lot: pd.DataFrame, t1: pd.DataFrame) -> dict:
    # BEGIN SOLUTION
    found = lot[lot["term"] > 1].groupby("term")["lottery_found"].sum().mean()
    on_list = 100 * t1.loc["mark recorded", "confirmed"] / t1.loc["mark recorded", "referred"]
    return {"lottery_finds_per_term": round(float(found), 1), "list_would_find": round(float(on_list), 1),
            "cost_per_term": round(float(on_list - found), 1),
            "reveals": "The need of students the list never chooses: those without a midterm mark need support as often as the others, not the 2% the records showed."}
    # END SOLUTION

# %%
try:
    cost = lottery_cost(lot, t1)
except NotImplementedError:
    cost = U.reference("lab32_cost")
print(cost)
U.check(30 < cost["cost_per_term"] < 60, "the lottery costs about 30 to 60 reached students a term, and the cost is stated")
out = Path("artifacts"); out.mkdir(exist_ok=True)
lot.to_csv(out / "lab32_lottery.csv", index=False)

# %% [markdown]
# ## ✱ Stretch · How small can the lottery be?
#
# Run `with_lottery` with `per_group` of 10, 20 and 30. For each, does the interval of the
# no-mark group still lie above the records' 2%, and does its share of contacts still rise? Try two
# seeds for the smallest size before you trust it.

# %% [markdown]
# ## Check yourself
#
# 1. The records were correct about every student they described. Where is the bias?
# 2. Why does the loop barely move instead of correcting itself?
# 3. Retraining on the term outcome is recorded for every student. Is that loop-free?
#
# <details><summary>Answers</summary>
#
# 1. In who gets described at all. Need is recorded only where the system sent an advisor, so the
#    unrecorded students count as "no need" by default.
# 2. Each term's confirmed needs follow last term's contacts. A group that gets few contacts
#    confirms few needs, which earns it few contacts again.
# 3. No. Referred students who are helped often pass, so support that works makes their referral
#    look unnecessary and teaches the model to refer students like them less.
# </details>
#
# **Carry forward.** The lottery is a measure the impact assessment can promise (Lab 3.4).
