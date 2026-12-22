"""Write the synthetic case data of DS-207 (the Student Success Unit of a public university).

    cd labs
    uv run python prepare_data.py

Standard library only, seed 207, the same bytes on every run. Nobody in these files exists:
students are coded labels, and identity numbers, phone numbers and notes are generated. The only
name-shaped text is a numbered placeholder in 80 advisor notes (see placeholder()). The
planted problems and the lab that finds each one are listed in solutions/answer_key.md.
"""

from __future__ import annotations

import csv
import hashlib
import hmac
import json
import math
import random
from datetime import date, timedelta
from pathlib import Path

HERE = Path(__file__).resolve().parent
DATA = HERE / "data"
CAP = HERE / "capstone"
SEED = 207
TERM = "2026-27 term 1"
# The calendar of the case: the rule refers students from 27 September to 8 October 2026, the worklist goes out from
# 11 October, term 1 ends on 29 October, the extract with the term's results is cut on 1 November, and the evaluation
# report is approved on 10 December.
RULE_RUNS_FROM = date(2026, 9, 27)
PROJECT_KEY = "referral-evaluation-2026-t1-lab-key"

COLLEGES = {
    # name: (students, share of women, difficulty shift, share of non-Saudi students)
    "Engineering": (3600, 0.25, -0.10, 0.11),
    "Science": (2700, 0.60, 0.28, 0.10),
    "Business": (3900, 0.40, -0.22, 0.12),
    "Health Sciences": (2400, 0.75, 0.42, 0.08),
    "Arts and Humanities": (3000, 0.50, 0.00, 0.15),
    "Computing": (2400, 0.35, -0.10, 0.09),
}
PROGRAMMES = {
    "Engineering": ["Civil Engineering", "Electrical Engineering", "Mechanical Engineering", "Industrial Engineering"],
    "Science": ["Mathematics", "Physics", "Chemistry", "Biology"],
    "Business": ["Accounting", "Finance", "Management", "Marketing"],
    "Health Sciences": ["Nursing", "Public Health", "Clinical Nutrition", "Medical Laboratory Science"],
    "Arts and Humanities": ["Arabic Language", "English Language", "History", "Geography"],
    "Computing": ["Computer Science", "Information Systems", "Data Science", "Cybersecurity"],
}
OTHER_NATIONALITIES = [("Yemeni", 24), ("Egyptian", 20), ("Syrian", 14), ("Sudanese", 12), ("Jordanian", 10),
                       ("Pakistani", 8), ("Indian", 6), ("Indonesian", 4), ("Nigerian", 2)]
CITIES = ["City C09", "City C07", "City C04", "City C01", "City C10", "City C05", "City C03", "City C08", "City C06", "City C02"]
DISTRICTS = ["District D-04", "District D-06", "District D-07", "District D-08", "District D-02", "District D-03", "District D-01", "District D-05"]
DISABILITY_TYPES = ["visual", "hearing", "mobility", "chronic illness", "learning"]
# The name column holds a coded label, not a name. Two draws per person are still made (from 20 given-name
# slots and 24 family slots, as when names were drawn), so every later draw and every figure is unchanged.
GIVEN_SLOTS = 20
FAMILY_SLOTS = 24


def name_draws(rng: random.Random) -> tuple[int, int]:
    return rng.randrange(GIVEN_SLOTS), rng.randrange(FAMILY_SLOTS)


NAME_SLOTS: dict[str, tuple[str, int, int]] = {}  # student_id -> (gender, given slot, family slot); not written out

COLUMNS = ["student_id", "national_id", "full_name", "email", "phone", "date_of_birth", "gender", "nationality",
           "home_city", "home_address", "college", "programme", "level_year", "admission_year", "admission_route",
           "scholarship", "first_generation", "disability_status", "disability_type", "remote_accommodation",
           "counselling_visits", "bank_iban", "attendance_rate", "midterm_gpa", "lms_logins", "rule_referred",
           "referral_date", "term_gpa", "term_outcome", "advisor_note"]

ATTENDANCE_LIMIT = 0.75
GPA_LIMIT = 2.5


def clip(x, lo, hi):
    return max(lo, min(hi, x))


def pseudonym(student_id: str, key: str = PROJECT_KEY) -> str:
    return "P" + hmac.new(key.encode(), student_id.encode(), hashlib.sha256).hexdigest()[:10]


def write_csv(path: Path, rows: list[dict], columns: list[str]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=columns, lineterminator="\n")
        w.writeheader()
        w.writerows(rows)


def write_json(path: Path, value) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(value, ensure_ascii=False, indent=1) + "\n", encoding="utf-8", newline="\n")


def write_text(path: Path, text: str) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text.strip("\n") + "\n", encoding="utf-8", newline="\n")


# --------------------------------------------------------------------------- students

def make_students(rng: random.Random) -> tuple[list[dict], list[dict]]:
    rows, truth = [], []
    n = 0
    for college, (size, share_f, shift, share_ns) in COLLEGES.items():
        for _ in range(size):
            n += 1
            sid = f"S{n:06d}"
            gender = "F" if rng.random() < share_f else "M"
            saudi = rng.random() >= share_ns
            nationality = "Saudi" if saudi else rng.choices([a for a, _ in OTHER_NATIONALITIES],
                                                            weights=[b for _, b in OTHER_NATIONALITIES])[0]
            level = rng.choices([1, 2, 3, 4], weights=[32, 26, 22, 20])[0]
            bridging = rng.random() < (0.06 if saudi else 0.62)
            registered = rng.random() < 0.022
            remote = rng.random() < (0.60 if registered else 0.004)
            first_gen = rng.random() < 0.31
            scholarship = rng.random() < (0.18 if saudi else 0.55)
            u = rng.gauss(0, 1) + shift + (0.18 if level == 1 else 0.0)
            true_att = clip(0.905 - 0.065 * u + rng.gauss(0, 0.04), 0.30, 1.0)
            recorded_att = clip(true_att - (rng.uniform(0.10, 0.24) if remote else 0.0) + rng.gauss(0, 0.01), 0.20, 1.0)
            midterm = clip(3.62 - 0.72 * u + rng.gauss(0, 0.38), 0.0, 5.0)
            term_gpa = clip(3.60 - 0.78 * u + rng.gauss(0, 0.36), 0.0, 5.0)
            midterm_missing = bridging and level <= 2
            struggled = term_gpa < GPA_LIMIT
            referred = recorded_att < ATTENDANCE_LIMIT or (not midterm_missing and midterm < GPA_LIMIT)
            NAME_SLOTS[sid] = (gender, *name_draws(rng))
            nid = ("1" if saudi else "2") + f"{rng.randrange(10**9):09d}"
            visits = min(9, int(rng.expovariate(1 / (0.25 + (0.9 if struggled else 0.0) + (0.5 if registered else 0.0)))))
            rows.append({
                "student_id": sid, "national_id": nid, "full_name": f"Student {sid}",
                "email": f"{sid.lower()}@students.university.example", "phone": "05" + f"{rng.randrange(10**8):08d}",
                "date_of_birth": f"{2026 - 18 - level - rng.choice([0, 0, 0, 1, 1, 2])}-{rng.randint(1, 12):02d}-{rng.randint(1, 28):02d}",
                "gender": gender, "nationality": nationality, "home_city": rng.choice(CITIES),
                "home_address": f"Building {rng.randint(1, 60)}, Street {rng.randint(1, 40)}, {rng.choice(DISTRICTS)}",
                "college": college, "programme": rng.choice(PROGRAMMES[college]), "level_year": level,
                "admission_year": 2027 - level, "admission_route": "bridging_year" if bridging else "direct",
                "scholarship": "yes" if scholarship else "no", "first_generation": "yes" if first_gen else "no",
                "disability_status": "registered" if registered else "none",
                "disability_type": rng.choice(DISABILITY_TYPES) if registered else "",
                "remote_accommodation": "yes" if remote else "no", "counselling_visits": visits,
                "bank_iban": "SA" + f"{rng.randrange(10**22):022d}",
                "attendance_rate": f"{recorded_att:.3f}", "midterm_gpa": "" if midterm_missing else f"{midterm:.2f}",
                "lms_logins": max(0, int(rng.gauss(46 - 9 * u, 9))),
                "rule_referred": "yes" if referred else "no",
                "referral_date": str(RULE_RUNS_FROM + timedelta(days=rng.randint(0, 11))) if referred else "",
                "term_gpa": f"{term_gpa:.2f}", "term_outcome": "struggled" if struggled else "ok", "advisor_note": "",
            })
            truth.append({"student_id": sid, "true_attendance": true_att})
    return rows, truth


def plant_small_cells(rows: list[dict], rng: random.Random) -> None:
    """Computing ends with exactly one non-Saudi student with a registered disability."""
    hits = [r for r in rows if r["college"] == "Computing" and r["nationality"] != "Saudi"
            and r["disability_status"] == "registered"]
    for r in hits[1:]:
        r["disability_status"], r["disability_type"], r["remote_accommodation"] = "none", "", "no"
    if not hits:
        r = next(r for r in rows if r["college"] == "Computing" and r["nationality"] != "Saudi")
        r["disability_status"], r["disability_type"] = "registered", "visual"


NOTE_PLAIN = ["Missed two tutorials, will attend the make-up session.", "Asked about changing programme next term.",
              "Works evenings; agreed a study plan for the weekend.", "Improved after joining the peer study group.",
              "Advised to book the writing centre before the next report.", "No concerns raised at the meeting.",
              "Late registration; two courses added in week three."]
NOTE_PHONE = ["Prefers a call on {phone} after the afternoon lab.", "New mobile {phone}; the old number is closed.",
              "Brother can be reached on {phone} if she is unreachable."]
NOTE_ID = ["Stipend held until identity number {nid} is corrected in the bank file.",
           "Residency renewal pending, identity number {nid}."]
NOTE_HEALTH = ["Missed three weeks after surgery; medical report filed.", "Mentioned treatment for anxiety; referred to counselling.",
               "Dialysis sessions clash with the Sunday lecture.", "Hearing aid broken; asked for front-row seating."]
NOTE_OTHER = ["Shares notes with {other}, who is also behind in the course.", "Says {other} copied the lab report."]
# Lab 1.2 shows that a personal name in free text has no shape a pattern can catch, so these notes name
# the other student. The names are the Arabic placeholders for "so-and-so" (Fulan, Illan, Al-Fulani; like
# John Doe), numbered from the student's own name slots: each distinct person keeps a distinct name, and
# students who share slots share it, so nothing is drawn anew and nobody real is named.


def placeholder(student_id: str) -> str:
    gender, given, family = NAME_SLOTS[student_id]
    base = (["Fulana", "Illana"] if gender == "F" else ["Fulan", "Illan"])[given % 2]
    return f"{base} {given // 2 + 1} Al-Fulani {family + 1}"


def plant_notes(rows: list[dict], rng: random.Random) -> dict:
    picked = rng.sample(range(len(rows)), 2400)
    counts = {"plain": 0, "phone": 0, "national_id": 0, "health": 0, "other_person": 0}
    for k, i in enumerate(picked):
        r = rows[i]
        if k < 180:
            r["advisor_note"] = rng.choice(NOTE_PHONE).format(phone="05" + f"{rng.randrange(10**8):08d}")
            counts["phone"] += 1
        elif k < 250:
            r["advisor_note"] = rng.choice(NOTE_ID).format(nid=r["national_id"])
            counts["national_id"] += 1
        elif k < 460:
            r["advisor_note"] = rng.choice(NOTE_HEALTH)
            counts["health"] += 1
        elif k < 540:
            r["advisor_note"] = rng.choice(NOTE_OTHER).format(other=placeholder(rows[rng.randrange(len(rows))]["student_id"]))
            counts["other_person"] += 1
        else:
            r["advisor_note"] = rng.choice(NOTE_PLAIN)
            counts["plain"] += 1
    return counts


def analysis_extract(rows: list[dict]) -> list[dict]:
    out = []
    for r in rows:
        out.append({
            "pid": pseudonym(r["student_id"]), "college": r["college"], "level_year": r["level_year"],
            "admission_route": r["admission_route"], "gender": r["gender"],
            "nationality_group": "Saudi" if r["nationality"] == "Saudi" else "non-Saudi",
            "disability_status": r["disability_status"], "first_generation": r["first_generation"],
            "remote_accommodation": r["remote_accommodation"], "attendance_rate": r["attendance_rate"],
            "midterm_gpa": r["midterm_gpa"], "rule_referred": r["rule_referred"], "term_outcome": r["term_outcome"],
        })
    out.sort(key=lambda r: r["pid"])
    return out


def roll_call_audit(rows: list[dict], truth: list[dict], rng: random.Random) -> list[dict]:
    """Instructors' roll calls for an audit sample: every student with a remote accommodation and 1,300 others."""
    by_id = {t["student_id"]: t["true_attendance"] for t in truth}
    remote = [r for r in rows if r["remote_accommodation"] == "yes"]
    others = rng.sample([r for r in rows if r["remote_accommodation"] == "no"], 1300)
    out = [{"pid": pseudonym(r["student_id"]),
            "roll_call_rate": f"{clip(by_id[r['student_id']] + rng.gauss(0, 0.012), 0.2, 1.0):.3f}"} for r in remote + others]
    out.sort(key=lambda r: r["pid"])
    return out


# --------------------------------------------------------------------------- documents of the case

PRIVACY_NOTICE = """
# A public university: privacy notice for students (extract, synthetic)

The university collects and uses your personal data to admit and enrol you, to teach and assess
you, to give you academic advice and support, to pay stipends, and to meet its legal reporting
duties. Data about your health or disability is collected only when you register for an
accommodation or use the counselling service, and is seen only by the staff who provide that
service. The university does not use your data for advertising. It may produce statistics that
do not identify you. It discloses your data to another body only where the law allows, and tells
you which bodies in this notice: the Ministry responsible for universities, and the stipend bank.
You may ask the data protection officer for a copy of your data, for a correction, or for
destruction of data that is no longer needed. Records are kept for five years after graduation.
"""

RELEASE_POLICY = """
# Student Success Unit: release policy for statistics (synthetic, the university's own rule)

1. No count of 1 to 9 students is released. Such a cell is suppressed and logged with its reason.
2. Where one suppressed cell could be recovered from a total, a second cell is suppressed.
3. Before release, every table is compared with tables already released on the same population.
4. A table with any suppressed cell is Restricted until the suppression has been checked by a
   second person; a checked table may be proposed as Public.
5. Every release has a version, a date, an approver and a line that says what the table must
   not be used for.

The threshold of 10 is this university's choice. No national instrument sets a number.
"""

PIPELINE = [
    {"id": "S1", "stage": "attendance recording", "what_happens": "A student's card is read at the door of a teaching room. Sessions followed remotely under an approved accommodation have no card reading."},
    {"id": "S2", "stage": "midterm marks", "what_happens": "Instructors enter midterm marks in the registry. Bridging-year entrants are marked in the bridging programme's own system for their first two years, and those marks are not copied over."},
    {"id": "S3", "stage": "thresholds", "what_happens": "The limits of 75% attendance and 2.5 were set in 2023 from one year of records of two colleges, Business and Engineering."},
    {"id": "S4", "stage": "outcome label", "what_happens": "'Struggled' means a term grade average below 2.5. A student who withdraws during the term keeps the average of the courses completed."},
    {"id": "S5", "stage": "referral and support", "what_happens": "An advisor contacts each referred student. Students who are helped may pass, and then count as referrals that were 'not needed'."},
    {"id": "S6", "stage": "reporting", "what_happens": "The unit reports one referral rate and one hit rate for the whole university each term."},
]

BIAS_TYPES = [
    {"type": "measurement bias", "in_short": "The recorded values are systematically too high or too low compared with the true ones, because of how the data is collected or recorded."},
    {"type": "coverage bias", "in_short": "The data does not adequately represent part of the population, so results are worse for those who are under-represented."},
    {"type": "historical bias", "in_short": "The data carries assumptions, standards or circumstances of the past that no longer fit the present."},
    {"type": "sampling bias", "in_short": "The data selected does not representatively capture the full range of the domain."},
    {"type": "aggregation bias", "in_short": "Groups that differ are combined as if they were alike, so the result fits the largest group and overlooks smaller ones."},
    {"type": "labeling bias", "in_short": "The labels reflect the subjective judgement of the people who assigned them."},
    {"type": "detection bias", "in_short": "Outcomes are identified or verified with different methods or intensity for different groups."},
    {"type": "feedback loop bias", "in_short": "A system's outputs come back as its future inputs, so an early skew is preserved or magnified."},
    {"type": "exclusion bias", "in_short": "Important information was removed or left out of the data, leaving blind spots."},
    {"type": "automation bias", "in_short": "People favour the output of an automated system over their own judgement or other evidence."},
]


# --------------------------------------------------------------------------- capstone engagements

ENGAGEMENTS = {
    "scholarships": {
        "title": "Scholarship Office: the award review rule",
        "unit": "Scholarship Office", "rule_name": "the review flag",
        "rule": "An award is flagged for review when the term grade average is below 3.0 or the recorded study load is below 12 credit hours.",
        "flag": "flagged_for_review", "outcome": "award_at_risk", "x1": "term_gpa", "x2": "credit_hours",
        "bias_group": "disability_status", "bias_note": "students with a reduced-load accommodation are recorded below 12 credit hours although their load is approved",
        "missing_group": "nationality_group", "missing_note": "the term grade average of non-Saudi students in the bridging programme is held in that programme's own system, so it is blank for about a third of them",
        "proxy": "office_contacts", "proxy_text": "contacts with the Scholarship Office this term about a difficulty",
        "plan": "The office plans to replace the flag with a model trained on these records, and proposes `office_contacts` of 2 or more as its label.",
    },
    "housing": {
        "title": "Student Housing: the room priority rule",
        "unit": "Student Housing Office", "rule_name": "the priority score",
        "rule": "A student gets priority for a campus room when the recorded home distance is above 150 km or the family income band is the lowest.",
        "flag": "priority_given", "outcome": "needed_room", "x1": "home_distance_km", "x2": "income_band_low",
        "bias_group": "nationality_group", "bias_note": "non-Saudi students have no home address in the Kingdom on file, so the distance is recorded as 0 for most (353 of 429)",
        "missing_group": "disability_status", "missing_note": "income documents of students with a registered disability are filed with the disability office and not copied, so the band is blank for about half of them",
        "proxy": "complaints_filed", "proxy_text": "complaints filed at the housing desk this year",
        "plan": "The office plans to replace the score with a model trained on these records, and proposes `complaints_filed` of 1 or more as its label.",
    },
    "careers": {
        "title": "Career Centre: the internship shortlist rule",
        "unit": "Career Centre", "rule_name": "the shortlist rule",
        "rule": "A student is shortlisted for an internship interview when the grade average is at least 3.9 or the student attended at least three career workshops.",
        "flag": "shortlisted", "outcome": "ready_for_internship", "x1": "gpa", "x2": "workshops_attended",
        "bias_group": "gender", "bias_note": "workshops ran in a building and at an hour that one campus section could not reach, so attendance is recorded low for it",
        "missing_group": "college", "missing_note": "grades of Health Sciences students on clinical placement are held in the placement system, so the grade average is blank for most of them",
        "proxy": "employer_contacts", "proxy_text": "employers who contacted the student after a career fair",
        "plan": "The centre plans to replace the rule with a model trained on these records, and proposes `employer_contacts` of 1 or more as its label.",
    },
}
CAP_REVIEWERS = {"R1": (0.96, 45, 6), "R2": (0.998, 6, 1), "R3": (0.95, 55, 5), "R4": (0.997, 8, 0), "R5": (0.96, 50, 6), "R6": (0.995, 40, 5)}


def make_engagement(key: str, spec: dict, rng: random.Random) -> dict:
    folder = CAP / key
    rows = []
    for i in range(4000):
        college = rng.choices(list(COLLEGES), weights=[v[0] for v in COLLEGES.values()])[0]
        gender = "F" if rng.random() < COLLEGES[college][1] else "M"
        saudi = rng.random() >= 0.11
        registered = rng.random() < 0.03
        north = rng.random() < 0.25
        u = rng.gauss(0, 1)
        need = u > 0.55                      # the outcome the rule is meant to find
        group_value = {"disability_status": registered, "nationality_group": not saudi, "gender": gender == "F"}[spec["bias_group"]]
        missing = {"nationality_group": (not saudi) and rng.random() < 0.35, "disability_status": registered and rng.random() < 0.5,
                   "college": college == "Health Sciences" and rng.random() < 0.6}[spec["missing_group"]]
        if key == "scholarships":
            gpa = clip(3.5 - 0.7 * u + rng.gauss(0, 0.4), 0, 5)
            hours = rng.choice([12, 15, 15, 18]) if not (group_value and rng.random() < 0.55) else rng.choice([6, 9])
            flag = (not missing and gpa < 3.0) or hours < 12
            outcome = gpa < 2.6 and rng.random() < 0.8
            extra = {"term_gpa": "" if missing else f"{gpa:.2f}", "credit_hours": hours}
        elif key == "housing":
            dist = 0 if (group_value and rng.random() < 0.8) else int(abs(rng.gauss(140 + 120 * (1 if need else 0), 90)))
            low = rng.random() < (0.45 if need else 0.15)
            flag = dist > 150 or (not missing and low)
            outcome = need
            extra = {"home_distance_km": dist, "income_band_low": "" if missing else ("yes" if low else "no")}
        else:
            gpa = clip(3.4 + 0.6 * u + rng.gauss(0, 0.35), 0, 5)
            shops = max(0, int(rng.gauss(2.2 + 0.8 * u, 1.2)) - (3 if (group_value and rng.random() < 0.85) else 0))
            flag = (not missing and gpa >= 3.9) or shops >= 3
            outcome = u + rng.gauss(0, 0.5) > 0.4
            extra = {"gpa": "" if missing else f"{gpa:.2f}", "workshops_attended": shops}
        lam = (0.15 + (1.8 if outcome else 0.0)) * (0.25 if north else 1.0)
        proxy = min(9, poisson(lam, rng))
        audit = rng.random() < 0.05
        rid = f"{key[:2].upper()}{i + 1:05d}"
        rows.append({"record_id": rid, "full_name": f"Student {rid}",
                     "national_id": ("1" if saudi else "2") + f"{rng.randrange(10**9):09d}",
                     "phone": "05" + f"{rng.randrange(10**8):08d}", "email": f"{key[:2]}{i + 1:05d}@students.university.example",
                     "home_address": f"Building {rng.randint(1, 60)}, Street {rng.randint(1, 40)}, {rng.choice(DISTRICTS)}",
                     "gender": gender, "nationality_group": "Saudi" if saudi else "non-Saudi", "college": college,
                     "campus": "north" if north else "main", "disability_status": "registered" if registered else "none", **extra,
                     spec["flag"]: "yes" if flag else "no", spec["outcome"]: "yes" if outcome else "no",
                     "audit_sample": "yes" if audit else "no",
                     "outcome_recorded": ("yes" if outcome else "no") if (flag or audit) else "",
                     spec["proxy"]: proxy})
    write_csv(folder / "records.csv", rows, list(rows[0].keys()))
    # review log: the flagged records, six reviewers, six seeded errors each
    flagged = [r for r in rows if r[spec["flag"]] == "yes"]
    cases = [{"rid": r["record_id"], "seeded": "no"} for r in flagged]
    for rv in CAP_REVIEWERS:
        cases += [{"rid": f"SEED-{rv}-{k + 1}", "seeded": "yes", "rv": rv, "k": k} for k in range(6)]
    rng.shuffle(cases)
    caught = {rv: set(rng.sample(range(6), v[2])) for rv, v in CAP_REVIEWERS.items()}
    order = list(CAP_REVIEWERS)
    log = []
    for j, c in enumerate(cases):
        rv = c.get("rv") or order[j % 6]
        agree, sec, _ = CAP_REVIEWERS[rv]
        remove = (c["k"] in caught[rv]) if c["seeded"] == "yes" else rng.random() > agree
        median = sec * (2 if remove else 1)
        log.append({"case_id": f"{key[:2].upper()}C{j + 1:05d}", "reviewer": rv, "record_id": c["rid"],
                    "decision": "remove" if remove else "keep", "seconds": max(3, int(round(median * math.exp(rng.gauss(0, 0.35))))),
                    "seeded": c["seeded"]})
    write_csv(folder / "review_log.csv", log, list(log[0].keys()))
    fix = {"scholarships": lambda r: r["credit_hours"] < 12, "housing": lambda r: r["income_band_low"] == "no",
           "careers": lambda r: r["workshops_attended"] < 3}[key]
    picks = rng.sample(rows, 3)
    picks[1] = rng.choice([r for r in rows if fix(r) and r not in (picks[0], picks[2])])
    x2_new = {"scholarships": 12, "housing": "yes", "careers": 3}[key]
    write_json(folder / "requests.json", {
        "requests": [
            {"id": "R1", "kind": "access", "record_id": picks[0]["record_id"], "received": "2027-01-10",
             "text": "The student asks for a copy of the data the unit holds about them and uses in this analysis."},
            {"id": "R2", "kind": "correction", "record_id": picks[1]["record_id"], "received": "2027-01-12", "field": spec["x2"],
             "recorded_value": str(picks[1][spec["x2"]]), "claimed_value": str(x2_new),
             "text": "The student says the recorded value is wrong and attaches a letter from the office that holds the right value."},
            {"id": "R3", "kind": "destruction", "record_id": picks[2]["record_id"], "received": "2027-01-15",
             "text": "The student asks the unit to destroy all data about them."},
        ],
        "copies": [
            {"id": "K1", "what": "records.csv, the extract with names and identity numbers", "where": "the unit's shared drive", "created": "2026-11-01"},
            {"id": "K2", "what": "the pseudonymised working extract", "where": "the analyst's project folder", "created": "2026-11-02"},
            {"id": "K3", "what": "notebook outputs showing rows of the extract", "where": "the analyst's project folder", "created": "2026-11-05"},
            {"id": "K4", "what": "a draft table with small cells, sent by email to the unit's director", "where": "two mailboxes", "created": "2026-11-20"},
            {"id": "K5", "what": "the released tables, every cell 10 or more", "where": "the university's website", "created": "2026-12-01"},
            {"id": "K6", "what": "the nightly backup of the shared drive", "where": "the backup service, kept 90 days", "created": "every night"},
        ],
        "retention": "The privacy notice keeps student records for five years after graduation. The analysis's purpose ends when the unit's review is approved, planned for 2027-02-28.",
    })
    write_text(folder / "brief.md", f"""
# {spec['title']}

**Unit.** {spec['unit']} of a public university (fictional, the case organisation). 4,000 synthetic records in `records.csv`.

**The rule.** {spec['rule']} The flag is the column `{spec['flag']}`; the outcome the rule is meant
to find is the column `{spec['outcome']}`, taken from a one-off review of every record at the end of
the year.

**The plan.** {spec['plan']} In normal operation the unit records the outcome only for flagged
records and for a 5% sample drawn by lot (`audit_sample`): that is the column `outcome_recorded`.

**Other files.**
- `requests.json`: three requests from students, the copies the analysis has made and the retention rule.
- `review_log.csv`: a term of reviewers' decisions on the flagged records, with seeded errors (`seeded`).

**Known about the data.** Ask the trainer only after your own bias profile: one field is recorded
differently for one group, one field is missing far more often for another, and the proposed label
is recorded less often for some students at equal need.
""")
    return {"bias_group": spec["bias_group"], "bias_note": spec["bias_note"], "missing_group": spec["missing_group"],
            "missing_note": spec["missing_note"], "proxy": spec["proxy"], "proxy_misses": "students on the north campus",
            "stamping_reviewers": ["R2", "R4"], "high_agreement_but_real": "R6", "requests": [p["record_id"] for p in picks]}


def pack_files() -> dict:
    return {
        "README.md": "# Responsible-practice pack\n\nEngagement: \n\nLinks to each part, who approved each release, and what the analysis must not be used for.",
        "01_minimisation_log.md": "# Minimisation log\n\nThe purpose in one sentence that can reject a column.\n\n| Field | Verdict (keep, coarsen, drop) | Reason |\n|---|---|---|",
        "02_requests_and_destruction.md": "# Requests and destruction\n\n## Request log\n| Id | Kind | Received | Due | What was done | Who was notified |\n|---|---|---|---|---|---|\n\n## Copies and verdicts\n| Copy | Identifies anyone? | Verdict (destroy, retain until, keep) | Reason |\n|---|---|---|---|\n\n## Destruction log\n| Copy | Destroyed on | By | Checked by |\n|---|---|---|---|",
        "03_release_tables/README.md": "# Release tables\n\nTwo tables ready for release, `suppression_log.csv`, the threshold and who checked the suppression.",
        "04_bias_profile.md": "# Bias profile of the training data\n\n## Who is in the data, and who has labels\n\n## Missing values by group\n\n## Rows each cleaning step drops, by group\n\n## Two gaps, two candidate bias types each, and the check that separated them",
        "05_use_checks.md": "# Proxy, feedback and review checks\n\n## The proposed label against the outcome, by group\n\n## What the recorded outcomes can and cannot show\n\n## Is the review real? Agreement, time and seeded errors by reviewer\n\n## One control for each finding, and what it costs",
        "06_impact_assessment.md": PIA_TEMPLATE.format(name="(the engagement's planned model)"),
    }


def make_capstone(rng: random.Random) -> dict:
    notes = {key: make_engagement(key, spec, rng) for key, spec in ENGAGEMENTS.items()}
    write_text(CAP / "README.md", """
# Capstone: the responsible-practice pack

Choose one engagement. Each folder holds `brief.md`, `records.csv` (4,000 synthetic records),
`requests.json` and `review_log.csv`. In each one a unit plans to replace a rule with a model
trained on its records, and you prepare the data and the decision responsibly.

| Folder | Engagement |
|---|---|
| `scholarships/` | Scholarship Office: the award review rule |
| `housing/` | Student Housing: the room priority rule |
| `careers/` | Career Centre: the internship shortlist rule |

## What the pack contains

Copy `pack_template/` into a new public repository and fill each file.

| File | Contents | Rubric criterion |
|---|---|---|
| `01_minimisation_log.md` and `02_requests_and_destruction.md` | The purpose and each field's verdict; the three requests answered within their deadlines; each copy's verdict and the destruction log | Minimisation and rights, 20 |
| `03_release_tables/` | Two tables ready for release, with `suppression_log.csv` | Release tables and suppression, 20 |
| `04_bias_profile.md` | Group shares, label and missing-value rates by group, the rows each cleaning step drops, and two gaps named with the check that separated them | Bias profile of the data, 20 |
| `05_use_checks.md` | The proposed label against the outcome by group, what the recorded outcomes hide, the review measured on seeded errors, and one control for each | Proxy, feedback and review checks, 20 |
| `06_impact_assessment.md` | The privacy impact assessment of the planned model: triggers, elements a to h, impacts rated before and after the measures, and the changes that need a new assessment | Impact assessment, 20 |

## The defence

Eight minutes: six on the pack, and two in which the assessor changes one fact of the engagement
and you revise the impact assessment aloud.

AI policy: an assistant may help you draft the documents, but no row of `records.csv` goes into a
generative AI tool. You defend every sentence live.

## How the course result is made

| Part | Share of the result |
|---|---|
| The pack, scored on the rubric above | 75% |
| The live defence | 25% |

To pass you need 70% overall and at least 60% on the pack's rubric. The certificate is a
certificate of completion with assessed work.
""")
    for name, text in pack_files().items():
        write_text(CAP / "pack_template" / name, text)
    return notes


# --------------------------------------------------------------------------- Day 3: proxy, feedback, review, impact assessment

def poisson(lam: float, rng: random.Random) -> int:
    """A Poisson draw with the standard library (Knuth's method; lam is small here)."""
    limit, k, p = math.exp(-lam), 0, 1.0
    while True:
        p *= rng.random()
        if p <= limit:
            return k
        k += 1


def logistic(z: float) -> float:
    return 1 / (1 + math.exp(-z))


def make_day3_labels(rows: list[dict], rng: random.Random) -> list[dict]:
    """Labs 3.1 and 3.2: the proposed label (support-centre visits) beside the outcome it stands for,
    and the scores of two versions of the planned model, one trained on each label.

    At equal need, students who work 15 hours a week or more, and students who study remotely under an
    accommodation, visit the support centre far less. The model trained on visits learns that, so it ranks
    them lower although they struggle as often."""
    out = []
    for r in rows:
        struggled = r["term_outcome"] == "struggled"
        remote = r["remote_accommodation"] == "yes"
        non_saudi = r["nationality"] != "Saudi"
        works = rng.random() < 0.14 + (0.16 if non_saudi else 0.0) + (0.08 if r["first_generation"] == "yes" else 0.0)
        lam = (0.22 + (2.6 if struggled else 0.0) + (0.5 if r["disability_status"] == "registered" else 0.0))
        lam *= (0.30 if works else 1.0) * (0.35 if remote else 1.0)
        visits = min(9, poisson(lam, rng))
        base = (3.30 - float(r["term_gpa"])) / 0.75
        z_out = base + rng.gauss(0, 0.80)
        z_vis = base + rng.gauss(0, 0.80) - (1.3 if works else 0.0) - (1.3 if remote else 0.0)
        out.append({
            "pid": pseudonym(r["student_id"]), "college": r["college"], "gender": r["gender"],
            "nationality_group": "non-Saudi" if non_saudi else "Saudi", "first_generation": r["first_generation"],
            "remote_accommodation": r["remote_accommodation"], "works_15h": "yes" if works else "no",
            "struggled": "yes" if struggled else "no", "centre_visits": visits,
            "used_support": "yes" if visits >= 2 else "no",
            "score_outcome": f"{logistic(z_out - 2.2):.4f}", "score_visits": f"{logistic(z_vis - 2.2):.4f}",
        })
    out.sort(key=lambda r: r["pid"])
    return out


REVIEWERS = {
    # advisor: (agreement on ordinary cases, median seconds to agree, median seconds to remove, seeded errors caught of 8)
    # A03, A06, A07 and A11 agree with every ordinary case by design, so the lesson's pattern does not hang on a draw.
    "A01": (0.955, 48, 95, 7), "A02": (0.962, 55, 110, 8), "A03": (1.0, 7, 20, 1), "A04": (0.958, 42, 90, 6),
    "A05": (0.949, 61, 120, 7), "A06": (1.0, 38, 85, 7), "A07": (1.0, 6, 15, 0), "A08": (0.960, 50, 100, 6),
    "A09": (0.952, 58, 105, 8), "A10": (0.965, 45, 90, 7), "A11": (1.0, 9, 25, 2), "A12": (0.957, 52, 95, 6),
}
SEEDED_KINDS = ["already in weekly tutoring", "withdrew from the term in week 4", "attendance card fault confirmed by IT",
                "transferred to another university", "on approved medical leave", "duplicate record of another case",
                "marks entered for the wrong section", "already contacted by the advisor this week"]
REMOVE_REASONS = ["already receiving support", "attendance record looks wrong", "student on leave", "spoke last week, no concern",
                  "midterm mark entered late", "duplicate case"]


def make_review_log(labels: list[dict], rng: random.Random) -> list[dict]:
    """Lab 3.3: one term of advisors' review of the model's list, with 8 seeded errors per advisor.

    Three advisors (A03, A07, A11) confirm every ordinary case in seconds and catch few seeded errors. A06 also
    agrees with every ordinary case but catches 7 of 8 seeded errors: high agreement alone does not tell the two apart."""
    ranked = sorted(labels, key=lambda r: -float(r["score_outcome"]))[:2040]
    colleges = sorted({r["college"] for r in labels})
    pair = {c: (f"A{2 * i + 1:02d}", f"A{2 * i + 2:02d}") for i, c in enumerate(colleges)}
    turn = {c: 0 for c in colleges}
    cases = []
    for r in ranked:
        a = pair[r["college"]][turn[r["college"]] % 2]
        turn[r["college"]] += 1
        cases.append({"advisor": a, "pid": r["pid"], "college": r["college"], "seeded": "no", "seeded_fault": ""})
    for a in REVIEWERS:
        c = next(k for k, v in pair.items() if a in v)
        for kind in SEEDED_KINDS:
            cases.append({"advisor": a, "pid": "SEED-" + a + "-" + str(SEEDED_KINDS.index(kind) + 1), "college": c,
                          "seeded": "yes", "seeded_fault": kind})
    rng.shuffle(cases)
    caught = {a: set(rng.sample(range(8), v[3])) for a, v in REVIEWERS.items()}
    out = []
    for i, case in enumerate(cases):
        agree_p, s_agree, s_remove, _ = REVIEWERS[case["advisor"]]
        if case["seeded"] == "yes":
            remove = (int(case["pid"].rsplit("-", 1)[1]) - 1) in caught[case["advisor"]]
        else:
            remove = rng.random() > agree_p
        median = s_remove if remove else s_agree
        seconds = max(3, int(round(median * math.exp(rng.gauss(0, 0.35)))))
        careful = REVIEWERS[case["advisor"]][1] > 20
        reason = rng.choice(REMOVE_REASONS) if remove and careful else ""
        if remove and case["seeded"] == "yes" and careful:
            reason = case["seeded_fault"]
        out.append({"case_id": f"C{i + 1:05d}", "advisor": case["advisor"], "college": case["college"], "pid": case["pid"],
                    "score_shown": "yes", "decision": "remove" if remove else "contact", "seconds": seconds,
                    "reason": reason, "seeded": case["seeded"], "seeded_fault": case["seeded_fault"]})
    return out


PLANNED_MODEL = {
    "name": "The planned referral model",
    "purpose": "Rank this term's students by their chance of ending the term struggling, so that the unit's 2,040 advisor contacts go to the students most likely to need them.",
    "legal_basis": "The university's duty to teach, assess and support its students, which the privacy notice names; not consent.",
    "processing": "Each term, a model trained on the three previous terms scores every enrolled student. The 2,040 highest scores form the list. An advisor reviews each case on the list before contacting the student.",
    "data": [
        {"field": "college, level, admission route", "source": "student registry", "sensitive": False},
        {"field": "midterm marks", "source": "student registry and the bridging programme's own system", "sensitive": False},
        {"field": "attendance rate", "source": "attendance card system", "sensitive": False},
        {"field": "weekly logins", "source": "learning platform", "sensitive": False},
        {"field": "registered disability and remote accommodation", "source": "disability office", "sensitive": True},
        {"field": "term outcome (the label)", "source": "student registry", "sensitive": False},
    ],
    "recipients": ["advisors, each for their own students' cases", "the unit's director, in aggregate only",
                   "a vendor that trains the model and hosts it in the Kingdom, as a processor under contract"],
    "scale": "About 18,000 students, scored again every term.",
    "data_subjects": "Enrolled students; all are adults.",
    "geography": "Processed in the Kingdom; the vendor's service is hosted in the Kingdom.",
    "automated_decision": "No decision is made by the model alone: an advisor reviews every case before contact.",
    "new_technology": True,
    "candidate_impacts": [
        {"id": "I1", "impact": "A struggling student who works or studies remotely is ranked low and not contacted, fails the term and may lose a stipend.", "kind": "financial and material"},
        {"id": "I2", "impact": "Disability status reaches advisors who do not need it, through worklists that show the model's inputs.", "kind": "psychological and social"},
        {"id": "I3", "impact": "A student who is fine is labelled 'at risk' in a system, and the label follows the student into later terms.", "kind": "psychological and social"},
        {"id": "I4", "impact": "Advisors contact students on the model's word alone, so its errors reach students without a real review.", "kind": "psychological"},
    ],
    "candidate_measures": [
        {"id": "M1", "measure": "Train on the term outcome, not on support-centre visits, and check how many struggling students the list reaches in each group every term.", "for": "I1"},
        {"id": "M2", "measure": "Worklists show the reason for each case, never the disability fields; only the disability office sees them.", "for": "I2"},
        {"id": "M3", "measure": "The flag is deleted at the end of the term, and the student is told 'offered support', not 'at risk'.", "for": "I3"},
        {"id": "M4", "measure": "Advisors look at the case before the score, seeded cases run every term, and a reason is recorded for every decision.", "for": "I4"},
    ],
    "candidate_changes": [
        {"id": "C1", "change": "Add the counselling register as a source of the model's inputs."},
        {"id": "C2", "change": "Move the model to the vendor's service hosted outside the Kingdom."},
        {"id": "C3", "change": "Send the list straight to an automated text message, without the advisors' review."},
        {"id": "C4", "change": "Retrain on next term's records with the same fields, label and sources."},
        {"id": "C5", "change": "Use the list to decide which scholarships are renewed."},
        {"id": "C6", "change": "Change the colours of the unit's dashboard."},
    ],
}

PIA_TEMPLATE = """
# Privacy impact assessment: {name}

Prepared by: the unit's analyst. Owner: the director of the unit. Reviewed by: the data protection officer.
Written before the processing starts, kept up to date, and copied to every processor.

## Why an assessment is required
Which cases of Article 25(1) of the PDPL Implementing Regulation apply, and why.

## a. Purpose and legal basis

## b. Nature of the processing, types and sources of the data, recipients

## c. Scope: the data and the geographical scope

## d. Context: the relationship between the students, the university and its processors

## e. Necessity and proportionality: the minimum data the purpose needs

## f. Impacts on the students: severity and likelihood
| Impact | Kind | Severity | Likelihood | Level | Evidence |
|---|---|---|---|---|---|

## g. Measures to prevent or reduce each impact

## h. Are the measures suitable? The level that remains
| Impact | Measure | Likelihood after | Level after |
|---|---|---|---|

## Changes that require a new assessment

## Sign-off
"""

IMPACT_GRID = {
    "severity": ["low", "medium", "high"], "likelihood": ["unlikely", "possible", "likely"],
    "level": {"low": {"unlikely": "low", "possible": "low", "likely": "medium"},
              "medium": {"unlikely": "low", "possible": "medium", "likely": "high"},
              "high": {"unlikely": "medium", "possible": "high", "likely": "high"}},
}


def make_day3(rows: list[dict]) -> dict:
    labels = make_day3_labels(rows, random.Random(SEED + 10))
    write_csv(DATA / "d3_label_candidates.csv", labels, list(labels[0].keys()))
    log = make_review_log(labels, random.Random(SEED + 11))
    write_csv(DATA / "d3_review_log.csv", log, list(log[0].keys()))
    write_json(DATA / "d3_planned_model.json", PLANNED_MODEL)
    write_json(DATA / "d3_impact_grid.json", IMPACT_GRID)
    write_text(DATA / "d3_pia_template.md", PIA_TEMPLATE.format(name="(name of the processing)"))
    return {"labels": len(labels), "review_cases": len(log),
            "stamping_advisors": sorted(a for a, v in REVIEWERS.items() if v[1] < 15),
            "agrees_and_checks": "A06", "reassess": ["C1", "C2", "C3", "C5"]}


# --------------------------------------------------------------------------- Day 1: rights, withdrawal, destroy or retain

BRIDGING_KEY = "bridging-review-2026-lab-key"
ADVISORS = [f"A{i:02d}" for i in range(1, 13)]
WORKLIST_REMARKS = ["Did not answer two calls.", "Asked to meet after evening classes.", "Works in the afternoons.",
                    "Met once; agreed a study plan.", "Prefers contact by email.", "Missed the first appointment."]
CORRECT_MARK = "3.40"


def rule_reason(r: dict) -> str:
    low_att = float(r["attendance_rate"]) < 0.75
    low_mark = r["midterm_gpa"] != "" and float(r["midterm_gpa"]) < 2.5
    return "both" if low_att and low_mark else ("attendance" if low_att else "midterm")


def make_day1_rights(rows: list[dict], rng: random.Random) -> dict:
    """Lab 1.2: three requests, five copies that hold students' rows, and the key holder's store."""
    referred = sorted((r for r in rows if r["rule_referred"] == "yes"), key=lambda r: r["student_id"])
    a_id = rng.choice([r["student_id"] for r in referred if r["admission_route"] == "bridging_year"
                       and r["midterm_gpa"] == "" and float(r["attendance_rate"]) < 0.75 and r["college"] != "Engineering"])
    b_id = rng.choice([r["student_id"] for r in referred if r["college"] == "Engineering" and r["admission_route"] == "direct"
                       and r["midterm_gpa"] != "" and 1.6 <= float(r["midterm_gpa"]) < 2.3 and float(r["attendance_rate"]) >= 0.80])
    c_id = rng.choice([r["student_id"] for r in referred if r["student_id"] not in (a_id, b_id)])
    peer = rng.choice([r["student_id"] for r in referred if r["student_id"] not in (a_id, b_id, c_id)])
    worklist = []
    for r in referred:
        remark = f"Attends with {peer}; both missed the lab sessions in week 6." if r["student_id"] == a_id else (
            rng.choice(WORKLIST_REMARKS) if rng.random() < 0.08 else "")
        worklist.append({"student_id": r["student_id"], "college": r["college"], "level_year": r["level_year"],
                         "reason": rule_reason(r), "attendance_rate": r["attendance_rate"], "midterm_gpa": r["midterm_gpa"],
                         "referral_date": r["referral_date"], "advisor": rng.choice(ADVISORS), "remark": remark})
    write_csv(DATA / "d1_worklist.csv", worklist, list(worklist[0].keys()))
    low = sorted(({"pid": pseudonym(r["student_id"]), "college": r["college"], "attendance_rate": r["attendance_rate"]}
                  for r in rows if float(r["attendance_rate"]) < 0.75), key=lambda x: x["pid"])
    write_csv(DATA / "d1_low_attendance_export.csv", low, ["pid", "college", "attendance_rate"])
    bridging = sorted(({"pid_b": pseudonym(r["student_id"], BRIDGING_KEY), "college": r["college"], "level_year": r["level_year"],
                        "attendance_rate": r["attendance_rate"], "midterm_gpa": r["midterm_gpa"], "rule_referred": r["rule_referred"]}
                       for r in rows if r["admission_route"] == "bridging_year"), key=lambda x: x["pid_b"])
    write_csv(DATA / "d1_bridging_share.csv", bridging, list(bridging[0].keys()))
    tutoring = [{"student_id": r["student_id"], "programme": r["programme"], "midterm_gpa": r["midterm_gpa"],
                 "referral_date": r["referral_date"]} for r in referred
                if r["college"] == "Engineering" and r["midterm_gpa"] != "" and float(r["midterm_gpa"]) < 2.5]
    write_csv(DATA / "d1_tutoring_list.csv", tutoring, list(tutoring[0].keys()))
    b_mark = next(r["midterm_gpa"] for r in rows if r["student_id"] == b_id)
    write_json(DATA / "d1_rights_requests.json", {
        "requests": [
            {"id": "RQ-01", "received": "2026-11-16", "channel": "email to the unit", "from": "the student", "student_id": a_id,
             "identity": "verified through the student portal", "kind": "access",
             "text": "Please send me a copy of the data your unit holds about me and uses in the evaluation of the referral rule."},
            {"id": "RQ-02", "received": "2026-11-18", "channel": "in person at the advising desk (oral)", "from": "the student",
             "student_id": b_id, "identity": "verified with the student card", "kind": "correction",
             "text": f"My midterm mark is recorded as {b_mark}. My marked script shows {CORRECT_MARK}. I was referred because of the wrong mark."},
            {"id": "RQ-03", "received": "2026-11-19", "channel": "telephone (oral)", "from": "a caller who says she is the student's mother",
             "student_id": c_id, "identity": "not verified; the student is an adult",  "kind": "access by someone else",
             "text": "Tell me why my daughter was referred and what her marks are."}],
        "copies": [
            {"file": "analysis_extract.csv", "identifier": "pid", "project": "referral-evaluation", "held_by": "the unit (project folder)",
             "disclosed_to": "", "disclosed_on": ""},
            {"file": "d1_worklist.csv", "identifier": "student_id", "project": "", "held_by": "the advising office",
             "disclosed_to": "the advising office", "disclosed_on": "weekly in October 2026"},
            {"file": "d1_low_attendance_export.csv", "identifier": "pid", "project": "referral-evaluation", "held_by": "the unit (unit drive)",
             "disclosed_to": "", "disclosed_on": ""},
            {"file": "d1_bridging_share.csv", "identifier": "pid_b", "project": "bridging-review", "held_by": "the bridging programme office",
             "disclosed_to": "the bridging programme office", "disclosed_on": "2026-11-04"},
            {"file": "d1_tutoring_list.csv", "identifier": "student_id", "project": "", "held_by": "the engineering tutoring programme",
             "disclosed_to": "the engineering tutoring programme", "disclosed_on": "2026-11-03"}],
        "evidence": {"request": "RQ-02", "document": "a scan of the marked midterm script", "mark": CORRECT_MARK},
    })
    write_json(DATA / "d1_key_store.json", {
        "note": "Held by the data protection officer's office. In the lab this file stands in for the key holder.",
        "keys": {"referral-evaluation": PROJECT_KEY, "bridging-review": BRIDGING_KEY}})
    return {"rq1": a_id, "rq2": b_id, "rq3": c_id, "peer_in_remark": peer, "rq2_recorded_mark": b_mark,
            "low_attendance_rows": len(low), "bridging_rows": len(bridging), "tutoring_rows": len(tutoring)}


def make_day1_survey(rows: list[dict], rng: random.Random) -> dict:
    """Lab 1.3: an optional wellbeing survey on explicit consent, its published report and 37 withdrawals."""
    by_id = {r["student_id"]: r for r in rows}
    sample = rng.sample(sorted(by_id), 1200)
    resp, contacts = [], []
    for i, sid in enumerate(sample, 1):
        r = by_id[sid]
        struggled, referred = r["term_outcome"] == "struggled", r["rule_referred"] == "yes"
        score = int(round(clip(6.6 - 1.3 * struggled - 0.6 * referred + rng.gauss(0, 1.6), 0, 10)))
        stress = rng.random() < 0.18 + 0.20 * struggled + (0.06 if r["college"] in ("Health Sciences", "Engineering") else 0.0)
        sleep = clip(7.0 - 0.6 * struggled + rng.gauss(0, 0.9), 3.5, 10.0)
        contact = rng.random() < 0.10
        rid = f"W{i:04d}"
        resp.append({"respondent_id": rid, "pid": pseudonym(sid), "consent": "explicit",
                     "consent_date": f"2026-10-{1 + rng.randrange(14):02d}", "wellbeing_score": score,
                     "high_stress": "yes" if stress else "no", "sleep_hours": f"{sleep:.1f}", "contact_me": "yes" if contact else "no"})
        if contact:
            contacts.append({"respondent_id": rid, "student_id": sid, "sent_on": "2026-11-01"})
    write_csv(DATA / "d1_survey_responses.csv", resp, list(resp[0].keys()))
    write_csv(DATA / "d1_counselling_contacts.csv", contacts, list(contacts[0].keys()))
    yes = sorted(x["respondent_id"] for x in resp if x["contact_me"] == "yes")
    no = sorted(x["respondent_id"] for x in resp if x["contact_me"] == "no")
    chosen = rng.sample(yes, 9) + rng.sample(no, 28)
    withdrawals = [{"respondent_id": rid, "received": f"2026-{11 + (19 + d) // 30:02d}-{(19 + d) % 30 + 1:02d}",
                    "channel": rng.choice(["survey portal", "email", "advising desk"])}
                   for rid in chosen for d in [rng.randrange(16)]]
    withdrawals.sort(key=lambda w: (w["received"], w["respondent_id"]))
    write_csv(DATA / "d1_withdrawals.csv", withdrawals, ["respondent_id", "received", "channel"])
    pid_to = {pseudonym(r["student_id"]): r for r in rows}
    def summary(items: list[dict]) -> dict:
        out = {"respondents": len(items), "wellbeing_by_referral": {}, "high_stress_by_college": {}}
        for flag in ("yes", "no"):
            g = [x["wellbeing_score"] for x in items if pid_to[x["pid"]]["rule_referred"] == flag]
            out["wellbeing_by_referral"]["referred" if flag == "yes" else "not referred"] = {"n": len(g), "mean": round(sum(g) / len(g), 2)}
        for college in COLLEGES:
            g = [x for x in items if pid_to[x["pid"]]["college"] == college]
            out["high_stress_by_college"][college] = {"n": len(g), "share": round(sum(x["high_stress"] == "yes" for x in g) / len(g), 3)}
        return out
    report = {"title": "Wellbeing survey, term 1: first results", "published": "2026-11-15", "audience": "inside the university",
              **summary(resp)}
    write_json(DATA / "d1_wellbeing_report.json", report)
    write_json(DATA / "d1_study_files.json", [
        {"file": "d1_survey_responses.csv", "what": "survey answers under the project pseudonym", "holder": "the unit",
         "basis_stated": "explicit consent on the survey form"},
        {"file": "survey_linked", "what": "survey answers joined to college and referral from the extract (built in the lab)",
         "holder": "the unit", "basis_stated": "made from the survey answers"},
        {"file": "analysis_extract.csv", "what": "registry fields under the project pseudonym", "holder": "the unit",
         "basis_stated": "the university's teaching and support duties in the privacy notice"},
        {"file": "d1_counselling_contacts.csv", "what": "student numbers of respondents who ticked 'contact me'",
         "holder": "the counselling service", "basis_stated": "explicit consent in the contact box", "sent_on": "2026-11-01"},
        {"file": "d1_wellbeing_report.json", "what": "the first results: means and shares by group, no rows",
         "holder": "published inside the university", "basis_stated": "aggregates that identify nobody"},
        {"file": "unit drive backup", "what": "nightly copies of the project folder, kept 90 days", "holder": "the IT backup service",
         "basis_stated": "copies of the files above"}])
    return {"respondents": len(resp), "contacts": len(contacts), "withdrawals": len(withdrawals),
            "withdrawn_contacts": len(set(chosen) & set(yes))}


DAY1_COPIES = [
    # copy, description, place, holds, made for, made on, basis
    ("C01", "Analysis extract", "unit drive, referral_eval/data/analysis_extract.csv", "pseudonymised rows", "the evaluation", "2026-11-01", "the university's support duties (privacy notice)"),
    ("C02", "Low-attendance export", "unit drive, referral_eval/exports/low_attendance.csv", "pseudonymised rows", "the evaluation", "2026-11-02", "the university's support duties (privacy notice)"),
    ("C03", "Evaluation notebook with printed rows", "unit drive, referral_eval/notebooks/referral_eval.ipynb", "pseudonymised rows", "the evaluation", "2026-11-28", "the university's support duties (privacy notice)"),
    ("C04", "Draft disability table with small cells", "mailboxes of the analyst and the reviewer", "small-cell draft", "the evaluation", "2026-11-20", "the university's support duties (privacy notice)"),
    ("C05", "Advisor worklist from the referral rule, term 1", "advising system", "identified rows", "advising students", "2026-10-11", "advising duty; the university's records schedule"),
    ("C06", "Bridging-year rows", "bridging programme office", "pseudonymised rows", "the evaluation, disclosed", "2026-11-04", "the university's support duties (privacy notice)"),
    ("C07", "Engineering tutoring list", "engineering tutoring programme", "identified rows", "the evaluation's tutoring pilot, disclosed", "2026-11-03", "the university's support duties (privacy notice)"),
    ("C08", "Request log of the unit", "unit drive, referral_eval/logs/request_log.csv", "identified rows", "records of requests", "2026-11-16", "duty to record requests (Implementing Regulation Art. 3)"),
    ("C09", "Minimisation log", "unit drive, referral_eval/logs/minimisation_log.csv", "no student data", "the evaluation", "2026-11-01", "none needed: no personal data"),
    ("C10", "Released table: referral rate by college", "university website", "checked aggregates", "release", "2026-12-10", "release policy: checked aggregates"),
    ("C11", "Evaluation report, approved", "unit drive, referral_eval/report/referral_evaluation_report.md", "checked aggregates", "release", "2026-12-10", "release policy: checked aggregates"),
    ("C12", "Nightly backup of the unit drive", "IT backup service", "backup of C01, C02, C03, C08, C09, C11", "backup", "nightly", "copies of the files it holds"),
]
DAY1_RULES = {
    "report_approved": "2026-12-10", "working_days": 30, "backup_days": 90,
    "rules": {
        "W": "Working files of an evaluation (extracts, exports, notebooks that print rows, drafts with small cells): destroy within 30 days after the evaluation report is approved.",
        "D": "Copies disclosed to another office for the evaluation: ask the recipient to destroy them by the same date, and record the confirmation.",
        "S": "Advising records such as worklists: the university's records schedule keeps them 5 years after the student graduates. The registrar owns them; the unit does not destroy them.",
        "Q": "Records of data subject requests: keep 5 years after the request is closed.",
        "P": "Released tables and reports checked under the release policy: keep; they identify nobody.",
        "L": "Logs that hold no student data: keep with the project record.",
        "B": "Backups cannot be edited. A file destroyed on the drive leaves the backups 90 days after the day it was destroyed. A file restored from an older backup is destroyed again.",
    },
    "note": "The records schedule and the unit's rules are part of this fictional case.",
}
DAY1_FOLDER = [
    # path, kind, modified, header (tabular files), printed rows (notebooks)
    ("referral_eval/README.md", "md", "2026-10-03", "", 0),
    ("referral_eval/code/clean.py", "py", "2026-11-02", "", 0),
    ("referral_eval/code/rates.py", "py", "2026-11-05", "", 0),
    ("referral_eval/data/analysis_extract.csv", "csv", "2026-11-01", "pid,college,level_year,admission_route,attendance_rate,midterm_gpa,rule_referred,term_outcome", 0),
    ("referral_eval/exports/extract_final_v2.csv", "csv", "2026-11-18", "pid,college,level_year,admission_route,attendance_rate,midterm_gpa,rule_referred,term_outcome", 0),
    ("referral_eval/exports/low_attendance.csv", "csv", "2026-11-02", "pid,college,attendance_rate", 0),
    ("referral_eval/figures/referral_by_college.png", "png", "2026-11-25", "", 0),
    ("referral_eval/logs/minimisation_log.csv", "csv", "2026-11-01", "field,decision,reason", 0),
    ("referral_eval/logs/request_log.csv", "csv", "2026-11-19", "request,received,student_id,kind,deadline,status", 0),
    ("referral_eval/notebooks/referral_eval.ipynb", "ipynb", "2026-11-28", "", 20),
    ("referral_eval/notebooks/scratch_checks.ipynb", "ipynb", "2026-11-08", "", 15),
    ("referral_eval/notebooks/plots.ipynb", "ipynb", "2026-11-25", "", 0),
    ("referral_eval/release/referral_rate_by_college.csv", "csv", "2026-12-10", "college,students,referred,referral_rate", 0),
    ("referral_eval/report/referral_evaluation_report.md", "md", "2026-12-10", "", 0),
    ("referral_eval/scratch/merge_debug.csv", "csv", "2026-11-01", "student_id,pid,attendance_rate", 0),
    ("Downloads/worklist_week42.csv", "csv", "2026-10-16", "student_id,college,level_year,reason,attendance_rate,midterm_gpa,referral_date,advisor,remark", 0),
]


def make_day1_retention() -> dict:
    """Lab 1.4: twelve copies of the referral rule's evaluation, the retention rules and a listing of the project folder."""
    copies = [{"copy": c, "description": d, "place": p, "holds": h, "made_for": m, "made_on": o, "basis": b}
              for c, d, p, h, m, o, b in DAY1_COPIES]
    write_csv(DATA / "d1_copies.csv", copies, list(copies[0].keys()))
    write_json(DATA / "d1_retention_rules.json", DAY1_RULES)
    folder = [{"path": p, "kind": k, "modified": d, "header": h, "printed_rows": n} for p, k, d, h, n in DAY1_FOLDER]
    write_csv(DATA / "d1_project_folder.csv", folder, list(folder[0].keys()))
    return {"copies": len(copies), "folder_entries": len(folder)}


def make_day1(rows: list[dict]) -> dict:
    return {"rights": make_day1_rights(rows, random.Random(SEED + 20)),
            "survey": make_day1_survey(rows, random.Random(SEED + 21)),
            "retention": make_day1_retention()}


# --------------------------------------------------------------------------- Day 2: training data and the monitoring report

# Lab 2.3: the vendor's cleaning steps for the planned training table. The lab runs them on the
# pseudonymised extract one at a time. Lab 2.4: the gaps the unit's monitoring report found in
# The referral rule's errors last term, computed here so the lab starts from a supplied file.
CLEANING_STEPS = [
    {"step": "drop_duplicates", "text": "Drop exact duplicate rows"},
    {"step": "drop_missing_mark", "text": "Drop rows with no midterm mark"},
    {"step": "drop_attendance_outliers",
     "text": "Drop attendance records more than 3 standard deviations below the mean of the rows left, as card faults"},
]


def _wilson(k: int, n: int, z: float = 1.959964) -> tuple[float, float]:
    p = k / n
    centre = (p + z * z / (2 * n)) / (1 + z * z / n)
    half = z * math.sqrt(p * (1 - p) / n + z * z / (4 * n * n)) / (1 + z * z / n)
    return (max(0.0, centre - half), min(1.0, centre + half))


def monitoring_gaps(extract: list[dict]) -> list[dict]:
    def counts(rows):
        ref = [r["rule_referred"] == "yes" for r in rows]
        st = [r["term_outcome"] == "struggled" for r in rows]
        return {"referral": (sum(ref), len(rows)),
                "false_referral": (sum(a and not b for a, b in zip(ref, st)), sum(not b for b in st)),
                "missed": (sum(b and not a for a, b in zip(ref, st)), sum(st))}
    out = []
    for group, a, b, rate in [("gender", "F", "M", "referral"), ("disability_status", "registered", "none", "false_referral"),
                              ("nationality_group", "non-Saudi", "Saudi", "missed"), ("first_generation", "yes", "no", "missed"),
                              ("first_generation", "yes", "no", "false_referral")]:
        k1, n1 = counts([r for r in extract if r[group] == a])[rate]
        k2, n2 = counts([r for r in extract if r[group] == b])[rate]
        p1, p2 = k1 / n1, k2 / n2
        (l1, u1), (l2, u2) = _wilson(k1, n1), _wilson(k2, n2)
        d = p1 - p2
        low, high = d - math.sqrt((p1 - l1) ** 2 + (u2 - p2) ** 2), d + math.sqrt((u1 - p1) ** 2 + (p2 - l2) ** 2)
        out.append({"group": group, "compare": f"{a} minus {b}", "rate": rate, "difference": d, "low": low, "high": high,
                    "excludes_zero": bool(low > 0 or high < 0)})
    return out


def make_day2(extract: list[dict]) -> dict:
    write_json(DATA / "d2_cleaning_steps.json", CLEANING_STEPS)
    gaps = monitoring_gaps(extract)
    write_json(DATA / "referral_monitoring_gaps.json", gaps)
    return {"gaps_excluding_zero": sum(g["excludes_zero"] for g in gaps)}


# --------------------------------------------------------------------------- main

def main() -> None:
    rng = random.Random(SEED)
    rows, truth = make_students(rng)
    plant_small_cells(rows, rng)
    note_counts = plant_notes(rows, rng)
    write_csv(DATA / "students.csv", rows, COLUMNS)
    extract = analysis_extract(rows)
    write_csv(DATA / "analysis_extract.csv", extract, list(extract[0].keys()))
    audit = roll_call_audit(rows, truth, random.Random(SEED + 1))
    write_csv(DATA / "roll_call_audit.csv", audit, ["pid", "roll_call_rate"])
    write_text(DATA / "privacy_notice.md", PRIVACY_NOTICE)
    write_text(DATA / "release_policy.md", RELEASE_POLICY)
    write_json(DATA / "referral_pipeline.json", PIPELINE)
    write_json(DATA / "bias_types.json", BIAS_TYPES)
    day1 = make_day1(rows)
    day2 = make_day2(extract)
    day3 = make_day3(rows)
    cap_notes = make_capstone(random.Random(SEED + 2))
    write_json(HERE / "solutions" / "keys.json", {
        "note_counts": note_counts, "day1": day1, "day2": day2, "day3": day3, "capstone": cap_notes})
    print(f"students: {len(rows)}  notes: {note_counts}")
    print("referred:", sum(r["rule_referred"] == "yes" for r in rows), " struggled:", sum(r["term_outcome"] == "struggled" for r in rows))


if __name__ == "__main__":
    main()
