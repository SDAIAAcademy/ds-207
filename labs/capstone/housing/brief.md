# Student Housing: the room priority rule

**Unit.** Student Housing Office of a public university (fictional, the case organisation). 4,000 synthetic records in `records.csv`.

**The rule.** A student gets priority for a campus room when the recorded home distance is above 150 km or the family income band is the lowest. The flag is the column `priority_given`; the outcome the rule is meant
to find is the column `needed_room`, taken from a one-off review of every record at the end of
the year.

**The plan.** The office plans to replace the score with a model trained on these records, and proposes `complaints_filed` of 1 or more as its label. In normal operation the unit records the outcome only for flagged
records and for a 5% sample drawn by lot (`audit_sample`): that is the column `outcome_recorded`.

**Other files.**
- `requests.json`: three requests from students, the copies the analysis has made and the retention rule.
- `review_log.csv`: a term of reviewers' decisions on the flagged records, with seeded errors (`seeded`).

**Known about the data.** Ask the trainer only after your own bias profile: one field is recorded
differently for one group, one field is missing far more often for another, and the proposed label
is recorded less often for some students at equal need.
