# Career Centre: the internship shortlist rule

**Unit.** Career Centre of a public university (fictional, the case organisation). 4,000 synthetic records in `records.csv`.

**The rule.** A student is shortlisted for an internship interview when the grade average is at least 3.9 or the student attended at least three career workshops. The flag is the column `shortlisted`; the outcome the rule is meant
to find is the column `ready_for_internship`, taken from a one-off review of every record at the end of
the year.

**The plan.** The centre plans to replace the rule with a model trained on these records, and proposes `employer_contacts` of 1 or more as its label. In normal operation the unit records the outcome only for flagged
records and for a 5% sample drawn by lot (`audit_sample`): that is the column `outcome_recorded`.

**Other files.**
- `requests.json`: three requests from students, the copies the analysis has made and the retention rule.
- `review_log.csv`: a term of reviewers' decisions on the flagged records, with seeded errors (`seeded`).

**Known about the data.** Ask the trainer only after your own bias profile: one field is recorded
differently for one group, one field is missing far more often for another, and the proposed label
is recorded less often for some students at equal need.
