# /// script
# requires-python = ">=3.11"
# dependencies = ["pandas>=2.2"]
# ///
# %% [markdown]
# # Lab 3.4 · Assess the referral model
#
# Day 3 · Session 4 (The impact assessment for sensitive data) · 25 min.
#
# The unit wants the referral model running next term. Before it starts, the regulation asks for a
# written, documented impact assessment (PDPL Art. 22; Implementing Regulation Art. 25). You decide
# whether one is required, fill its elements from the plan, rate four impacts on the students
# using the day's evidence, choose a measure for each and rate what remains. The lab writes the
# filled assessment to `artifacts/`.
#
# **Reference state.** `data/d3_planned_model.json` (the plan, four candidate impacts, four
# measures, six planned changes), `data/d3_impact_grid.json` (severity × likelihood → level),
# `data/d3_pia_template.md`. The evidence is recomputed here from the Day 3 data, so nothing from
# another lab is needed.
#
# **Tasks**
# - [ ] 1 · Decide which triggers of the regulation apply (4')
# - [ ] 2 · Fill purpose, basis, data, sources and recipients (5')
# - [ ] 3 · Rate four impacts by severity and likelihood (7')
# - [ ] 4 · Choose a measure for each and rate what remains (5')
# - [ ] 5 · List the changes that trigger a new assessment and choose the capstone case (4')
# - [ ] ✱ Stretch · Rewrite the assessment after the unit adds the counselling register as a source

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

plan = U.json("d3_planned_model.json")
GRID = U.json("d3_impact_grid.json")["level"]
TEMPLATE = U.text("d3_pia_template.md")

# The day's evidence, recomputed from the Day 3 data
lab = U.load("d3_label_candidates.csv")
lab["need"] = lab["struggled"] == "yes"
for c in ["score_outcome", "score_visits"]:
    lab[c] = lab[c].astype(float)
work = lab[lab["need"] & (lab["works_15h"] == "yes")]
reach = {s: float(work.index.isin(lab.nlargest(2040, s).index).mean()) for s in ["score_visits", "score_outcome"]}
not_struggling = int((~lab.loc[lab.nlargest(2040, "score_outcome").index, "need"]).sum())
rev = U.load("d3_review_log.csv")
seed = rev[rev["seeded"] == "yes"]
stamp = seed[seed["advisor"].isin(["A03", "A07", "A11"])]
EVIDENCE = {
    "I1": f"Trained on visits, the list reaches {reach['score_visits']:.0%} of struggling students who work; trained on the outcome, {reach['score_outcome']:.0%}.",
    "I2": "The planned worklist shows the model's inputs, which include the disability fields.",
    "I3": f"Of the 2,040 students on the outcome-trained list, {not_struggling} did not struggle.",
    "I4": f"Three of twelve advisors agreed with every case in under 15 seconds and caught {int((stamp['decision'] == 'remove').sum())} of {len(stamp)} seeded errors.",
}
for k, v in EVIDENCE.items():
    print(k, v)

# %% [markdown]
# ## 1 · Is an assessment required? (4')
#
# Article 25(1) of the Implementing Regulation requires one when **any** of these applies:
# **a)** sensitive data; **b)** collecting, comparing or linking two or more datasets from
# different sources; **c)** large-scale, repetitive processing of people who lack legal capacity,
# that needs constant monitoring, uses newly adopted technologies, or makes decisions based on
# automated processing; **d)** a product or service likely to cause serious harm to privacy.
#
# ✏️ **Exercise** · Fill `triggers(plan)`: for each of a to d, `applies` (True, False or
# "decided by the assessment") and one sentence of `why` drawn from the plan.

# %%
def triggers(plan: dict) -> dict[str, dict]:
    # BEGIN SOLUTION
    return {
        "a": {"applies": True, "why": "Registered disability and remote accommodation come from the disability office: health data, which is sensitive."},
        "b": {"applies": True, "why": "The model links the student registry, the bridging programme's system, the attendance card system, the learning platform and the disability office."},
        "c": {"applies": True, "why": "Large-scale and repetitive (18,000 students every term), a newly adopted technology, and a list produced by automated processing decides whom an advisor sees."},
        "d": {"applies": "decided by the assessment", "why": "Whether serious harm is likely is what element f rates."},
    }
    # END SOLUTION

# %%
try:
    trig = triggers(plan)
except NotImplementedError:
    trig = U.reference("lab34_triggers")
for k, v in trig.items():
    print(k, v["applies"], "·", v["why"])
U.check(trig["a"]["applies"] is True and trig["b"]["applies"] is True and trig["c"]["applies"] is True,
        "cases a, b and c each require an assessment on their own")

# %% [markdown]
# ## 2 · Elements a to e (5')
#
# ✏️ **Exercise** · Fill `elements(plan)`. Copy from the plan where the plan says it, and decide
# element **e** yourself: for each field, `keep` or `drop` from the model's inputs, with a reason.
# A field can be dropped as an input and still be used for a check, held by its own office.

# %%
def elements(plan: dict) -> dict:
    # BEGIN SOLUTION
    return {
        "a": f"{plan['purpose']} Legal basis: {plan['legal_basis']}",
        "b": plan["processing"] + " Data and sources: " + "; ".join(f"{d['field']} ({d['source']})" for d in plan["data"])
             + ". Recipients: " + "; ".join(plan["recipients"]) + ".",
        "c": f"{plan['scale']} {plan['geography']}",
        "d": f"{plan['data_subjects']} The university teaches and assesses them, so a refusal is not a free choice. The vendor is a processor under contract and gets a copy of this assessment (Art. 25(3)).",
        "e": [
            {"field": "college, level, admission route", "verdict": "keep", "why": "needed to rank within the unit's capacity"},
            {"field": "midterm marks", "verdict": "keep", "why": "the strongest early signal of the outcome"},
            {"field": "attendance rate", "verdict": "keep", "why": "an early signal of the outcome"},
            {"field": "weekly logins", "verdict": "keep", "why": "an early signal; reviewed again if it ranks remote students low"},
            {"field": "registered disability and remote accommodation", "verdict": "drop", "why": "not needed to rank; the disability office uses them only to check reach by group, in aggregate"},
            {"field": "term outcome (the label)", "verdict": "keep", "why": "the label the model is trained on"},
        ],
    }
    # END SOLUTION

# %%
try:
    el = elements(plan)
except NotImplementedError:
    el = U.reference("lab34_elements")
for k in "abcd":
    print(k, "·", el[k][:160], "…")
print(pd.DataFrame(el["e"]).to_string(index=False))
U.check("vendor" in el["b"] and "processor" in el["b"], "element b names the vendor as a processor among the recipients")
U.check(any(r["verdict"] == "drop" and "disability" in r["field"] for r in el["e"]), "element e drops the disability fields from the model's inputs")

# %% [markdown]
# ## 3 · Rate four impacts (7')
#
# Element f rates each impact by **severity** (low, medium, high) and **likelihood** (unlikely,
# possible, likely), and the grid gives its **level**. Ratings are judgements; the evidence
# column is what makes them checkable.
#
# ✏️ **Exercise** · Fill `rate(impacts)`: for each candidate impact, a severity, a likelihood,
# the level from `GRID[severity][likelihood]` and the evidence from `EVIDENCE`. Rate the plan
# **as first proposed**: the vendor's visits label (Lab 3.1), inputs shown on worklists, the review
# as it ran. The plan file already names the term outcome as the label: that is measure M1, adopted
# after Lab 3.1, and it is rated in task 4. The evidence for I3 is counted on the outcome-trained
# list (773 of 2,040); on the visits list the count is 836, and the rating is the same.

# %%
def rate(impacts: list[dict]) -> list[dict]:
    # BEGIN SOLUTION
    judged = {"I1": ("high", "likely"), "I2": ("high", "possible"), "I3": ("low", "likely"), "I4": ("medium", "likely")}
    return [{"id": i["id"], "impact": i["impact"], "kind": i["kind"], "severity": judged[i["id"]][0],
             "likelihood": judged[i["id"]][1], "level": GRID[judged[i["id"]][0]][judged[i["id"]][1]],
             "evidence": EVIDENCE[i["id"]]} for i in impacts]
    # END SOLUTION

# %%
try:
    rated = rate(plan["candidate_impacts"])
except NotImplementedError:
    rated = U.reference("lab34_rated")
print(pd.DataFrame(rated)[["id", "severity", "likelihood", "level", "evidence"]].to_string(index=False))
U.check(len(rated) == 4 and all(r["level"] == GRID[r["severity"]][r["likelihood"]] for r in rated), "four impacts, each level read from the grid")
U.check(any(r["level"] == "high" for r in rated), "at least one impact is high as proposed: Art. 25(4) applies until its causes are addressed")

# %% [markdown]
# ## 4 · Measures and what remains (5')
#
# ✏️ **Exercise** · Fill `residual(rated, measures)`: for each impact, the measure that addresses
# it, the likelihood and level **after** it, and one sentence on why the measure is suitable
# (element h). Severity usually stays; a measure mostly changes likelihood.

# %%
def residual(rated: list[dict], measures: list[dict]) -> list[dict]:
    # BEGIN SOLUTION
    after = {"I1": ("unlikely", "The outcome label reaches working students as often as others; it still misses students who withdraw."),
             "I2": ("unlikely", "Advisors never see the fields; only the disability office holds them."),
             "I3": ("possible", "The flag lasts one term and the wording is an offer, not a verdict."),
             "I4": ("possible", "Seeded cases show each term which advisors check; the first view is recorded before the score.")}
    m = {x["for"]: x for x in measures}
    return [{"id": r["id"], "measure": m[r["id"]]["id"], "severity": r["severity"], "likelihood_after": after[r["id"]][0],
             "level_after": GRID[r["severity"]][after[r["id"]][0]], "suitable_because": after[r["id"]][1]} for r in rated]
    # END SOLUTION

# %%
try:
    res = residual(rated, plan["candidate_measures"])
except NotImplementedError:
    res = U.reference("lab34_residual")
print(pd.DataFrame(res)[["id", "measure", "likelihood_after", "level_after"]].to_string(index=False))
order = ["low", "medium", "high"]
before = {r["id"]: r["level"] for r in rated}
U.check(all(order.index(r["level_after"]) <= order.index(before[r["id"]]) for r in res), "no level rises after its measure")
U.check(any(r["level_after"] != "low" for r in res), "some risk remains, and the assessment says so")

# %% [markdown]
# ## 5 · When to assess again, and your capstone case (4')
#
# Art. 25(4) asks for a new assessment after the causes of a harm are addressed. A change that
# adds a trigger, a source, a recipient, a place or a purpose also needs one: the old assessment
# no longer describes the processing.
#
# ✏️ **Exercise** · Fill `reassess(changes)` with the ids of the planned changes that need a new
# assessment, and `capstone` with the engagement you choose (`scholarships`, `housing` or
# `careers`, from `capstone/README.md`) and one sentence on why.

# %%
def reassess(changes: list[dict]) -> list[str]:
    # BEGIN SOLUTION
    return ["C1", "C2", "C3", "C5"]   # a new sensitive source; a new place; a decision with no review; a new purpose
    # END SOLUTION


def capstone() -> dict:
    # BEGIN SOLUTION
    return {"engagement": "housing", "why": "Its rule records distance as zero for one group, which tests the bias profile hardest."}
    # END SOLUTION

# %%
try:
    again = reassess(plan["candidate_changes"])
    cap = capstone()
except NotImplementedError:
    again = U.reference("lab34_reassess")
    cap = U.reference("lab34_capstone")
for c in plan["candidate_changes"]:
    print("new assessment" if c["id"] in again else "no new one   ", "·", c["id"], c["change"])
print("capstone:", cap)
U.check(sorted(again) == ["C1", "C2", "C3", "C5"], "four changes need a new assessment; retraining with the same design and new colours do not")
U.check(cap["engagement"] in {"scholarships", "housing", "careers"}, "a capstone engagement is chosen")

# %%
# Write the filled assessment
rows_f = "\n".join(f"| {r['id']} {r['impact']} | {r['kind']} | {r['severity']} | {r['likelihood']} | {r['level']} | {r['evidence']} |" for r in rated)
rows_h = "\n".join(f"| {r['id']} | {r['measure']} | {r['likelihood_after']} | {r['level_after']} |" for r in res)
doc = TEMPLATE.replace("(name of the processing)", "the planned referral model")
fills = {
    "## Why an assessment is required\nWhich cases of Article 25(1) of the PDPL Implementing Regulation apply, and why.":
        "## Why an assessment is required\n" + "\n".join(f"- {k}) {v['applies']}: {v['why']}" for k, v in trig.items()),
    "## a. Purpose and legal basis": "## a. Purpose and legal basis\n" + el["a"],
    "## b. Nature of the processing, types and sources of the data, recipients": "## b. Nature of the processing, types and sources of the data, recipients\n" + el["b"],
    "## c. Scope: the data and the geographical scope": "## c. Scope: the data and the geographical scope\n" + el["c"],
    "## d. Context: the relationship between the students, the university and its processors": "## d. Context: the relationship between the students, the university and its processors\n" + el["d"],
    "## e. Necessity and proportionality: the minimum data the purpose needs": "## e. Necessity and proportionality: the minimum data the purpose needs\n" + "\n".join(f"- {r['field']}: {r['verdict']} ({r['why']})" for r in el["e"]),
    "|---|---|---|---|---|---|": "|---|---|---|---|---|---|\n" + rows_f,
    "## g. Measures to prevent or reduce each impact": "## g. Measures to prevent or reduce each impact\n" + "\n".join(f"- {m['id']} ({m['for']}): {m['measure']}" for m in plan["candidate_measures"]),
    "|---|---|---|---|\n": "|---|---|---|---|\n" + rows_h + "\n\n" + "\n".join(f"- {r['id']}: {r['suitable_because']}" for r in res) + "\n",
    "## Changes that require a new assessment": "## Changes that require a new assessment\n" + "\n".join(f"- {c['id']}: {c['change']}" for c in plan["candidate_changes"] if c["id"] in again),
}
for k, v in fills.items():
    doc = doc.replace(k, v, 1)
out = Path("artifacts"); out.mkdir(exist_ok=True)
(out / "lab34_impact_assessment.md").write_text(doc, encoding="utf-8")
print(doc[:900], "…")
U.check("| I4 " in doc and "C3" in doc, "the filled assessment is written to artifacts/lab34_impact_assessment.md")

# %% [markdown]
# ## ✱ Stretch · The counselling register
#
# The unit adds the counselling register (who saw a counsellor, how often) as an input. Rewrite
# elements b, c and e, add the impact this brings, rate it, and say which measure and which
# signature it now needs. What does Art. 26 on health data add?

# %% [markdown]
# ## Check yourself
#
# 1. The plan says an advisor reviews every case. Does that remove trigger c?
# 2. Why is "possible" not a rating you can defend without evidence?
# 3. The model is retrained next term on the same fields, label and sources. New assessment?
#
# <details><summary>Answers</summary>
#
# 1. No. The list is still produced by automated processing at large scale every term, and it is a
#    newly adopted technology; either is enough. The review matters for whether a decision is made
#    *solely* on automated processing (explicit consent, Art. 11(2)), and Lab 3.3 shows it is not
#    real for every advisor.
# 2. Likelihood is a claim about how often the harm happens. The day's measurements (reach by group,
#    catch rates) make it checkable; a rating with no evidence is an opinion.
# 3. Not for the retraining itself, if the assessment already covers it, but the reach-by-group and
#    seeded-case checks run every term, and a high result reopens it (Art. 25(4)).
# </details>
