---
course: "Responsible Data Practice in Analytical Work"
code: "DS-207"
version: "2027.6.0"
deck: "day2"
day: 2
language: "en"
view: "trainee"
source: "https://sdaiaacademy.github.io/ds-207/slides/day2.html"
---

# Responsible Data Practice in Analytical Work

## Day 2: Safe outputs and fair data

Release tables that single nobody out, and measure where bias enters the data before anyone trains on it

#### [day2#title] Safe outputs and fair data

*SDAIA Academy · Responsible Data Practice in Analytical Work*

Day 2: Release tables that single nobody out, and measure where bias enters the data before anyone trains on it

Data Science Track · 3 teaching days + capstone day · 4 sessions · 4 labs · DS-207

#### [day2#agenda] Safe outputs and fair data

*Today*

- **Session 1 · Aggregate release and small cells**: An aggregate table can still point at one student
- **Session 2 · Where bias enters**: Bias enters in recording, coverage, labels and use, before any metric
- **Session 3 · Measuring bias in a dataset before training**: Before any model learns from the data, count who is in it, who has labels, who has values missing and whom each cleaning step drops
- **Session 4 · Naming the bias**: Two candidate bias types for a gap, and the check that separates them

#### [day2#review-day1] What happens to a withdrawn respondent's answers?

*Review of Day 1*

**Question:** A respondent withdraws consent to the wellbeing study on 24 November; consent was its only basis. The answers sit under a respondent code. A report of group means was published on 15 November.

- A. Stop using the answers, destroy them, and leave the report as published
- B. Nothing: answers under a code are not personal data
- C. Recall the report and publish it again without the respondent
- D. Keep the answers but mark them, so the analysis can be rerun

#### [day2#approved-extract] Today's extract and the group fields

*Where today starts*

- Yesterday's extract dropped the group fields: its purpose did not need them
- Checks by group **do** need them
- Disability status is health data

- **Log entry L002, approved by the data protection officer.** Gender, nationality group, disability status, first generation and remote accommodation are added for group checks, inside the unit, reported in aggregate.

### Session 1: Aggregate release and small cells

#### [day2#s1] Aggregate release and small cells

*Session 1*

- Explain how a small cell, a total or a rate of 0% or 100% singles out a student
- Apply a threshold rule with complementary suppression and log each suppressed cell
- Choose between suppression, coarser categories and rounding by what the reader loses

Course map: Day 2 of 3, session 1 of 4

#### [day2#aggregates-disclose] How can a table of counts point at one student?

*The idea of this session*

- **A small cell.** A count so low it is a person: 1 in "Computing, non-Saudi, registered disability".
- **A total.** Hide the 1 and print the row total: the reader subtracts and has it back.
- **All or none.** "All 14 students of a programme were referred": no small cell, and each student's status is known.

#### [day2#threshold-rule] A threshold rule: no count from 1 to 9 leaves the unit

*The rule*

- The unit's release policy sets **10**, its own choice
- **No national instrument sets a number.** The national guideline asks that aggregates identify nobody
- Elsewhere: 3 as a floor, 5 or 10 as common minimums

- **Set it higher when.** The attribute is sensitive, people know each other, or more tables on the same population follow.

#### [day2#draft-table] The draft: students with a registered disability, by college and nationality group

*A draft table*

| College | Saudi | non-Saudi | Total |
| --- | --- | --- | --- |
| Arts and Humanities | 65 | 8 | 73 |
| Business | 92 | 8 | 100 |
| Computing | 54 | 1 | 55 |
| Engineering | 81 | 12 | 93 |
| Health Sciences | 51 | 3 | 54 |
| Science | 50 | 4 | 54 |

**5** cells from 1 to 9

> **One student.** The 1 is a health fact about a nameable person.

#### [day2#subtraction-attack] Hide the small cells and keep the totals: is the table safe?

*Attack one*

| College | Saudi | non-Saudi | Total |
| --- | --- | --- | --- |
| Arts and Humanities | 65 | c | 73 |
| Business | 92 | c | 100 |
| Computing | 54 | c | 55 |
| Engineering | 81 | 12 | 93 |
| Health Sciences | 51 | c | 54 |
| Science | 50 | c | 54 |

Hiding a cell's count is suppression; "c" marks it.

```python
55 - 54   # Computing, non-Saudi: 1
54 - 51   # Health Sciences: 3
```

> **All five come back.** Suppression changed how the table looks, not what it reveals.

#### [day2#complementary] How do you stop the subtraction, and what does it cost?

*The repair, and its price*

- Hide a **second** cell in each row and column with one hidden cell: complementary suppression
- Repeat until no subtraction is left
- In the draft: **10 of 12 cells** end up hidden, counts of 50 to 92 among them

- **Redesign beats repair.** Two one-way tables, by college and by nationality group: no cell under 10, nothing hidden.

#### [day2#other-methods] Suppression is one of four tools

*Beyond suppression*

| Method | What it does | What the reader loses |
| --- | --- | --- |
| Coarsen | Merge categories | Detail; often the cheapest loss |
| Suppress | Hide small cells and complements | Cells, sometimes most |
| Round or band | Base of 5; "fewer than 10" | Exactness of every cell |
| Perturb | Small random changes | Trust in each number |

#### [day2#suppression-log] Every suppressed cell has a line in the log

*The evidence*

| Table | Row | Column | Kind | Reason |
| --- | --- | --- | --- | --- |
| T3 | Computing | non-Saudi | primary | count of 1 to 9 |
| T3 | Computing | Saudi | complementary | protects a suppressed cell from subtraction |
| T3 | all | all | redesigned | released as two one-way tables, every cell 10 or more |

> **Second person.** A table with a suppressed cell is checked by someone who did not make it.

#### [day2#check-small-cells] Is this table ready for release?

*Checkpoint*

**Question:** A table of referred students by college and level has one cell of 4. The analyst shows it as "c" and keeps the totals. The threshold is 10. Is the table ready?

- A. Ready: the only small cell is suppressed
- B. Not ready: all totals must be removed from every table
- C. Ready, provided the cell is shown as "fewer than 10"
- D. Not ready: the 4 comes back from its totals until a second cell is suppressed

#### [day2#lab-2-1] Suppress, then attack

Lab 2.1 · 25 min

Apply a threshold rule, recover a suppressed cell from the totals, and repair the table.

[Open in Colab](https://colab.research.google.com/github/SDAIAAcademy/ds-207/blob/main/labs/D2_1_small_cells.ipynb)

- [ ] Count the cells under the threshold in three draft tables (4 min)
- [ ] Suppress them and log each cell with its reason (6 min)
- [ ] Recover a suppressed cell from the totals (4 min)
- [ ] Add complementary suppression and test again (6 min)
- [ ] Redesign the table as two one-way tables and compare (5 min)
- [ ] ✱ Stretch: Round the counts to a base of 5 in place of suppression and compare what a reader loses

### Session 2: Where bias enters

#### [day2#s2] Where bias enters

*Session 2*

- Trace a rule's data from the event to the decision and mark where bias can enter
- Distinguish a recording problem, a coverage problem, a label problem and a use problem
- Measure one entry point with data instead of arguing about it

Course map: Day 2 of 3, session 2 of 4

#### [day2#bias-is-systematic] Bias is a systematic error that falls on some groups more than others

*A working definition*

- **No intent** needed: unequal recording is enough
- It is **not noise**: more data of the same kind keeps it
- It enters **before** any metric is computed

- **The national frame.** SDAIA's AI Ethics Principles start with fairness. The AI Bias Reference Guide names over a hundred types.

#### [day2#six-stages] The rule's data passes six stages, and each is an entry point

*Walk the path*

- **1 · Recording.** A card read at the door
- **2 · Marks.** Midterm marks in the registry
- **3 · Thresholds.** 75% and 2.5, set in 2023
- **4 · Outcome.** "Struggled": a term average below 2.5
- **5 · Use.** An advisor contacts the student
- **6 · Reporting.** One rate for the whole university

> **At each stage, ask:** for whom could this step go wrong more often?

#### [day2#recording-gap] Is the card record right for students who attend remotely?

*Entry point 1, measured*

| Item | Value |
| --- | --- |
| Remote accommodation | 16.8 points |
| Other students | -0.1 points |

- Roll call minus card record, audit of 1,600 students
- Of 300 remote students, **191** are under the 75% limit on the card record
- On the roll call, **14** are

#### [day2#coverage-gap] Who has no midterm mark in the registry?

*Entry point 2, measured*

| Item | Value |
| --- | --- |
| Non-Saudi students | 36.2% |
| Saudi students | 3.4% |

- 1,244 students have no mark; **every one** is a bridging-year entrant
- Their marks sit in the bridging programme's system
- For them, half of the rule cannot fire

> **Where you see it is not where it comes from.** The effect appears under nationality; the cause is the admission route.

#### [day2#thresholds-and-labels] Thresholds from 2023: 75% and 2.5

*Entry point 3*

- **Tuned on two colleges.** Health Sciences has twice their share of struggling students. Thresholds carry their history.

#### [day2#outcome-definition] Who counts as "struggled" is a choice

*Entry point 4*

- **A term average below 2.5.** A student who withdraws early keeps a good average and counts as "ok".

> **What goes wrong.** Treating the outcome column as the truth. It is one more measurement.

#### [day2#use-and-feedback] Use and reporting can bend the data too

*Entry points 5 and 6*

- **5 · Use.** Who answers an advisor's call, and who can come in working hours, changes the next data.
- **6 · Reporting.** One rate for the whole university hides a rule that fails a small group.

#### [day2#measure-not-argue] An entry point is a hypothesis until someone measures it

*Method*

- **An opinion.** "Attendance data is probably unfair to some students." Nobody can act on it or refute it.
- **A measurement.** "For 300 remote students the record is 17 points low; 191 fall under the limit on paper, 14 in fact."

- The audit took **all 300** students of the small group and 1,300 others at random

#### [day2#check-entry-point] Where did the bias enter?

*Checkpoint*

**Question:** A library fines late returns. Evening students are fined twice as often. Returns are logged when staff scan the book; the desk closes before evening classes end, and the drop box is scanned next morning. On these facts, where is the gap from?

- A. Recording: the return time is logged later than the true return for one group
- B. Outcome: evening students return books later
- C. Thresholds: the loan period is too short for evening students
- D. Reporting: the fine rate is reported for all students together

#### [day2#lab-2-2] Four entry points

Lab 2.2 · 25 min

Mark four points where bias can enter the referral data, and measure two of them.

[Open in Colab](https://colab.research.google.com/github/SDAIAAcademy/ds-207/blob/main/labs/D2_2_bias_entry_points.ipynb)

- [ ] Trace the referral rule's data from the event to the referral (5 min)
- [ ] Mark four points where bias can enter (8 min)
- [ ] Measure the attendance record against the roll-call audit (6 min)
- [ ] Measure missing midterm marks by group (4 min)
- [ ] Rank which entry point to check first (2 min)
- [ ] ✱ Stretch: Find a fifth entry point after the referral: who takes up the support that is offered

### Session 3: Measuring bias in a dataset before training

#### [day2#s3] Measuring bias in a dataset before training

*Session 3*

- Compare each group's share of the training data with its share of the population the model will serve
- Compute label rates and missing-value rates by group, and the rows each cleaning step drops by group
- Find a selective row drop and choose a repair that keeps the group

Course map: Day 2 of 3, session 3 of 4

#### [day2#model-learns-data] A model learns the data it is given: check it by group first

*The idea of this session*

**Population** 18,000 students → **Cleaning** three steps → **Training table** 16,648 rows → **Model** next month

> **Recap.** A label is the recorded outcome a model learns to predict; here, whether a student struggled.

> **Four questions per group.** Who is in it? Who has the label? Who has values missing? Whom did each step drop?

#### [day2#four-measures] Four counts by group, each with a warning sign

*Four dataset measures*

| Measure | Computed as | Warning sign |
| --- | --- | --- |
| Share ratio | training share ÷ population share | far from 1.0 |
| Label rate | rows with the label ÷ rows | changes when rows drop |
| Missing rate | empty values ÷ rows, per column | high in one group |
| Drop rate | rows a step removes ÷ rows before it | falls on one group |

#### [day2#seven-percent] The vendor reports 7.5% of rows dropped: is it 7.5% for every group?

*Drops by group*

| Item | Value |
| --- | --- |
| All students | 7.5% |
| Registered disability | 20.3% |
| Remote accommodation | 32.0% |
| Non-Saudi students | 36.4% |
| Bridging-year entrants | 57.7% |

#### [day2#share-ratios] Does the training table give each group its true weight?

*Who is in it*

| Group | Population share | Training share | Ratio |
| --- | --- | --- | --- |
| Bridging-year entrants | 12.0% | 5.5% | **0.46** |
| Non-Saudi students | 10.8% | 7.4% | 0.69 |
| Remote accommodation | 1.7% | 1.2% | 0.74 |
| Registered disability | 2.4% | 2.1% | 0.86 |
| Women | 45.7% | 45.7% | 1.00 |

Bridging-year entrants carry less than half their weight.

#### [day2#label-rates] Label rates differ by group, and the dropped rows struggled more often

*Who has the label*

| Rows | Struggled |
| --- | --- |
| Remote accommodation | 17.3% |
| All other students | 12.1% |
| Rows the steps dropped | 16.9% |
| Training table | 11.8% |

- A rate that differs by group is information
- A rate that **falls when rows are dropped** is a defect of the cleaning
- The model loses the students it most needs

#### [day2#drops-by-step] Run the steps one at a time: which of the three fall on one group?

*Whom each step drops*

| Step | Non-Saudi | Saudi | Remote | Others |
| --- | --- | --- | --- | --- |
| Drop duplicate students | 0% | 0% | 0% | 0% |
| Drop rows with no midterm mark | 36.2% | 3.4% | 6.0% | 6.9% |
| Drop attendance outliers | 0.4% | 0.7% | 27.7% | 0.2% |

> **Read it.** Share of the rows left before each step that the step removes.

#### [day2#outlier-is-a-group] The vendor's outlier rule

*A neutral-looking rule*

- The rule: more than 3 standard deviations below the mean, here under **66.7%**
- The record is 17 points low for remote students
- So the rule drops **78 of 282** remote students, and 30 of 16,474 others

- **Selective row drop.** A step that removes one group far more than others. A defective record looks like an outlier.

#### [day2#flag-not-drop] What replaces the two drop steps

*Repair*

| Problem | The vendor's step | Repair |
| --- | --- | --- |
| No midterm mark | drop the row | keep it, add `mark_missing`, ask for the bridging marks |
| Low attendance | drop as a card fault | keep it, add `attendance_suspect`, fix the remote feed |

> **After the repair** every share ratio is 1.0; the feeds still need fixing.

#### [day2#profile-deliverable] A bias profile is one table a reviewer reads before anyone trains

*The deliverable*

- Per group: shares, ratio, label rate, missing rate
- Per cleaning step: drop rate by group
- A flag rule set in advance, for example a ratio under 0.8

> **0.8 is a convention**, not a legal test. The profile is evidence for Day 3's assessment.

#### [day2#check-profile] What should the analyst do first?

*Checkpoint*

**Question:** A training table for a model that will serve every student: evening-programme students are 14% of the students and 6% of the table. Nothing is trained yet.

- A. Nothing: 6% of a large table is still many students
- B. Find which cleaning step removed them, with its drop rate by group
- C. Weight evening rows by 2.3 and train as planned
- D. Train first, then compare the model's accuracy by group

#### [day2#lab-2-3] A bias profile of the training data

Lab 2.3 · 25 min

Profile the planned training table by group, run the cleaning steps one at a time, and find the step that removes one group.

[Open in Colab](https://colab.research.google.com/github/SDAIAAcademy/ds-207/blob/main/labs/D2_3_bias_profile.ipynb)

- [ ] Compare group shares in the training table with the population (5 min)
- [ ] Compute label rates by group (4 min)
- [ ] Compute missing-value rates by group, column by column (5 min)
- [ ] Run the cleaning steps one at a time and count the rows each drops by group (7 min)
- [ ] Choose a repair for the step that drops one group (4 min)
- [ ] ✱ Stretch: Write the unit's flag rule (for example, a share ratio under 0.8) and apply it to every group of the profile

### Session 4: Naming the bias

#### [day2#s4] Naming the bias

*Session 4*

- Match an observed gap to candidate bias types in the AI Bias Reference Guide
- Design the check that separates two candidate causes
- Say what the check leaves open and who decides the rest

Course map: Day 2 of 3, session 4 of 4

#### [day2#gap-is-not-cause] A gap is an observation; a bias type is an explanation

*The idea of this session*

1. **1 · Observe** a gap, and how sure it is
2. **2 · Name two candidates** that would need different fixes
3. **3 · Design a check** on which they disagree
4. **4 · Run it** and say what stays open

> **What goes wrong.** Stopping at the first name that fits.

#### [day2#monitoring-gaps] Last term's report: the rule's errors in three groups

*The unit's monitoring report*

| Gap | Error rate | Computed as | Difference (95%) |
| --- | --- | --- | --- |
| A · registered disability | False referral | referred ÷ did not struggle | +29.7 points (25.0 to 34.7) |
| B · non-Saudi | Missed | not referred ÷ struggled | +18.9 points (12.0 to 25.4) |
| First generation | Missed | not referred ÷ struggled | +1.1 points (−3.3 to 5.6) |

Two gaps are clear, A and B; the third interval includes zero.

> **Recap.** A 95% confidence interval is the range of values the data leave plausible for a rate; small groups give wide ones.

#### [day2#the-guide] The AI Bias Reference Guide names and defines each type

*The national reference*

| What goes wrong (our wording) | The guide's name |
| --- | --- |
| Recorded values are systematically too high or too low | Measurement bias |
| Part of the population is under-represented | Coverage bias |
| Groups that differ are combined; the result fits the largest | Aggregation bias |
| Past conditions no longer fit the present | Historical bias |

#### [day2#gap-a-candidates] Is the record wrong, or does one limit not fit?

*Gap A · false referrals, registered disability*

- **Measurement bias.** Attendance is **recorded** too low. Prediction: the gap is confined to students with a remote accommodation. Fix the record.
- **Aggregation bias.** The record is right; one 75% limit does not fit this group. Prediction: the gap covers every registered student. Fix the rule.

> **The check.** Split the false-referral rate by remote accommodation.

#### [day2#gap-a-result] Split by remote accommodation: where is the gap?

*Gap A · the check's result*

| Item | Value |
| --- | --- |
| Registered, remote accommodation | 59.4% |
| Registered, no remote accommodation | 3.6% |
| No registered disability | 4.6% |

- False-referral rates
- Intervals: 52.5 to 65.9; 1.7 to 7.7; 4.2 to 4.9
- **Measurement bias:** confined to under-recorded students. Fix the remote attendance feed

#### [day2#gap-b-result] Compare students with a mark and without one: where does the gap go?

*Gap B · missed students, non-Saudi*

| Missed rate | Saudi | non-Saudi |
| --- | --- | --- |
| Mark present | 41.6% (39.4 to 43.9) | 45.9% (37.6 to 54.3) |
| Mark missing | 76.7% (65.8 to 84.9) | 86.2% (77.4 to 91.9) |

- **Candidates:** coverage (no marks) or aggregation (limits that do not fit)
- With a mark, similar rates; without one, about four in five missed
- **Coverage bias.** Bring the bridging marks into the registry

#### [day2#name-decides-fix] Where each conclusion would have led

*Why the name matters*

| If you had concluded | You would have | And then |
| --- | --- | --- |
| "The limit does not fit students with a disability" | Lowered their limit | Missed those who stop attending; record still wrong |
| "The rule does not fit non-Saudi students" | Set limits by nationality | Treated students by nationality; still missed Saudi bridging entrants |
| Measurement and coverage | Repaired two data feeds | Fixed it for everyone the feeds had failed |

#### [day2#check-name-bias] Which check separates the two candidates?

*Checkpoint*

**Question:** A training centre flags trainees with fewer than three logged sessions a week. One branch is flagged three times as often: either its sessions are logged too low, or one limit does not fit its fewer, longer sessions. Which check separates the two?

- A. Recompute the flag rates with confidence intervals
- B. Compare logged sessions with the branch's attendance sheets
- C. Lower that branch's limit and see if the gap closes
- D. Ask the trainers if the rule seems fair

#### [day2#lab-2-4] Two gaps, two names

Lab 2.4 · 25 min

Match two observed gaps to bias types in the national guide and run the check that separates them.

[Open in Colab](https://colab.research.google.com/github/SDAIAAcademy/ds-207/blob/main/labs/D2_4_name_the_bias.ipynb)

- [ ] Read the two gaps and their intervals (3 min)
- [ ] Pick two candidate bias types for each gap (6 min)
- [ ] Design the check that separates them (6 min)
- [ ] Run the two checks (7 min)
- [ ] Record the conclusion and what stays open (3 min)
- [ ] ✱ Stretch: Change the rule to equalise false referrals and report what happens to missed students

#### [day2#wrap-up] Three things to keep

*Day 2*

- **Attack your own table.** Small cells, totals, all-or-none rates. When suppression eats the table, redesign it.
- **Profile the data first.** Shares, labels, missing values and drops by group, before anyone trains.
- **Two candidates and a check.** A gap is not a cause. The name decides the fix, so earn the name.

#### [day2#next] Day 3: bias in use

*Tomorrow*

Today checked the data; tomorrow, how the system is used.

- What the label really measures, and for whom it differs
- What a system's own choices do to its next data, and whether its human review is real
