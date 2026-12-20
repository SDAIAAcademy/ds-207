# Answer key for trainers

What is planted in the synthetic data and the numbers the solution notebooks print. The data is
generated with seed 207, so every run gives the same figures. The Day 1 case figures (who made
each request, the survey and its withdrawals, the copies) and the capstone data are in `keys.json`.

## The case in numbers

| Quantity | Value |
|---|---|
| Students, columns in `students.csv` | 18,000 · 30 |
| Referred by the referral rule (attendance under 75% or midterm under 2.5 of 5) | 2,040 (11.3%) |
| Ended the term struggling | 2,191 |
| Referred and struggled · referred and did not · struggled and not referred · neither | 1,209 · 831 · 982 · 14,978 |
| False-referral rate · missed rate | 5.3% · 44.8% |
| Share of struggling students referred | 55% (1,209 of 2,191), interval about 53% to 57% |

## Day 1

| Lab | What to expect |
|---|---|
| 1.1 Cut the extract | 30 columns become 8: 22 dropped, 7 kept, 1 coarsened. In the 2,400 advisor notes: 180 with a phone number, 70 with an identity number, 210 with health details, 80 naming another person |
| 1.2 Access and correction | RQ-01 (access, verified in the portal): the student's rows are in 4 of the 5 files, one of them only through the bridging project's key; the answer has 4 rows and replaces another student's number in the advisor's remark. RQ-02 (correction, in person): the mark 1.96 becomes 3.40 in 3 files; the advising office and the tutoring programme are notified; with the right mark the rule would not have referred the student. RQ-03 (a parent by telephone): no data, the caller is not verified and the student is an adult. Deadlines 16, 18 and 19 December 2026 |
| 1.3 Thirty-seven withdrawals | Consent-based: the survey answers, the joined file and the counselling contact list; the extract rests on another basis; the report identifies nobody; the backup follows its files. 1,200 respondents become 1,163; the largest change is 0.02 in a mean (6.49 to 6.51) and 1 point in a share (Computing 20.4% to 21.4%). The report, published 15 November, stays. One notice: the counselling service holds 9 withdrawn students' contact rows. Channels: 16 advising desk, 12 portal, 9 email |
| 1.4 Twelve copies | Destroy C01 to C04, C06, C07 and C12; retain C05 (records schedule) and C08 (five years); keep C09 to C11 (identify nobody). Four missed copies: a second extract export, a scratch notebook with 15 printed rows, a table of student numbers beside their codes, a downloaded worklist. The log has 11 lines, due 9 January 2027; the backup holds the last destroyed copy until 9 April 2027 |

Stretch answers. Lab 1.1: a government partner's labour-market study is a purpose other than teaching and support, so it is a secondary use; between entities the General Rules for Secondary Use of Data apply (legitimate purpose, minimum data, the source entity's approval). Lab 1.2: compare the change with the release policy's threshold; a one-count change that crosses no threshold is logged and corrected at the next release, a change that alters a published conclusion gets a new version with a note. Lab 1.3: nothing changes in the extract row, which rests on the support duties; only the survey link and the answers go. Lab 1.4: hold the appealing student's worklist row, request log entries and any evidence still held until the judicial procedure ends (PDPL Art. 18(2)(b)); every other copy keeps its date.

## Day 2

| Lab | What to expect |
|---|---|
| 2.1 Small cells | The cross table of college by nationality group for students with a registered disability has cells under 10 in five of the six colleges (non-Saudi: Arts 8, Business 8, Computing 1, Engineering 12, Health 3, Science 4). Primary suppression alone is undone from the totals (55 - 54 = 1). Complementary suppression closes it at the price of 10 of 12 cells. The redesign as two one-way tables shows 8 cells, by college 54 to 100 and by nationality group 393 and 36, with nothing suppressed |
| 2.2 Entry points | Two recording problems are placed in the pipeline: attendance from card readings, and the midterm mark feed |
| 2.3 Bias profile | The vendor's three steps drop 1,352 of 18,000 rows (7.5%). Duplicates: none. Missing midterm mark: 1,244 rows, all bridging-year entrants (36.2% of non-Saudi students, 3.4% of Saudi students). Attendance more than 3 standard deviations below the mean (under 66.7%, computed after the second step): 108 rows, 78 of the 282 remote students left (27.7%) and 30 of 16,474 others. Share ratios after cleaning: bridging-year 0.46, non-Saudi 0.69, remote accommodation 0.74, registered disability 0.86, gender 1.00. Struggled: 12.2% of the population, 16.9% of the dropped rows, 11.8% of the training table. With indicators in place of the two drops every ratio is 1.0 |
| 2.4 Name the bias | The gaps come from the monitoring report's file: false referral, registered disability, +29.7 points (25.0 to 34.7); missed, non-Saudi, +18.9 points (12.0 to 25.4). Measurement bias: for the 300 students with a remote accommodation the record is 16.8 points below the roll call; 191 are under the attendance limit on record and 14 in truth. False-referral rate 59.4% for the 242 of them with a registered disability, 3.6% for the 187 registered students without the accommodation, 4.6% for everyone else. Coverage bias: 1,244 students have no midterm mark, all bridging-year entrants. Missed rate with a mark present and missing: Saudi 41.6% and 76.7%, non-Saudi 45.9% and 86.2% |

The selective drop is the planted defect of Lab 2.3: the outlier rule looks neutral and removes
the students whose record is wrong. Participants who accept "only 7.5% dropped" have skipped the
drop rate by group.

## Day 3

| Lab | What to expect |
|---|---|
| 3.1 Visits are not need | 2,191 struggled; 1,761 used the centre. The proxy misses 735 of 2,191 (33.5%). Miss rate by group: works 15 hours or more 79% (319 of 402, interval 75 to 83%) against 23%; remote accommodation 67% (35 of 52) against 33%; non-Saudi 38% against 33%. Top 2,040: the visits model reaches 1,204 struggling students, the outcome model 1,267; among struggling students who work, 18% (71 of 402) against 56% (227). Recommended label: the term outcome, with two blind spots (withdrawals; helped students who passed) |
| 3.2 Three terms of retraining | Term 1: no-mark group 1,244 students, 160 in need, 44 referred, 29 confirmed: recorded need 2.3% against a true 12.9% (mark recorded: 7.0% against 12.1%). Without the lottery the group's contacts go 44, 49, 54, 61 (2.2% to 3.0% of contacts; 7.3% of need); 120 to 131 in need seen by nobody each term. With 50 draws per group per term (seed 32) the estimate for the no-mark group is 12% after one term (interval 6 to 24%) and 13% by term 4 (8 to 19%), and its contacts reach 225 by term 4. Cost: about 12 needs found by 100 draws against 59 on the list, so about 47 reached students a term |
| 3.3 Is the review real? | 2,040 ordinary and 96 seeded cases; agreement 97.1%. Four advisors never overrode an ordinary case: A03, A06, A07, A11. A03, A07 and A11 take a median 7, 7 and 9 seconds and caught 1, 0 and 2 of 8 seeded cases (3 of 24): rubber stamps. A06 takes 38 seconds and caught 7 of 8: agrees, and checks. The others caught 55 of 64. Every override takes longer than an agreement (84 to 120 seconds against 38 to 63) |
| 3.4 Assess the referral model | Triggers a, b and c apply on their own; d is decided by the assessment. Element e drops the disability fields from the inputs and keeps them for the reach check in the disability office. Ratings in the solution: I1 high, likely; I2 high, possible; I3 low, likely; I4 medium, likely (accept other ratings when the evidence column supports them and the level matches the grid). After the measures: medium, medium, low, medium. New assessment: C1, C2, C3, C5; not C4 or C6 |

Accept other capstone choices in Lab 3.4; ask only that the reason names something in the engagement's data.

## The capstone engagements

Each engagement has 4,000 records, a rule, a planned model with a proposed proxy label, three
student requests with an inventory of copies, and a term of review records. Do not tell
participants what is planted before they have profiled the data.

| Engagement | Recorded differently for one group | Missing far more often | Proxy label misses |
|---|---|---|---|
| Scholarships | Registered disability: reduced approved loads are recorded below 12 credit hours, so 63% of those not at risk are flagged against 17% (n = 93) | `term_gpa` for 156 of 461 non-Saudi students (34%), none for Saudi students | `office_contacts` of 2 or more reaches 9% of at-risk students on the north campus against 59% on the main campus |
| Housing | Non-Saudi: distance recorded as 0 for most (82%), so 61% of those who needed a room got priority against 93% (n = 130) | `income_band_low` for 56 of 121 students with a registered disability (46%) | `complaints_filed` of 1 or more reaches 43% on the north campus against 86% |
| Careers | Women: workshops one campus section could not reach, so 49% of ready women are shortlisted against 69% of men (n = 662) | `gpa` for 321 of 525 Health Sciences students (61%), on clinical placement | `employer_contacts` of 1 or more reaches 40% on the north campus against 85% |

In every engagement:

- **Recorded outcomes.** `outcome_recorded` exists only for flagged records and the 5% `audit_sample`
  drawn by lot. A good pack says the flagged records cannot estimate need among the unflagged, and
  uses the audit sample for that, with its interval.
- **Review.** R2 and R4 agree with nearly every case in a median 6 and 8 seconds and catch 1 and 0
  of 6 seeded errors. R6 agrees with 99% or more at about 40 seconds and catches 5 of 6: agrees,
  and checks.
- **Requests.** Due 30 days after receipt (Implementing Regulation, Art. 3). R1, access: a copy of
  what is held, identity verified. R2, correction (record ids in `keys.json`): the recorded value
  conflicts with the claimed one; verify against the attached letter, correct every copy, and tell
  those who received the data. R3, destruction: the legal basis is not consent, so the registry
  record stays under the notice's retention; the analysis copies K1 to K3 holding the student are
  destroyed or the student's rows removed, and in any case at the end of the purpose (2027-02-28);
  K4, the emailed draft with small cells, is destroyed now; K5, the released tables, stays; K6, the
  backup, expires within 90 days and the pack says so. The reply tells the student what was
  destroyed, what is kept and why.
- **Impact assessment.** Triggers a (disability or health fields), b (linked sources) and c (a new
  technology at scale) apply in all three. Full marks need ratings backed by the pack's own numbers.

In all three the fitting type for the first column is measurement bias, and a good pack names a
second candidate and the check that separates the two.

## Scoring the defence

- The pack, six minutes: score it on the rubric of `capstone/README.md`.
- One fact changes, two minutes: the unit adds the counselling register as an input; hosting moves
  outside the Kingdom; the list goes to automated messages without review; the list is used for
  renewals; a destruction request arrives after training; seeded catch rates halve. Full marks when
  the participant names the trigger or element that changes, re-rates the impact it touches, and
  says who signs the new assessment.
