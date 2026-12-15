# /// script
# requires-python = ">=3.11"
# dependencies = ["pandas>=2.2"]
# ///
# %% [markdown]
# # Lab 3.1 · Visits are not need
#
# Day 3 · Session 1 (Proxy targets) · 25 min.
#
# The unit plans a referral model. A vendor proposes to train it on a label that every student
# already has: **used the support centre this term** (two visits or more). The decision needs
# something else: the students who will **struggle** without support. You cross the two labels,
# measure by group how often the proxy misses a struggling student, and compare the lists that two
# versions of the model produce, one trained on each label.
#
# **Reference state.** `data/d3_label_candidates.csv`: 18,000 students, the two labels, two
# groups the planning team asked about (`works_15h`, students who work 15 hours a week or more;
# `remote_accommodation`) and the scores of both versions of the model. Nothing from another lab.
#
# **Tasks**
# - [ ] 1 · Read the proposed label and the decision it serves (3')
# - [ ] 2 · Cross the proxy with the outcome it stands for (5')
# - [ ] 3 · Compute by group how often the proxy misses a struggling student (6')
# - [ ] 4 · Rank students on each label and compare who reaches the top of the list (7')
# - [ ] 5 · Recommend a label and state what it still misses (4')
# - [ ] ✱ Stretch · Build a label that combines the two and say what new error it brings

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

df = U.load("d3_label_candidates.csv")
df["struggled"] = df["struggled"] == "yes"
df["proxy"] = df["used_support"] == "yes"
for c in ["score_outcome", "score_visits"]:
    df[c] = df[c].astype(float)
df["centre_visits"] = df["centre_visits"].astype(int)
LIST_SIZE = 2040  # the advisors' capacity: the same number of contacts as the referral rule made
print(len(df), "students ·", int(df["struggled"].sum()), "struggled ·", int(df["proxy"].sum()), "used the support centre")

# %% [markdown]
# ## 1 · The decision and the label (3')
#
# The decision: **which 2,040 students an advisor contacts this term.** The students the
# decision is for are those who will struggle without support. That is the **target**. The vendor's
# label, two or more visits to the support centre, is a **proxy label**: a recorded stand-in for
# the target.
#
# ✏️ **Exercise** · Fill `labels`: for each label, the number of students it marks and its share of
# all students.

# %%
def labels(df: pd.DataFrame) -> dict[str, dict]:
    # BEGIN SOLUTION
    return {name: {"marked": int(df[col].sum()), "share": float(df[col].mean())}
            for name, col in [("target: struggled", "struggled"), ("proxy: used the support centre", "proxy")]}
    # END SOLUTION

# %%
try:
    base = labels(df)
except NotImplementedError:
    base = U.reference("lab31_labels")
for k, v in base.items():
    print(f"{k:32s} {v['marked']:6d}  {v['share']:.1%}")
U.check(base["target: struggled"]["marked"] == 2191, "2,191 students struggled")
U.check(base["proxy: used the support centre"]["marked"] < base["target: struggled"]["marked"], "the proxy marks fewer students than the target")

# %% [markdown]
# **Look at** the two shares. They are close, which is why the proxy looks reasonable in a
# meeting. A close share says nothing about whether the two labels mark the **same** students.

# %% [markdown]
# ## 2 · Cross the two labels (5')
#
# ✏️ **Exercise** · Write `cross(df)`: the four counts of struggled (yes or no) against used the
# centre (yes or no), as a dict with the keys `both`, `struggled_only`, `proxy_only`, `neither`.

# %%
def cross(df: pd.DataFrame) -> dict[str, int]:
    # BEGIN SOLUTION
    s, p = df["struggled"], df["proxy"]
    return {"both": int((s & p).sum()), "struggled_only": int((s & ~p).sum()),
            "proxy_only": int((~s & p).sum()), "neither": int((~s & ~p).sum())}
    # END SOLUTION

# %%
try:
    xt = cross(df)
except NotImplementedError:
    xt = U.reference("lab31_cross")
print(xt)
missed_share = xt["struggled_only"] / (xt["both"] + xt["struggled_only"])
print(f"the proxy misses {xt['struggled_only']} of {xt['both'] + xt['struggled_only']} struggling students: {missed_share:.1%}")
U.check(sum(xt.values()) == 18000, "the four counts add up to 18,000")
U.check(0.30 < missed_share < 0.37, "the proxy misses about a third of the students who struggled")

# %% [markdown]
# ## 3 · Whom does the proxy miss? (6')
#
# ✏️ **Exercise** · Write `misses_by(df, group)`: among the students who struggled, for each value
# of the group, the number of students, the number the proxy misses, and the miss rate with its 95%
# Wilson interval (`U.wilson(k, n)`).

# %%
def misses_by(df: pd.DataFrame, group: str) -> pd.DataFrame:
    # BEGIN SOLUTION
    rows = []
    for value, d in df[df["struggled"]].groupby(group):
        k, n = int((~d["proxy"]).sum()), len(d)
        lo, hi = U.wilson(k, n)
        rows.append({group: value, "struggled": n, "proxy_misses": k, "miss_rate": k / n, "low": lo, "high": hi})
    return pd.DataFrame(rows)
    # END SOLUTION

# %%
GROUPS = ["works_15h", "remote_accommodation", "nationality_group", "first_generation"]
try:
    miss = {g: misses_by(df, g) for g in GROUPS}
except NotImplementedError:
    miss = {g: pd.DataFrame(v) for g, v in U.reference("lab31_misses").items()}
for g in GROUPS:
    print(miss[g].round(3).to_string(index=False), "\n")
w = miss["works_15h"].set_index("works_15h")
U.check(w.loc["yes", "low"] > w.loc["no", "high"], "the proxy misses struggling students who work far more often, and the intervals do not overlap")
U.check(w.loc["yes", "miss_rate"] > 0.7, "it misses more than 70% of struggling students who work 15 hours or more")

# %% [markdown]
# **Look at** the working students. At the same need they visit far less: the centre opens in
# working hours. The proxy records **access to the service**, not need for it. That difference
# falls on one group, which is what makes a proxy a source of bias and not only of noise.

# %% [markdown]
# ## 4 · Two models, two lists (7')
#
# The vendor trained two versions of the model on last year's records: one on the proxy
# (`score_visits`) and one on the outcome (`score_outcome`). Each list is the 2,040 students with
# the highest score.
#
# ✏️ **Exercise** · Write `reach(df, score, group)`: take the top `LIST_SIZE` students by `score`,
# then for each value of the group give the struggling students and the share of them the list
# reaches.

# %%
def reach(df: pd.DataFrame, score: str, group: str) -> pd.DataFrame:
    # BEGIN SOLUTION
    top = set(df.nlargest(LIST_SIZE, score).index)
    d = df[df["struggled"]].assign(on_list=lambda x: x.index.isin(top))
    out = d.groupby(group).agg(struggled=("on_list", "size"), reached=("on_list", "sum"))
    out["reach_rate"] = out["reached"] / out["struggled"]
    return out.reset_index()
    # END SOLUTION

# %%
try:
    lists = {s: reach(df, s, "works_15h") for s in ["score_visits", "score_outcome"]}
    overall = {s: int(df.loc[df.nlargest(LIST_SIZE, s).index, "struggled"].sum()) for s in lists}
except NotImplementedError:
    lists = {s: pd.DataFrame(v) for s, v in U.reference("lab31_lists").items()}
    overall = U.reference("lab31_overall")
for s, t in lists.items():
    print(s, "· struggling students on the list overall:", overall[s])
    print(t.round(3).to_string(index=False), "\n")
lv, lo_ = lists["score_visits"].set_index("works_15h"), lists["score_outcome"].set_index("works_15h")
U.check(abs(overall["score_visits"] - overall["score_outcome"]) < 100, "overall, the two lists reach almost the same number of struggling students")
U.check(lv.loc["yes", "reach_rate"] < 0.25 < 0.5 < lo_.loc["yes", "reach_rate"], "the list built on visits reaches under a quarter of struggling working students; the other reaches over half")

# %% [markdown]
# **Look at** the two overall numbers, then the two rows for working students. An evaluation that
# reports one overall hit count would approve either model. The model trained on visits learned
# who visits, and so learned that students who work "need less".

# %% [markdown]
# ## 5 · Recommend a label (4')
#
# ✏️ **Exercise** · Fill `recommendation`: the label you recommend, why, and **two** things it still
# misses. A label closer to the decision still has blind spots; the impact assessment (Lab 3.4)
# lists them.

# %%
def recommendation() -> dict:
    # BEGIN SOLUTION
    return {
        "label": "struggled: a term grade average below 2.5",
        "why": "It is recorded for every student whether or not they used a service, and it is the outcome the referral is meant to prevent. Trained on it, the list reaches struggling students who work as often as the others.",
        "still_misses": [
            "Students who withdraw during the term keep the average of the courses they finished and count as 'ok' (Day 2).",
            "Students who were referred and helped pass, so support that works makes their referral look unnecessary (Session 2).",
        ],
    }
    # END SOLUTION

# %%
try:
    rec = recommendation()
except NotImplementedError:
    rec = U.reference("lab31_recommendation")
print(rec["label"], "\n", rec["why"])
for m in rec["still_misses"]:
    print(" - still misses:", m)
U.check("struggled" in rec["label"] and len(rec["still_misses"]) >= 2, "a label tied to the outcome, with two blind spots named")
out = Path("artifacts"); out.mkdir(exist_ok=True)
pd.concat({g: t.set_index(g) for g, t in miss.items()}).to_csv(out / "lab31_proxy_misses.csv")

# %% [markdown]
# ## ✱ Stretch · A combined label
#
# Mark a student "needed support" when they struggled **or** used the centre twice. How many
# students does it mark? Which new error does it bring: whom does it mark who did not struggle, and
# is that error spread evenly across the groups?

# %% [markdown]
# ## Check yourself
#
# 1. The two lists reach almost the same number of struggling students overall. Why is that not
#    enough to approve the model trained on visits?
# 2. Nobody told the model which students work. How did it learn to rank them lower?
# 3. A health system once ranked patients by their past cost of care. What was the target, and what
#    was the proxy?
#
# <details><summary>Answers</summary>
#
# 1. The overall count hides where the misses fall: the visits list reaches under a quarter of
#    struggling students who work. The comparison that matters is by group.
# 2. Other fields go with working: fewer daytime logins, fewer visits, classes at the edges of the
#    day. The model fits the label it was given, and that label is low for students who work.
# 3. The target was health need; the proxy was cost. Patients with less access to care cost less
#    at the same level of illness, so ranking on cost under-served them (Obermeyer et al., 2019).
# </details>
#
# **Carry forward.** The miss rates by group are evidence for impact I1 of the impact assessment
# in Lab 3.4.
