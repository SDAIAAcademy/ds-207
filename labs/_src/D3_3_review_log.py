# /// script
# requires-python = ">=3.11"
# dependencies = ["pandas>=2.2"]
# ///
# %% [markdown]
# # Lab 3.3 · Is the review real?
#
# Day 3 · Session 3 (Automation bias and human review) · 25 min.
#
# The impact assessment will say "an advisor reviews every case before contact". The unit ran
# the model for one term in parallel with the referral rule, and twelve advisors reviewed its list: **contact**
# the student or **remove** the case. Before the review is written down as a control, you check
# whether it is one. Some advisors agree with almost everything; you separate those who agree
# because the list is right from those who agree without looking.
#
# **Reference state.** `data/d3_review_log.csv`: 2,136 cases. The unit planted 8 **seeded cases**
# per advisor: a case on the list that should be removed (a graduated student, a duplicate, a
# student on approved leave...). Advisors were not told which cases were seeded. Nothing from
# another lab.
#
# **Tasks**
# - [ ] 1 · Read the review log and how cases reach a reviewer (3')
# - [ ] 2 · Compute agreement and override rates by reviewer (6')
# - [ ] 3 · Compare time per case for agreements and overrides (4')
# - [ ] 4 · Score each reviewer on the seeded cases (7')
# - [ ] 5 · Propose two changes to the review and the measure for each (5')
# - [ ] ✱ Stretch · Estimate how many seeded cases a term needs to tell a 90% catch rate from 60%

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

log = U.load("d3_review_log.csv")
log["seconds"] = log["seconds"].astype(int)
log["agree"] = log["decision"] == "contact"
log["is_seeded"] = log["seeded"] == "yes"
print(len(log), "cases ·", log["advisor"].nunique(), "advisors")
log.head(3)

# %% [markdown]
# ## 1 · How cases reach a reviewer (3')
#
# Each college's cases go to its two advisors. The worklist shows the **score first**
# (`score_shown` is "yes" on every row), then the student's record. A reason is optional.
#
# ✏️ **Exercise** · Fill `setup`: the number of ordinary cases, the number of seeded cases, the
# share of all cases with a reason recorded, and the overall agreement rate on ordinary cases.

# %%
def setup(log: pd.DataFrame) -> dict:
    # BEGIN SOLUTION
    ordinary = log[~log["is_seeded"]]
    return {"ordinary": len(ordinary), "seeded": int(log["is_seeded"].sum()),
            "reason_share": float((log["reason"] != "").mean()), "agreement": float(ordinary["agree"].mean())}
    # END SOLUTION

# %%
try:
    st = setup(log)
except NotImplementedError:
    st = U.reference("lab33_setup")
print(st)
U.check(st["ordinary"] == 2040 and st["seeded"] == 96, "2,040 ordinary cases and 96 seeded cases")
U.check(st["agreement"] > 0.95, "advisors agree with the list on more than 95% of ordinary cases")

# %% [markdown]
# **Look at** the agreement rate. On its own it is a headline, not evidence. It is equally
# consistent with a list that is nearly always right and with advisors who do not check.

# %% [markdown]
# ## 2 · Agreement and override by advisor (6')
#
# ✏️ **Exercise** · Write `by_advisor(log)`: for each advisor, on **ordinary** cases only, the
# number of cases, the agreement rate, the override rate (remove) and the share with a reason.

# %%
def by_advisor(log: pd.DataFrame) -> pd.DataFrame:
    # BEGIN SOLUTION
    o = log[~log["is_seeded"]]
    t = o.groupby("advisor").agg(cases=("agree", "size"), agreement=("agree", "mean"),
                                 with_reason=("reason", lambda r: (r != "").mean()))
    t["override"] = 1 - t["agreement"]
    return t[["cases", "agreement", "override", "with_reason"]]
    # END SOLUTION

# %%
try:
    adv = by_advisor(log)
except NotImplementedError:
    adv = pd.DataFrame(U.reference("lab33_advisors")).T
print(adv.round(3))
never = sorted(adv.index[adv["override"] == 0])
print("advisors who never overrode:", never)
U.check(len(never) == 4, "four advisors never removed an ordinary case")

# %% [markdown]
# ## 3 · Time per case (4')
#
# ✏️ **Exercise** · Write `timing(log)`: for each advisor, the median seconds on ordinary cases
# they agreed with, and the median seconds on cases they overrode (blank if none).

# %%
def timing(log: pd.DataFrame) -> pd.DataFrame:
    # BEGIN SOLUTION
    o = log[~log["is_seeded"]]
    t = o.pivot_table(index="advisor", columns="decision", values="seconds", aggfunc="median")
    return t.rename(columns={"contact": "median_s_agree", "remove": "median_s_override"})
    # END SOLUTION

# %%
try:
    tm = timing(log)
except NotImplementedError:
    tm = pd.DataFrame(U.reference("lab33_timing")).T
print(tm)
fast = sorted(tm.index[tm["median_s_agree"] < 15])
print("advisors with a median under 15 seconds:", fast)
U.check(len(fast) == 3, "three advisors spend a median of under 15 seconds on a case")
U.check(bool((tm["median_s_override"].dropna() > tm.loc[tm["median_s_override"].notna(), "median_s_agree"]).all()),
        "every advisor who overrides takes longer to override than to agree")

# %% [markdown]
# **Look at** the four advisors who never overrode. Three of them spend under 15 seconds on a
# case: too short to read a record. One spends about 40 seconds. Agreement and time alone cannot
# say whether that fourth advisor is careful and the list is right for that college.

# %% [markdown]
# ## 4 · The seeded cases decide (7')
#
# A seeded case should be removed. Catching one takes reading the record. The **catch rate** is the
# share of an advisor's seeded cases they removed.
#
# ✏️ **Exercise** · Write `seeded_score(log)`: for each advisor, seeded cases, caught, catch rate
# and its 95% Wilson interval. Then classify each advisor who never overrode: `"rubber-stamp"` when
# the catch rate is below 50%, `"agrees, and checks"` otherwise.

# %%
def seeded_score(log: pd.DataFrame) -> pd.DataFrame:
    # BEGIN SOLUTION
    s = log[log["is_seeded"]]
    t = s.groupby("advisor").agg(seeded=("agree", "size"), caught=("agree", lambda a: int((~a).sum())))
    t["catch_rate"] = t["caught"] / t["seeded"]
    t[["low", "high"]] = [U.wilson(k, n) for k, n in zip(t["caught"], t["seeded"])]
    return t
    # END SOLUTION


def classify(never: list[str], score: pd.DataFrame) -> dict[str, str]:
    # BEGIN SOLUTION
    return {a: ("rubber-stamp" if score.loc[a, "catch_rate"] < 0.5 else "agrees, and checks") for a in never}
    # END SOLUTION

# %%
try:
    sc = seeded_score(log)
    verdict = classify(never, sc)
except NotImplementedError:
    sc = pd.DataFrame(U.reference("lab33_seeded")).T
    verdict = U.reference("lab33_verdict")
print(sc.round(2))
print(verdict)
stampers = sorted(a for a, v in verdict.items() if v == "rubber-stamp")
others = sc.drop(index=stampers)
print(f"rubber-stamps caught {int(sc.loc[stampers, 'caught'].sum())} of {int(sc.loc[stampers, 'seeded'].sum())}; "
      f"the others caught {int(others['caught'].sum())} of {int(others['seeded'].sum())}")
U.check(stampers == ["A03", "A07", "A11"], "three advisors agree without looking")
U.check(verdict.get("A06") == "agrees, and checks", "one advisor agrees with everything and still catches the seeded cases")
out = Path("artifacts"); out.mkdir(exist_ok=True)
adv.join(tm).join(sc).to_csv(out / "lab33_review_by_advisor.csv")

# %% [markdown]
# **Look at** A06 and A07: both agreed with every ordinary case. A07 caught none of 8 seeded
# cases; A06 caught 7. Only the seeded cases tell the two apart. Note the width of the intervals:
# 8 cases a term is enough to see 0 of 8, not to rank careful advisors against each other.

# %% [markdown]
# ## 5 · Design a review that can disagree (5')
#
# ✏️ **Exercise** · Fill `changes`: **two** changes to the review, each with the measure that will
# show whether it works, and what it costs.

# %%
def changes() -> list[dict]:
    # BEGIN SOLUTION
    return [
        {"change": "Show the student's record first and the score only after the advisor records a first view.",
         "measure": "Share of cases where the first view differs from the list, by advisor, each term.",
         "cost": "About 20 more seconds a case: around 11 advisor-hours a term for 2,040 cases."},
        {"change": "Keep 8 seeded cases per advisor every term, and require a reason for every removal and for a sample of agreements.",
         "measure": "Catch rate on seeded cases by advisor; an advisor below 50% is retrained before the next list.",
         "cost": "96 cases a term built by the unit, and advisors' time on cases that help no student."},
    ]
    # END SOLUTION

# %%
try:
    ch = changes()
except NotImplementedError:
    ch = U.reference("lab33_changes")
for c in ch:
    print("-", c["change"], "\n  measure:", c["measure"], "\n  cost:", c["cost"])
U.check(len(ch) >= 2 and all(c.get("measure") for c in ch), "two changes, each with its measure")

# %% [markdown]
# ## ✱ Stretch · How many seeded cases?
#
# An advisor who catches 90% and one who catches 60%: with `n` seeded cases each, how often does
# the 60% advisor score at least as high as the 90% one? Simulate it with `random` for n = 8, 16,
# 32 and choose the smallest n where that happens less than 5% of the time.

# %% [markdown]
# ## Check yourself
#
# 1. An advisor agrees with 100% of cases. What do you need to know before you call that
#    automation bias?
# 2. Why should the advisor see the record before the score?
# 3. The unit proposes a dashboard of override rates per advisor, with a target of 5%. What will
#    that do?
#
# <details><summary>Answers</summary>
#
# 1. Whether the advisor catches seeded errors, and how long a case takes. High agreement with
#    high catch rates is a correct list; high agreement with low catch rates is a rubber stamp.
# 2. A score seen first anchors the judgement. A first view recorded without it is the only
#    evidence that the advisor formed one (Goddard et al., 2012, on automation bias).
# 3. Advisors will override to meet the target, not because the case is wrong. Measure catch rates
#    on seeded cases instead of setting a target on overrides.
# </details>
#
# **Carry forward.** The catch rates are the evidence for impact I4 of the impact assessment in
# Lab 3.4.
