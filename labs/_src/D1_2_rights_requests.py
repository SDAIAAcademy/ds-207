# /// script
# requires-python = ">=3.11"
# dependencies = ["pandas>=2.2"]
# ///
# %% [markdown]
# # Lab 1.2 · Access and correction through the key
#
# Day 1 · Session 2 (Pseudonymised data and its rights) · 25 min.
#
# Three requests reached the unit in one week. The rows they are about sit in five files, under three
# different identifiers: the student number, the evaluation's pseudonym and the pseudonym of another
# project. You find the rows through the key holder, answer an access request without showing anyone
# else's data, carry out a correction and log every request with its deadline.
#
# **Reference state.** `data/d1_rights_requests.json` (the requests and the inventory of copies), the
# five files it lists, and `data/d1_key_store.json`. Nothing from another lab.
#
# **Tasks**
# - [ ] 1 · Read the three requests and the inventory of copies (4')
# - [ ] 2 · Find the requester's rows through the key holder's lookup (6')
# - [ ] 3 · Answer the access request without disclosing another student (5')
# - [ ] 4 · Restrict, verify and correct a contested mark, then list who to notify (6')
# - [ ] 5 · Log each request with its dates and deadline (4')
# - [ ] ✱ Stretch · A correction changes a count in a table that was already released: decide whether the release is reissued, and log why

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
import re
import pandas as pd
import university as U

case = U.json("d1_rights_requests.json")
files = {c["file"]: U.load(c["file"]) for c in case["copies"]}

# %% [markdown]
# ## 1 · The requests and the copies (4')
#
# Read the three requests. Then read the inventory: which file uses which identifier, who holds it,
# and whether it was disclosed to another office.

# %%
for r in case["requests"]:
    print(f"{r['id']} · {r['kind']} · received {r['received']} · {r['channel']}\n   from {r['from']}; identity: {r['identity']}\n   \"{r['text']}\"\n")
inventory = U.table(case["copies"])
inventory["rows"] = inventory["file"].map(lambda f: len(files[f]))
inventory

# %% [markdown]
# **Look at** the `identifier` column. Two files carry the student number. Three carry a pseudonym,
# and one of those was made with another project's key. A pseudonymised file is still about real
# students: the unit holds the keys, so it can always find a student's rows. That is why the law still
# applies to it, and why the rights can still be carried out.

# %% [markdown]
# ## 2 · Find the rows through the key holder (6')
#
# The next cell stands in for the key holder, the data protection officer's office. Given a student
# number and a project, it returns that project's pseudonym. Analysts never hold the keys themselves.
#
# ✏️ **Exercise** · Write `locate(student_id)`: for every file in the inventory, the rows that belong to
# that student, as `{file: DataFrame}`. Use `key_holder(student_id, project)` for pseudonymised files.

# %%
_STORE = U.json("d1_key_store.json")["keys"]

def key_holder(student_id: str, project: str) -> str:
    """The key holder's lookup: the pseudonym of a student in one project."""
    return U.pseudonym(student_id, _STORE[project])

def locate(student_id: str) -> dict[str, pd.DataFrame]:
    # BEGIN SOLUTION
    found = {}
    for c in case["copies"]:
        df, col = files[c["file"]], c["identifier"]
        value = student_id if col == "student_id" else key_holder(student_id, c["project"])
        found[c["file"]] = df[df[col] == value]
    return found
    # END SOLUTION

# %%
RQ1, RQ2 = case["requests"][0], case["requests"][1]
try:
    rows_a = locate(RQ1["student_id"])
    found_a = {f: len(d) for f, d in rows_a.items()}
    found_b = {f: len(d) for f, d in locate(RQ2["student_id"]).items()}
except NotImplementedError:
    ref = U.reference("lab12_found")
    found_a, found_b = ref["rq1"], ref["rq2"]
    ident = {c["file"]: c["identifier"] for c in case["copies"]}
    rows_a = {f: files[f][files[f][ident[f]].isin(ids)] for f, ids in ref["rq1_ids"].items()}
print("RQ-01:", found_a)
print("RQ-02:", found_b)
U.check(sum(1 for n in found_a.values() if n) == 4, "the first requester's rows are in 4 of the 5 files")
U.check(found_a["d1_bridging_share.csv"] == 1, "including the file made with the bridging project's key")
U.check(sum(1 for n in found_b.values() if n) == 3, "the second requester's rows are in 3 files")

# %% [markdown]
# **Look at** the bridging file. A search for the student number, or for the evaluation's pseudonym,
# finds nothing in it. Only the key holder can link it. An access answer built from one file is
# incomplete; one built without the key holder misses a copy that another office holds.

# %% [markdown]
# ## 3 · Answer the access request (5')
#
# The answer is a copy of the student's own data in a common, readable format. It must not disclose
# another person's data. Project pseudonyms are internal codes, so leave them out as well.
#
# ✏️ **Exercise** · Write `access_answer(rows, student_id)`: one table, one row per file, with the file's
# holder and its fields as readable text. Remove pseudonym columns, and replace any other student
# number in free text with `[another student]`.

# %%
def access_answer(rows: dict[str, pd.DataFrame], student_id: str) -> pd.DataFrame:
    # BEGIN SOLUTION
    holders = {c["file"]: c["held_by"] for c in case["copies"]}
    out = []
    for f, d in rows.items():
        for _, r in d.drop(columns=[c for c in ("pid", "pid_b") if c in d.columns]).iterrows():
            fields = "; ".join(f"{k}: {v}" for k, v in r.items() if v != "")
            fields = re.sub(r"\bS\d{6}\b", lambda m: m.group(0) if m.group(0) == student_id else "[another student]", fields)
            out.append({"file": f, "held_by": holders[f], "your_data": fields})
    return pd.DataFrame(out)
    # END SOLUTION

# %%
try:
    answer = access_answer(rows_a, RQ1["student_id"])
except NotImplementedError:
    answer = pd.DataFrame(U.reference("lab12_answer"))
others = set(re.findall(r"\bS\d{6}\b", " ".join(answer["your_data"]))) - {RQ1["student_id"]}
U.check(len(answer) == 4, "four rows: one from each file that holds the student")
U.check(not others, "no other student's number in the answer")
U.check(not answer["your_data"].str.contains(r"\bP[0-9a-f]{10}\b").any(), "no internal pseudonym in the answer")
pd.set_option("display.max_colwidth", 120)
answer

# %% [markdown]
# **Look at** the worklist row. The advisor's remark named another student, who has rights too. The
# law says the copy must not disclose personal data that identifies another individual.

# %% [markdown]
# ## 4 · Restrict, verify, correct and notify (6')
#
# The second student contests a mark. While the unit checks it, the rows are restricted: kept, but not
# used. The marked script is the evidence; once checked, its copy is destroyed. Then every copy is
# corrected, and every party the data was disclosed to is told.
#
# ✏️ **Exercise** · Write `correct(student_id, new_mark)`: correct `midterm_gpa` in every file that holds
# this student's mark, and return `(corrected, notify)`: the files changed, and the parties to notify
# (the `disclosed_to` of each changed file that was disclosed).

# %%
evidence = case["evidence"]
print(f"Evidence for {evidence['request']}: {evidence['document']} shows {evidence['mark']}.")
restricted = {RQ2["student_id"]}  # step 1: restricted while the mark is checked; the analysis skips these rows

def correct(student_id: str, new_mark: str) -> tuple[list[str], list[str]]:
    # BEGIN SOLUTION
    corrected, notify = [], []
    for c in case["copies"]:
        df, col = files[c["file"]], c["identifier"]
        if "midterm_gpa" not in df.columns:
            continue
        value = student_id if col == "student_id" else key_holder(student_id, c["project"])
        mask = df[col] == value
        if mask.any():
            df.loc[mask, "midterm_gpa"] = new_mark
            corrected.append(c["file"])
            if c["disclosed_to"]:
                notify.append(c["disclosed_to"])
    return corrected, notify
    # END SOLUTION

# %%
try:
    corrected, notify = correct(RQ2["student_id"], evidence["mark"])
except NotImplementedError:
    ref = U.reference("lab12_corrected")
    corrected, notify = ref["corrected"], ref["notify"]
    for f in corrected:
        c = next(x for x in case["copies"] if x["file"] == f)
        v = RQ2["student_id"] if c["identifier"] == "student_id" else key_holder(RQ2["student_id"], c["project"])
        files[f].loc[files[f][c["identifier"]] == v, "midterm_gpa"] = evidence["mark"]
restricted.discard(RQ2["student_id"])  # step 3: verified and corrected; the restriction ends
evidence_destroyed = True               # step 2: the scan of the script is destroyed once checked
print("corrected:", corrected, "\nnotify:", notify)
U.check(sorted(corrected) == ["analysis_extract.csv", "d1_tutoring_list.csv", "d1_worklist.csv"], "three copies held the wrong mark")
U.check(sorted(notify) == ["the advising office", "the engineering tutoring programme"], "two offices received it and are told")
wl = files["d1_worklist.csv"]
row = wl[wl["student_id"] == RQ2["student_id"]].iloc[0]
would_refer = float(row["attendance_rate"]) < 0.75 or float(row["midterm_gpa"]) < 2.5
U.check(not would_refer, "with the right mark, the rule would not have referred this student")

# %% [markdown]
# **Look at** the last check. The referral happened, and the record of it stays true. What changes is
# the evaluation: one referral now counts as triggered by a recording error. Say so in the analysis log.

# %% [markdown]
# ## 5 · The request log (4')
#
# Every request is recorded, including oral ones. The controller acts within 30 days. It may extend
# once, by up to 30 more days, if it tells the student in advance and gives the reason.
#
# ✏️ **Exercise** · Write `log_entry(request, outcome)`: a dict with `id`, `received`, `kind`,
# `identity`, `deadline` (received + 30 days), `latest_with_extension` (received + 60 days) and `outcome`.

# %%
def log_entry(request: dict, outcome: str) -> dict:
    # BEGIN SOLUTION
    day = dt.date.fromisoformat(request["received"])
    return {"id": request["id"], "received": request["received"], "kind": request["kind"], "identity": request["identity"],
            "deadline": str(day + dt.timedelta(days=30)), "latest_with_extension": str(day + dt.timedelta(days=60)),
            "outcome": outcome}
    # END SOLUTION

# %%
OUTCOMES = {
    "RQ-01": "Copy sent from 4 files; another student's number removed from the advisor's remark.",
    "RQ-02": "Rows restricted, mark verified and corrected in 3 files, 2 offices notified, the script's scan destroyed.",
    "RQ-03": "No data given: the student is an adult and the caller is not verified. Told how the student can ask.",
}
try:
    request_log = U.table([log_entry(r, OUTCOMES[r["id"]]) for r in case["requests"]])
except NotImplementedError:
    request_log = U.table(U.reference("lab12_log"))
U.check(list(request_log["deadline"]) == ["2026-12-16", "2026-12-18", "2026-12-19"], "each deadline is 30 days after receipt")
U.check(len(request_log) == 3, "the oral requests are logged too, including the one that was refused")
out = Path("artifacts"); out.mkdir(exist_ok=True)
request_log.to_csv(out / "lab12_request_log.csv", index=False)
request_log

# %% [markdown]
# ## ✱ Stretch · A released count changes
#
# The engineering dean received a table of referrals by reason. With the corrected mark, one referral
# "on the midterm mark" was in fact a recording error. Does the table need a new version? Compare the
# change with the release policy's threshold, decide, and write the log line that records why.

# %% [markdown]
# ## Check yourself
#
# 1. Why does a pseudonymised extract still have to answer an access request?
# 2. The student asks for their data; why remove the pseudonym from the answer?
# 3. A caller gives the right student number and date of birth. Is that identity verified?
#
# <details><summary>Answers</summary>
#
# 1. It is still personal data: the unit can link every row back to the student through the key
#    holder. The same link is what lets the unit find the rows.
# 2. It is an internal code of the project, not the student's data. Showing it adds nothing for them and teaches
#    readers of the answer what the code looks like.
# 3. No. Both can be known to other people. Use the channel the university has for verified requests,
#    such as the student portal, and record the call.
# </details>
#
# **Carry forward.** The request log is part of the capstone's rights log.
