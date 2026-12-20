---
course: "Responsible Data Practice in Analytical Work"
code: "DS-207"
version: "2027.5.0"
scope: "course"
language: "en"
view: "trainee"
source: "https://sdaiaacademy.github.io/ds-207/"
---

# Responsible Data Practice in Analytical Work

Handle personal data and fairness in an analysis: cut the extract to its purpose, carry out the rights that reach it, release tables that single nobody out, measure bias in the data before anyone trains on it, check proxies, feedback loops and human review, and write the impact assessment

Participants handle an analytical engagement for a fictional university's student-success unit. They cut an extract to its purpose, treat the pseudonymised extract as the personal data it still is, carry out access, correction and consent-withdrawal requests, and decide what to destroy and what to retain. They suppress small cells in aggregate outputs, measure where bias enters the data before a model is trained (who is in it, who has labels, who each cleaning step drops) and name the bias with the national guide. On the last day they test a planned referral model for a proxy target, a feedback loop and automation bias in its human review, and write the privacy impact assessment that processing health data requires. The law's vocabulary comes from FN-106; measured re-identification risk, differencing attacks and fairness metrics for models are in DS-309.

- **Audience:** Practitioners. Graduates and early-career analysts who have completed the FN courses or passed the placement test, and analysts moving into data science.
- **Prerequisites:** FN-106 Responsible Data and AI Practice in the Kingdom; Computes rates and a confidence interval for a proportion by group in SQL or a dataframe; Has written a short analytical report for a non-specialist reader
- **Case study:** A public university, Student Success Unit: The case organisation is a fictional public university with six colleges. Its Student Success Unit runs a referral rule that refers students to academic support from attendance and midterm marks, and plans to replace it with a model trained on past terms. Its analyst evaluates the rule, answers students' requests about their data, publishes tables and prepares the training data and the impact assessment. All 18,000 student records are synthetic, generated with a fixed seed, and planted with the problems the labs find: identifiers in free-text notes, a student's rows in four of five copies, small cells that a subtraction recovers, attendance that is under-recorded for one group, marks that are missing for another, a cleaning step that drops one group, a label that stands in for need, and a review that rarely disagrees.

## Outcomes

- LO1 (Applied): Cut an analysis extract to what its purpose needs and recognise when a new request is a secondary use, given the 30-column student registry and a stated purpose
- LO2 (Applied): Carry out access, correction and consent-withdrawal requests and the destroy-or-retain duty on a pseudonymised extract and every copy made from it, given a batch of requests and an inventory of copies
- LO3 (Applied): Apply aggregation and small-cell suppression to results tables and check that no student can be singled out, given draft tables by college, nationality and disability status
- LO4 (Applied): Measure where bias enters a dataset before a model is trained (who is in it, who has labels, who has values missing, who each cleaning step drops) and name the bias type behind a gap with the check that separates two candidates, given the referral data and the national bias guide
- LO5 (Applied): Detect a proxy target, a feedback loop and automation bias in a referral system and propose the measurement that keeps each visible, given the rule's history and the advisors' review log
- LO6 (Applied): Prepare a privacy impact assessment for an analysis of sensitive data, with impacts rated by severity and likelihood, measures, residual risk and the changes that trigger a new assessment, given a planned referral model and a template

## Day 1: Personal data in a dataset

Cut the extract to its purpose, keep treating it as personal data, and carry out the rights and duties that reach it

#### [day1#title] Personal data in a dataset

*SDAIA Academy · Responsible Data Practice in Analytical Work*

Day 1: Cut the extract to its purpose, keep treating it as personal data, and carry out the rights and duties that reach it

Data Science Track · 3 teaching days + capstone day · 4 sessions · 4 labs · DS-207

#### [day1#agenda] Personal data in a dataset

*Today*

- **Session 1 · Purpose, minimisation and secondary use**: The purpose decides the fields; a new purpose is a new decision
- **Session 2 · Pseudonymised data and its rights**: A project pseudonym hides the registry number, not the student: access and correction requests still reach every row and every copy
- **Session 3 · Withdrawal: what stops, what stays**: Withdrawal stops processing that rests on consent from now on; it does not undo lawful past work or reach data held on another basis
- **Session 4 · Destroy or retain**: Destroy when the purpose ends, keep only what a law requires or what identifies nobody, and prove it with a log

#### [day1#course-map] The course at a glance

*Responsible Data Practice in Analytical Work*

#### [day1#the-case] One unit, one rule, one analyst and every copy the work leaves

*The case*

- **A public university** (the case organisation): fictional, six colleges, 18,000 students
- **The Student Success Unit** runs **a referral rule** that refers students to academic support
- **You are the unit's analyst**
- Every record is synthetic, made with a fixed seed

| Role | Part in the case |
| --- | --- |
| Director of the unit | Decides whether to extend the referral rule |
| Registrar | Owns the student records |
| Data protection officer | Decides on new purposes |
| Advising office | Contacts referred students |
| Reviewer | Checks each release and each log |

#### [day1#referral-rule] The referral rule refers a student on two signals

*The rule under study*

1. **Attendance** recorded rate below 75%
2. **or midterm mark** below 2.5 out of 5
3. **Referral** an advisor contacts the student

- **18,000** students this term
- **2,040** referred by the rule
- **2,191** ended the term struggling

#### [day1#setup-check] Prove your setup in two minutes

*Before the first lab*

- **Google Colab.** Open `00_setup_check.ipynb` from the course page and run every cell. The first cell clones the course repository.
- **Your laptop.** Clone the repository, then in `labs/` run `uv run jupyter lab` and open the same notebook.

> **What you need.** Python and pandas. No lab calls a model, needs a key or downloads anything beyond the repository.

#### [day1#from-fn106] What this course assumes

*Before we start*

- Personal data identifies a person, directly or by linking; sensitive data, such as health data, has stricter rules.
- The controller decides why and how personal data is processed; here, the university.
- Processing needs a lawful basis: the person's consent, which they may withdraw, or another ground the law lists.
- Data minimisation: use only the data a stated purpose needs, the "minimum necessary".
- A pseudonym replaces an identifier with a code; whoever holds the key can link it back.
- Data subject rights: a person may ask for access to their data, its correction (rectification) or its destruction, answered within 30 days.

From the Personal Data Protection Law and its Implementing Regulation; depth in FN-106.

### Session 1: Purpose, minimisation and secondary use

#### [day1#s1] Purpose, minimisation and secondary use

*Session 1*

- Write a purpose precise enough to decide each field against
- Cut an extract to the fields the purpose needs, keeping, coarsening or dropping each with a reason
- Recognise a secondary use and name what the law and the national rules require before it starts

Course map: Day 1 of 3, session 1 of 4

#### [day1#purpose-sentence] When is a purpose precise enough to decide which columns to keep?

*Purpose*

- **A loose purpose.** "Understand student success." Every one of the 30 columns might help.
- **A precise purpose.** "Evaluate whether the referral rule's term 1 referrals reached the students who ended it struggling, by college and level, to decide on extending it."

- When it can reject a column: it names the **decision**, the **population**, the **measure** and the **breakdown**

#### [day1#keep-coarsen-drop] Every field gets one of three verdicts

*Minimisation*

- **Keep.** The purpose needs it as it is.
- **Coarsen.** The purpose needs a rougher form: a band, a flag, a pseudonym.
- **Drop.** The purpose does not need it. "It might be useful" is not a need.

> **The legal test.** Content limited to the minimum necessary for the purpose.

#### [day1#thirty-to-eight] How many of the registry's 30 columns does the evaluation need?

*The cut in numbers*

- **Kept:** college, level, admission route, attendance, midterm mark, referral, outcome
- **Coarsened:** the student number, into a project pseudonym
- **Dropped:** identity, contact, health, bank and free-text fields, and the exact term grade

| Item | Value |
| --- | --- |
| Dropped | 22 |
| Kept | 7 |
| Coarsened | 1 |

**8 of 30** columns are used.

#### [day1#free-text] Which identifiers in free-text notes can a pattern rule find?

*Personal data detection*

| In 2,400 advisor notes | Notes | Pattern finds it? |
| --- | --- | --- |
| A mobile number | 180 | Yes |
| An identity number | 70 | Yes |
| A health remark | 210 | No |
| Another student's name | 80 | No |

> **So.** A free-text column is dropped whole, not cleaned. Detection tools (regular expressions, Presidio) lower the risk; they do not certify a text.

#### [day1#secondary-use] Old data, a new question

*A new purpose*

- Using data for a purpose other than the one it was collected for is secondary use
- Allowed only in listed cases, such as consent or a public entity acting in the public interest

- **The General Rules for Secondary Use of Data.** For requests between entities: a legitimate purpose that is not profit-seeking, the minimum data, and the source entity's approval.

#### [day1#minimisation-log] The cut is a decision, so it leaves a log

*Recording why*

| Field | Decision | Reason |
| --- | --- | --- |
| `student_id` | coarsen | A project pseudonym keeps one row per student |
| `admission_route` | keep | Many bridging-year entrants have no midterm mark |
| `term_gpa` | drop | The outcome flag already says struggled or not |
| `advisor_note` | drop | Free text cannot be checked field by field |

> **Who reads it.** The registrar, the reviewer, and you, six months later.

#### [day1#check-minimise] Which extract fits the purpose?

*Checkpoint*

**Question:** Purpose: "report the share of first-year students who end the term struggling, by college". Which extract is the minimum?

- A. A pseudonym, the college, the level and the outcome flag, for first-year students
- B. The same, plus the student number and email in case a college follows up
- C. The college, the level, the exact term grade and the date of birth
- D. The college, the level and the outcome flag for all 18,000 students

#### [day1#lab-1-1] Cut the extract

Lab 1.1 · 25 min

Cut an extract to the fields the purpose needs, recording why, and find the identifiers hiding in free text.

[Open in Colab](https://colab.research.google.com/github/SDAIAAcademy/ds-207/blob/main/labs/D1_1_cut_extract.ipynb)

- [ ] Read the purpose and the 30 columns of the registry (3 min)
- [ ] Decide keep, coarsen or drop for each field, with a reason (8 min)
- [ ] Scan the advisor notes for identifiers with rules (5 min)
- [ ] Build the extract with a project pseudonym (6 min)
- [ ] Write the minimisation log (3 min)
- [ ] ✱ Stretch: Decide the fields again for a second purpose, the partner's study, and say what makes it a secondary use

### Session 2: Pseudonymised data and its rights

#### [day1#s2] Pseudonymised data and its rights

*Session 2*

- Explain why a pseudonymised extract is still personal data, and what would make it anonymous
- Find a requester's rows in the extract and in every file made from it, through the holder of the key
- Answer an access request and a correction within the deadline: restrict while checking, correct, and notify those who received the data

Course map: Day 1 of 3, session 2 of 4

#### [day1#pseudonym-is-personal] Is a pseudonymised extract still personal data?

*A word used loosely*

- **Pseudonymised.** Identifiers replaced by a code. Someone holds the key, and each row is still one student.
- **Anonymised.** Re-identification is **impossible**, the controller has assessed that, and keeps assessing it. Only then is it no longer personal data.

> **So.** Your extract is still personal data. Call it a "pseudonymised extract": every right applies.

#### [day1#key-finds-rows] The key that keeps it personal data is also how you find a student's rows

*The other side of the key*

1. **Request** a student number, verified
2. **Key holder** the officer's office computes the project code
3. **Rows** found in every file that uses that code

> **Separation.** The analyst never holds the key. The key holder answers one lookup per request.

#### [day1#every-copy] Every copy made from the extract holds the student's rows

*Where the rows are*

| Copy | Identifier | Held by |
| --- | --- | --- |
| Analysis extract | project code | the unit |
| Advisor worklist | student number | advising office |
| Low-attendance export | project code | analyst's laptop |
| Bridging-year rows | another project's code | bridging programme office |
| Engineering tutoring list | student number | tutoring programme |

#### [day1#what-requests-ask] Each request turns into work on the data

*From right to task*

| Request | The analyst's work |
| --- | --- |
| Access | Find the rows in every copy; send a readable copy |
| Correction | Restrict, verify, correct every copy, notify |
| Consent withdrawal | Stop what rests on consent; keep the rest |
| Destruction | Destroy, or keep with a reason |

#### [day1#access-copy] An access answer is a readable copy of the student's data, and only theirs

*Access*

- A commonly used electronic format; printed if feasible
- One row per file that holds the student, with who holds it
- No data that identifies another person

- **Our practice.** Leave out the project codes: they are internal keys, not the student's data.

#### [day1#another-student] A remark in the requester's worklist row names a second student

*Another student*

- **In the worklist.** "Attends with S017078; both missed the lab sessions in week 6."
- **In the answer.** "Attends with [another student]; both missed the lab sessions in week 6."

> **The rule.** Access must not adversely affect others' rights or disclose data that identifies another individual.

#### [day1#correction-steps] A student contests a mark: four steps, in order

*Correction*

> **The case.** Recorded 1.96, the marked script shows 3.40. Three copies hold the mark; two of them went to other offices.

1. **Restrict** keep the rows, stop using them
2. **Verify** check the evidence, then destroy it
3. **Correct** in every copy
4. **Notify** each party it was disclosed to

#### [day1#correction-ripples] The corrected mark and the evaluation

*After the correction*

**1.96 → 3.40** midterm mark, corrected

- With the right mark and 80% attendance, the rule would not have referred this student
- The referral happened; its record stays true
- The evaluation now counts one referral caused by a recording error

#### [day1#deadlines] Answering an access request: the dates

*Deadlines*

- **16 Nov** access request received
- **16 Dec** answer due, 30 days
- **15 Jan** latest, with one extension

> **The extension.** Up to 30 more days, for disproportionate effort or many requests, told to the student in advance with the reason. Record every request, oral ones too.

#### [day1#identity-check] A parent calls about an adult student

*Who is asking*

- **The call.** The parent asks why she was referred and what her marks are, and knows her number and birth date.
- **Not a verified requester.** No data given. Explain how the student can ask through a verified channel. Log the call.

#### [day1#request-log] The request log shows each right was answered on time

*The evidence*

| Id | Received | Kind | Identity | Due | Outcome |
| --- | --- | --- | --- | --- | --- |
| RQ-01 | 16 Nov | access | portal | 16 Dec | Copy from 4 files |
| RQ-02 | 18 Nov | correction | student card | 18 Dec | 3 copies corrected, 2 offices told |
| RQ-03 | 19 Nov | access by another | not verified | 19 Dec | Refused, channel explained |

#### [day1#check-rights] Where do you look for the student's rows?

*Checkpoint*

**Question:** A verified student asks for their data. The extract uses a project code; a copy sent to another office used a second code. What do you search?

- A. Only the files that carry the student number
- B. The student number and the evaluation's code, in every file
- C. Every file in the inventory, with the key holder's code for each project
- D. The unit's own files; the other office answers for its copy

#### [day1#lab-1-2] Access and correction through the key

Lab 1.2 · 25 min

Find one student's rows in five files through the key holder, answer an access request and carry out a correction with its notices.

[Open in Colab](https://colab.research.google.com/github/SDAIAAcademy/ds-207/blob/main/labs/D1_2_rights_requests.ipynb)

- [ ] Read the three requests and the inventory of copies (4 min)
- [ ] Find the requester's rows through the key holder's lookup (6 min)
- [ ] Answer the access request without disclosing another student (5 min)
- [ ] Restrict, verify and correct a contested mark, then list who to notify (6 min)
- [ ] Log each request with its dates and deadline (4 min)
- [ ] ✱ Stretch: A correction changes a count in a table that was already released: decide whether the release is reissued, and log why

### Session 3: Withdrawal: what stops, what stays

#### [day1#s3] Withdrawal: what stops, what stays

*Session 3*

- Tell which datasets of an analysis rest on consent and which rest on another legal basis
- Apply a withdrawal to the next run of an analysis, to the files that hold the student's rows and to the parties who received them
- Explain why results computed before the withdrawal stay lawful, and what changes at the next refresh

Course map: Day 1 of 3, session 3 of 4

#### [day1#survey-case] An optional survey, run on consent, linked to the extract

*The case*

- **1,200** students answered
- **15 Nov** first results published
- **37** withdrew, from 20 Nov

- Wellbeing score, stress and sleep: health-related, so consent was explicit: a clear yes that can be proven
- Answers joined to college and referral through the project code

#### [day1#basis-per-file] Which files does the withdrawal reach?

*First question*

| File | Basis | Withdrawal reaches it? |
| --- | --- | --- |
| Survey answers | consent | Yes |
| Answers joined to the extract | made from the answers | Yes |
| Counselling contact list | consent | Yes |
| Analysis extract | support duties | No |
| Published report | identifies nobody | No |
| Drive backup | copies | Follows its files |

Withdrawal reaches what rests on consent, file by file.

#### [day1#what-stops] From the withdrawal on, consent-based processing stops

*What stops*

- Stop without undue delay
- Consent was the only basis for the answers, so they are **destroyed**, not only skipped
- Files made from them go with them

> **Not enough.** A filter in the notebook leaves the rows on the drive.

#### [day1#what-stays] The report and the registry row after a withdrawal

*Before the withdrawal*

- **The published report.** Published 15 Nov, before every withdrawal. It is not recalled.
- **The registry extract.** Rests on another basis. The student's row stays; only the survey link goes.

> **Both stay lawful:** work done before the withdrawal, and processing on another basis.

#### [day1#consent-design] Ask for consent only where consent is the basis

*A design lesson*

- **Consent you do not need.** If the registry data were also put "on consent", a withdrawal would seem to reach the referral rule itself.
- **Consent that fits.** An optional survey the student may refuse with no effect on their studies.

#### [day1#next-refresh] New figures are computed on 1,163 respondents

*The next refresh*

| Figure | Published | Refresh |
| --- | --- | --- |
| Mean wellbeing, referred | 5.36 | 5.35 |
| Mean wellbeing, not referred | 6.49 | 6.51 |
| High stress, Computing | 20.4% | 21.4% |

> **Small is not the reason.** The report stays because it was lawful when made.

#### [day1#as-easy] Thirty-seven withdrawals through three channels

*How they withdrew*

- **16** at the advising desk
- **12** in the survey portal
- **9** by email

> **As easy as consenting.** A desk request counts the day it is made. Nobody is sent back to the form.

#### [day1#notify-recipients] Tell each recipient, and ask it to destroy the rows

*Data that left the unit*

- **Counselling service.** Received 103 contact rows; 9 belong to students who withdrew. Ask it to stop and destroy them, and to confirm.
- **Drive backup.** Not edited. The destroyed answers age out on its 90-day cycle.

#### [day1#withdrawal-log] One log line per withdrawal

*The evidence*

| Respondent | Received | Channel | Answers | Counselling |
| --- | --- | --- | --- | --- |
| W0031 | 20 Nov | survey portal | destroyed | not held |
| … | … | … | … | … |
| **37 lines** | 37 destroyed | 9 asked to destroy |  |  |

#### [day1#check-withdraw] What does a withdrawal change?

*Checkpoint*

**Question:** A respondent withdraws after the report is published. The student also has a row in the registry extract. What changes?

- A. The report is recalled and the extract row is deleted
- B. The survey answers are destroyed; the report and the extract row stay
- C. The answers are excluded from new analyses but kept on file
- D. The answers are destroyed and the extract row too

#### [day1#lab-1-3] Thirty-seven withdrawals

Lab 1.3 · 25 min

Apply 37 consent withdrawals to a survey linked to the extract: what stops, what is destroyed, who is told, and which numbers change.

[Open in Colab](https://colab.research.google.com/github/SDAIAAcademy/ds-207/blob/main/labs/D1_3_consent_withdrawal.ipynb)

- [ ] Sort the study's files by their legal basis (4 min)
- [ ] Remove the withdrawn students from the consent-based files and rerun the analysis (7 min)
- [ ] Decide which released numbers stay and which change at the next refresh (6 min)
- [ ] List the recipients to notify and the destruction requests to send (4 min)
- [ ] Log the withdrawals with their dates (4 min)
- [ ] ✱ Stretch: One withdrawing student is also in the registry extract used to evaluate the referral rule: decide what the withdrawal changes there

### Session 4: Destroy or retain

#### [day1#s4] Destroy or retain

*Session 4*

- Decide for each copy of an analysis whether to destroy it, retain it until a stated date, or keep it because it identifies nobody
- Find the copies an analysis leaves behind: extracts, notebook outputs, exports, attachments and backups
- Write destruction log entries that a reviewer can check

Course map: Day 1 of 3, session 4 of 4

#### [day1#purpose-ends] The purpose is met on 10 Dec

*The end of a purpose*

**10 Dec** evaluation report approved

- Destroy without undue delay once the data is no longer needed for its purpose
- Every copy, including backups

#### [day1#reasons-to-keep] Three reasons a copy may outlive the purpose

*The exceptions*

- **It identifies nobody.** Released, checked aggregates may be kept.
- **A rule sets a period.** Keep for that retention period or until the purpose is met, whichever is longer, then destroy.
- **A court case.** Keep what is closely related until the procedure ends.

#### [day1#three-verdicts] Every copy gets one of three verdicts

*Twelve copies*

- **7** destroy
- **2** retain for a set period
- **3** keep: identifies nobody

- **Retain:** the advisor worklist (registrar's schedule) and the request log (five years)
- **Keep:** the released table, the report and the minimisation log

#### [day1#working-files] Working files are the copies nobody thinks of as data

*What goes*

| Copy | Why it is personal data |
| --- | --- |
| Analysis extract | Pseudonymised rows |
| Low-attendance export | Pseudonymised rows |
| Evaluation notebook | Prints 20 rows in its outputs |
| Emailed draft table | Counts that point at students, in two mailboxes |

#### [day1#disclosed-copies] You cannot delete another office's copy; you notify and ask

*Copies sent away*

1. **Notify** the bridging office and the tutoring programme
2. **Ask** destroy by the due date
3. **Record** the confirmation in the log

#### [day1#missed-copies] The project folder holds four copies nobody listed

*The project folder*

| Path | What it holds |
| --- | --- |
| `exports/extract_final_v2.csv` | A second copy of the extract |
| `notebooks/scratch_checks.ipynb` | 15 printed rows |
| `scratch/merge_debug.csv` | Student numbers beside their codes |
| `Downloads/worklist_week42.csv` | A downloaded worklist |

#### [day1#backups] Backups are copies too, and they set the real end date

*Backups*

**10 Dec** report approved → **9 Jan** working files destroyed → **9 Apr** last copy leaves the backups

> **So.** "We deleted it" on 10 Dec would be untrue for four months.

#### [day1#destruction-log] A destruction log a reviewer can check line by line

*The evidence*

| Item | Rule | Due | How | Confirmed by |
| --- | --- | --- | --- | --- |
| C01 extract | W | 9 Jan | delete the file |  |
| C06 bridging rows | D | 9 Jan | ask the office, confirm in writing |  |
| C12 backup | B | 9 Apr | rotation, no edit |  |

> **Eleven lines.** Seven inventory copies and four found in the folder.

#### [day1#court-hold] A court case arrives before the destruction date

*When a case arrives*

- A referred student's appeal reaches a court
- Hold that student's worklist row, the request log entries and the evidence still held
- Destroy them when the judicial procedure ends; log the hold and its release

#### [day1#check-retain] Which copy may the unit keep?

*Checkpoint*

**Question:** The evaluation report was approved. No retention rule covers these copies. Which one may the unit keep?

- A. The pseudonymised extract, since it holds no names
- B. The notebook, once its outputs are hidden on screen
- C. The bridging office's copy, since it is not on the unit's drive
- D. The released referral-rate table, checked so it singles out nobody

#### [day1#lab-1-4] Twelve copies, three verdicts

Lab 1.4 · 25 min

Give each copy of the referral rule's evaluation a verdict (destroy, retain until a date, or keep), find the copies the inventory missed and write the destruction log.

[Open in Colab](https://colab.research.google.com/github/SDAIAAcademy/ds-207/blob/main/labs/D1_4_destroy_or_retain.ipynb)

- [ ] Read the inventory of copies and the retention rules (4 min)
- [ ] Give each copy a verdict with its reason (8 min)
- [ ] Find the copies the inventory missed in the project folder (5 min)
- [ ] Write the destruction log (5 min)
- [ ] Compute the date the last identifying copy goes (3 min)
- [ ] ✱ Stretch: A student's appeal reaches a court: decide which copies the case puts on hold and until when

#### [day1#wrap-up] Three things to keep

*Day 1*

- **The purpose cuts the data.** Keep, coarsen or drop, with a reason in a log.
- **Rights reach every copy.** A pseudonymised extract is personal data. Find the rows through the key holder.
- **Every copy has an end.** Destroy, retain for a set period, or keep because it identifies nobody. Log it.

#### [day1#next] Day 2: safe outputs and fair data

*Tomorrow*

A table that looks harmless and points at one student. Data that fails one group, found before any model is trained.

- Bring: your setup, working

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

## Day 3: Bias in use and the impact assessment

Check what the label stands for, what the system feeds back to itself and whether its human review is real, then write the impact assessment

#### [day3#title] Bias in use and the impact assessment

*SDAIA Academy · Responsible Data Practice in Analytical Work*

Day 3: Check what the label stands for, what the system feeds back to itself and whether its human review is real, then write the impact assessment

Data Science Track · 3 teaching days + capstone day · 4 sessions · 4 labs · DS-207

#### [day3#agenda] Bias in use and the impact assessment

*Today*

- **Session 1 · Proxy targets**: A label that is easy to record can stand in for the need it was meant to measure, and fail one group more than the others
- **Session 2 · Feedback loops**: When the system decides whose outcome gets recorded, next year's data confirms this year's choices
- **Session 3 · Automation bias and human review**: A review that agrees with the system almost every time may be a stamp, not a check
- **Session 4 · The impact assessment for sensitive data**: Health data, linked sources or automated decisions need a written assessment before the work starts, and again when it changes

#### [day3#review-day2] What does the analyst report first?

*Review of Day 2*

**Question:** A vendor's training pipeline drops every row with no midterm mark: 1,244 of 18,000 rows, 7%. The vendor says the model loses little data. What does the analyst report first?

- A. The 7% overall, with its interval
- B. The share of rows dropped in each group, before training starts
- C. The model's accuracy on the remaining rows
- D. Fill the missing marks with the average mark

#### [day3#the-plan] The unit plans to replace its referral rule with a model trained on past terms

*Today's case*

1. **Train** on three past terms
2. **Score** all 18,000 students
3. **List** the 2,040 highest scores
4. **Review** an advisor checks each case

- **Session 1.** What does the label stand for?
- **Session 2.** What does the system feed back to itself?
- **Session 3.** Is the human review real?

### Session 1: Proxy targets

#### [day3#s1] Proxy targets

*Session 1*

- Tell the decision's real target from the proxy that the data records
- Measure how far the proxy and the target disagree, by group
- Choose a better label or a correction, and state what it still misses

Course map: Day 3 of 3, session 1 of 4

#### [day3#target-and-proxy] A model learns the label it is given, not the decision you meant

*What the label stands for*

- **The target.** What the decision needs: the students who will struggle without support.
- **What is recorded.** A proxy label is recorded and stands in for the target. Arabic: تسمية بالوكالة.

> **The question.** For whom does the proxy differ from the target?

Later, in DS-310: proxies for a late outcome when a question is framed, and guarding one that carries a target.

#### [day3#cost-as-need] A health system ranked patients by past cost of care

*A published case*

- The target was health need; the label was cost
- Patients with less access to care cost less at the same illness
- At the same score, Black patients were considerably sicker
- Removing the disparity would raise their share of extra help from 17.7% to 46.5%

#### [day3#visits-label] The vendor proposes "used the support centre" as the label

*The vendor's proposal*

- **Why it appeals.** Recorded for every student, early in the term, and cheap. Two in three struggling students used the centre.
- **What it records.** Two or more visits to a centre that opens in working hours. It records access to support, not need for it.

#### [day3#cross-the-labels] How many struggling students does the proxy miss?

*Measure it*

|  | Used the centre | Did not |
| --- | --- | --- |
| Struggled | 1,456 | 735 |
| Did not struggle | 305 | 15,504 |

> **A third.** 735 of 2,191 struggling students never reach the label.

#### [day3#who-is-missed] Whom does the proxy miss?

*By group*

| Item | Value |
| --- | --- |
| Do not work | 23% (21 to 25) |
| Non-Saudi | 38% (32 to 45) |
| Remote accommodation | 67% (54 to 79) |
| Work 15 hours or more | 79% (75 to 83) |

Share of struggling students the proxy misses, with 95% intervals.

> **The pattern.** The misses fall on students who cannot come in working hours.

#### [day3#two-lists] Do the two models reach the same students?

*What the model does with it*

| Model trained on | Struggling students reached | Of those who work |
| --- | --- | --- |
| Support-centre visits | 1,204 | 18% |
| The term outcome | 1,267 | 56% |

> **The lesson.** One overall hit count would approve either model.

#### [day3#how-it-learns] The model never sees "works", and still learns to rank workers low

*No column needed*

- Fewer daytime logins, classes at the edges of the day, fewer visits
- Each goes with working, and each predicts the visits label
- Deleting a column does not delete what other columns carry

#### [day3#choose-the-label] Three tests for a label

*Choosing a label*

| Test | Visits | Term outcome |
| --- | --- | --- |
| Recorded whether or not a service was used? | No | Yes |
| Close to what the decision must prevent? | No | Yes |
| Similar reach in every group you can check? | No | Yes |

#### [day3#still-misses] A better label still misses students, so write down whom

*State the blind spots*

- **Withdrawals.** A student who withdraws keeps the average of finished courses and can count as "ok".
- **Students who were helped.** Support that works lifts the grade, so the referral looks unnecessary. Session 2.

#### [day3#check-proxy] Which evidence shows a proxy problem?

*Checkpoint*

**Question:** A model trained on support-centre visits and one trained on the term outcome reach 1,204 and 1,267 struggling students. Which further evidence shows that the visits label is a problem?

- A. A significance test on the difference of 63 students
- B. The visits model's higher accuracy on its own label
- C. The model has no field for working hours
- D. Its reach among struggling students who work: 18% against 56%

#### [day3#lab-3-1] Visits are not need

Lab 3.1 · 25 min

Compare a label built from support-centre visits with the outcome it stands in for, by group, and see whom a list ranked on it misses.

[Open in Colab](https://colab.research.google.com/github/SDAIAAcademy/ds-207/blob/main/labs/D3_1_proxy_target.ipynb)

- [ ] Read the proposed label and the decision it serves (3 min)
- [ ] Cross the proxy with the outcome it stands for (5 min)
- [ ] Compute by group how often the proxy misses a struggling student (6 min)
- [ ] Rank students on each label and compare who reaches the top of the list (7 min)
- [ ] Recommend a label and state what it still misses (4 min)
- [ ] ✱ Stretch: Build a label that combines the two and say what new error it brings

### Session 2: Feedback loops

#### [day3#s2] Feedback loops

*Session 2*

- Recognise a feedback loop in which a system's choices produce its next labels
- Simulate several terms of retraining on the outcomes the system itself selected
- Keep a share of decisions drawn by lot, and measure what it reveals

Course map: Day 3 of 3, session 2 of 4

#### [day3#loop-defined] A feedback loop: the system's choices become its next training data

*Output becomes input*

1. **The list** chooses whom an advisor sees
2. **The record** need is noted for those students
3. **Retraining** learns from those records

> **Arabic.** حلقة تغذية راجعة.

#### [day3#selective-labels] The advisors' records of need

*What gets recorded*

- A referred student: the advisor records "needed support" or not
- A student not referred: nothing is recorded
- In the training data, "nothing recorded" reads as "no need"

> **The name.** Outcomes recorded only where a past decision looked: selective labels.

#### [day3#what-records-say] The records say students without a midterm mark rarely need support

*After term 1*

| Group | Students | Referred | Recorded need | True need |
| --- | --- | --- | --- | --- |
| Mark recorded | 16,756 | 1,996 | 7.0% | 12.1% |
| No midterm mark | 1,244 | 44 | 2.3% | 12.9% |

#### [day3#the-loop-rule] Three terms of retraining, in three assumptions

*The simulation*

- Each group's referrals confirm need as often as in term 1
- Need is recorded only for referred students
- Next term, a group's contacts follow its share of confirmed needs

#### [day3#loop-result] Does retraining let the group catch up?

*Result*

| Term | Contacts, no midterm mark | Share of contacts | In need, seen by nobody |
| --- | --- | --- | --- |
| 1 | 44 | 2.2% | 131 |
| 2 | 49 | 2.4% | 128 |
| 4 | 61 | 3.0% | 120 |

> **The loop locks in the first choice.** Their share of all need: 7.3%, in every term.

#### [day3#quiet-loop] What a check of the records sees

*Validation*

- Every record is accurate about the student it describes
- Accuracy on recorded cases stays high every term
- The missing need is in students nobody looked at: nothing in the records shows it

#### [day3#help-hides-itself] A referred student who was helped

*A second loop*

- **What happened.** The advisor helped, and the student passed.
- **What the record says.** Referred, passed: a false alarm. Retraining refers students like this one less.

#### [day3#draw-by-lot] Spend a few contacts on students drawn by lot

*The control*

- 50 students from each group every term, whatever the model says
- An advisor checks them exactly like listed students
- Their need is an estimate the model did not choose

#### [day3#lot-reveals] The records say 2.3%: what need does the lottery find?

*What it shows*

| Term | Need found by lot, no mark | 95% interval | Their contacts |
| --- | --- | --- | --- |
| 2 | 12% | 6 to 24% | 97 |
| 4 | 13% | 8 to 19% | 225 |

> **The records' 2.3% was never the need.**

#### [day3#lot-cost] What does the lottery cost each term?

*The price*

- **12** in need, found by 100 draws
- **59** the same 100 contacts on the list
- **47** fewer students reached: the price of seeing the loop

#### [day3#check-loop] What breaks the loop?

*Checkpoint*

**Question:** After three terms of retraining, students without a midterm mark get 3% of contacts. Their share of need is 7%. Every recorded case is accurate. What lets the unit see their real need?

- A. Contacts drawn by lot in each group, recorded like listed cases
- B. Retraining on more terms of records
- C. An audit of the accuracy of the recorded cases
- D. Giving the group's few records a higher weight in training

#### [day3#lab-3-2] Three terms of retraining

Lab 3.2 · 25 min

Simulate three terms in which advisors record need only for referred students and contacts are reallocated on those records, then add a share drawn by lot.

[Open in Colab](https://colab.research.google.com/github/SDAIAAcademy/ds-207/blob/main/labs/D3_2_feedback_loop.ipynb)

- [ ] Read how labels are recorded after a referral (3 min)
- [ ] Run three terms of retuning on the recorded labels (7 min)
- [ ] Track the referral share and the hidden need by group (6 min)
- [ ] Add referrals drawn by lot and run the three terms again (6 min)
- [ ] State the cost of the lottery and what it reveals (3 min)
- [ ] ✱ Stretch: Change the size of the share drawn by lot and find the smallest one that still shows the drift

### Session 3: Automation bias and human review

#### [day3#s3] Automation bias and human review

*Session 3*

- Measure whether reviewers add information: agreement, overrides, time per case and results on seeded cases
- Tell a reviewer who rubber-stamps from a system that is simply right
- Design a review that can disagree: a first look without the score, seeded cases and recorded reasons

Course map: Day 3 of 3, session 3 of 4

#### [day3#automation-bias] A reviewer can follow the system when it is wrong, in two ways

*Trusting the system*

- **Omission.** Missing a problem because the system did not flag it.
- **Commission.** Acting on a wrong output, against other evidence.

> **The name.** This is automation bias. Arabic: تحيُّز الأتمتة.

#### [day3#review-claim] "An advisor reviews every case" is a claim, so measure it

*The plan's safeguard*

- Session 4's assessment of the plan will rely on it
- It decides whether a decision is made solely by automated processing
- The unit ran the model for one term, and twelve advisors reviewed it

#### [day3#agreement-headline] Advisors agreed with the list on 97.1% of cases

*The headline*

- **The list is right.** Advisors check, and rarely find a reason to disagree.
- **Nobody looks.** Advisors confirm without reading the case.

> **Both explanations predict 97.1%.** Look for evidence on which they disagree.

#### [day3#by-advisor] Four of twelve advisors agreed with every case the model listed

*By advisor*

| Advisor | Agreement | Median seconds |
| --- | --- | --- |
| A03 | 100% | 7 |
| A06 | 100% | 38 |
| A07 | 100% | 7 |
| A11 | 100% | 9 |
| Other eight | 92 to 99% | 43 to 63 |

#### [day3#time-per-case] A real override takes about twice as long as an agreement

*Time*

| Item | Value |
| --- | --- |
| Agree, careful advisors | 38 to 63 s |
| Override, careful advisors | 84 to 120 s |
| Agree, A03, A07, A11 | 7 to 9 s |

#### [day3#seeded-cases] Seeded cases: wrong cases planted where only a reader will see them

*Cases with a known answer*

- Eight per advisor in the term, unannounced
- A graduated student, a duplicate, a student on approved leave
- Each should be removed; catching one takes reading the record

#### [day3#seeded-results] Who catches the seeded cases?

*The check that separates them*

| Item | Value |
| --- | --- |
| A03, A07, A11 | 3 of 24 |
| A06 | 7 of 8 |
| Other eight | 55 of 64 |

> **Verdict.** A06 agrees and checks. The other three are a rubber stamp.

#### [day3#design-to-disagree] Design a review that is able to disagree

*Design*

| Change | Measure |
| --- | --- |
| Record a first view before the score is shown | Share of first views that differ from the list |
| Seeded cases every term | Catch rate by advisor, with its interval |
| A reason for every removal | Reasons that a second advisor can check |

> **Never** set a target for override rates: advisors will override to meet it.

#### [day3#check-review] Which evidence separates the two explanations?

*Checkpoint*

**Question:** Two advisors each agreed with all of their roughly 150 cases. The unit asks whether either is rubber-stamping the list. Which evidence separates a careful reviewer from a rubber stamp?

- A. Their agreement rates over a longer period
- B. An override target of 5% for each advisor
- C. Their catch rates on seeded cases, with time per case
- D. The share of the students they contacted who struggled

#### [day3#lab-3-3] Is the review real?

Lab 3.3 · 25 min

Read a term of advisors' review records, measure agreement, overrides and time per case, and score the review on seeded cases.

[Open in Colab](https://colab.research.google.com/github/SDAIAAcademy/ds-207/blob/main/labs/D3_3_review_log.ipynb)

- [ ] Read the review log and how cases reach a reviewer (3 min)
- [ ] Compute agreement and override rates by reviewer (6 min)
- [ ] Compare time per case for agreements and overrides (4 min)
- [ ] Score each reviewer on the seeded cases (7 min)
- [ ] Propose two changes to the review and the measure for each (5 min)
- [ ] ✱ Stretch: Estimate how many seeded cases a term needs to tell a 90% catch rate from 60%

### Session 4: The impact assessment for sensitive data

#### [day3#s4] The impact assessment for sensitive data

*Session 4*

- Recognise when an analysis needs an impact assessment under the PDPL Implementing Regulation
- Write the assessment's elements for a planned analysis: purpose and basis, data and sources, necessity, impacts with severity and likelihood, and measures
- Name the changes in scope or design that trigger a new assessment, and choose the capstone engagement

Course map: Day 3 of 3, session 4 of 4

#### [day3#when-required] Any one of four cases requires a written assessment

*When it is required*

> **The term.** Before processing starts, the controller writes down the harm the processing may do to people and how to reduce it. That document is a privacy impact assessment.

|  | Implementing Regulation, Article 25(1) |
| --- | --- |
| a | Processing sensitive data |
| b | Collecting, comparing or linking datasets from different sources |
| c | Large-scale, repetitive processing: new technology, automated decisions, monitoring, or people lacking capacity |
| d | A product or service likely to cause serious harm to privacy |

#### [day3#which-apply] The four cases, applied to the referral model

*The referral model*

- **a.** Disability fields from the disability office are health data
- **b.** Five sources linked: registry, bridging system, cards, platform, disability office
- **c.** 18,000 students every term, a new technology, an automated list
- **d.** Decided by the assessment itself

> **Three of the four apply**, each enough on its own.

#### [day3#elements] Eight elements, from purpose to whether the measures fit

*What it contains*

- **a** Purpose and legal basis
- **b** Nature, data types, sources, recipients
- **c** Scope, including geography
- **d** Context: students, university, processors

- **e** Necessity and proportionality
- **f** Impacts: severity and likelihood
- **g** Measures
- **h** Whether the measures are suitable

> **Recap.** A processor handles personal data on the controller's behalf; here, the vendor.

#### [day3#necessity] Where the disability fields go

*Element e*

- **Model inputs.** College, level, admission route, midterm marks, attendance, logins. The label: the term outcome.
- **Held by the disability office.** Disability and accommodation fields, used only to check reach by group, in aggregate.

#### [day3#rating-grid] Rate each impact by severity and likelihood

*Element f*

| Severity | Unlikely | Possible | Likely |
| --- | --- | --- | --- |
| High | medium | high | high |
| Medium | low | medium | high |
| Low | low | low | medium |

> **Rate twice.** Before the measures and after them.

#### [day3#evidence-ratings] The day's measurements are the evidence for the ratings

*Ratings you can check*

| Impact | Rating | Evidence |
| --- | --- | --- |
| I1 Working students not contacted | high, likely | Visits label reaches 18% of them |
| I2 Disability status shown to advisors | high, possible | Worklists show model inputs |
| I3 "At risk" label follows a student | low, likely | On the outcome list, 773 of 2,040 did not struggle |
| I4 Contact on the model's word alone | medium, likely | 3 of 24 seeded cases caught |

#### [day3#measures-residual] The four measures and the levels they leave

*Elements g and h*

| Impact | Measure | Level before | Level after |
| --- | --- | --- | --- |
| I1 | Outcome label; reach by group each term | high | medium |
| I2 | Worklists never show disability fields | high | medium |
| I3 | Flag deleted at term end; "offered support" | medium | low |
| I4 | First view before score; seeded cases | high | medium |

> **Each measure lowers likelihood;** most severity remains.

#### [day3#solely-automated] Where consent is the basis, these cases need it explicit

*Consent and automation*

- Processing sensitive data
- Decisions made solely on automated processing
- A rubber-stamp review can make a decision solely automated in practice

#### [day3#reassess] Copy it to the vendor, and assess again when the processing changes

*A living document*

- **New assessment.** A counselling register added. Hosting moved abroad. Texts sent without review. The list used for scholarships.
- **No new one.** Retraining with the same fields, label and sources. New dashboard colours.

#### [day3#capstone-choice] Choose your engagement today

*The capstone*

- **Scholarships.** The award review rule.
- **Housing.** The room priority rule.
- **Careers.** The internship shortlist rule.

Each: 4,000 records, three student requests, a review log and a planned model.

#### [day3#check-pia] Does the change need a new assessment?

*Checkpoint*

**Question:** The assessment is signed. The unit now wants to add the counselling register as a model input, to improve accuracy. The vendor says the model is the same. What does the analyst do?

- A. Record the change in the log; the model is unchanged
- B. Assess again before the register is used, and send the vendor the new copy
- C. Ask students for consent and keep the signed assessment
- D. Use the register for a term, then assess with real results

#### [day3#lab-3-4] Assess the referral model

Lab 3.4 · 25 min

Write the impact assessment of the planned referral model from the template, rate four impacts and choose the capstone engagement.

[Open in Colab](https://colab.research.google.com/github/SDAIAAcademy/ds-207/blob/main/labs/D3_4_impact_assessment.ipynb)

- [ ] Decide which triggers of the regulation apply (4 min)
- [ ] Fill purpose, basis, data, sources and recipients (5 min)
- [ ] Rate four impacts by severity and likelihood (7 min)
- [ ] Choose a measure for each and rate what remains (5 min)
- [ ] List the changes that trigger a new assessment and choose the capstone case (4 min)
- [ ] ✱ Stretch: Rewrite the assessment after the unit adds the counselling register as a source

#### [day3#wrap-up] Three things to keep

*Day 3*

- **Check the label by group.** Cross the proxy with the outcome, and compare reach at equal need.
- **Keep part of the data independent.** Cases the system did not choose show what it misses. Know their cost.
- **Measure the safeguards.** Seeded cases test the review; evidence backs each rating in the assessment.

#### [day3#next] The capstone: your pack, defended

*Next*

Six parts for one engagement, in a public repository, and eight minutes in front of an assessor who will change one fact.

- Before the day: build the pack from the template
- Rehearse revising your impact assessment after one changed fact

## Capstone: Capstone: the responsible-practice pack

Eight-minute defences: six to present the pack, two for the assessor's changed fact

#### [capstone#title] Capstone: the responsible-practice pack

*SDAIA Academy · Responsible Data Practice in Analytical Work*

Capstone: Eight-minute defences: six to present the pack, two for the assessor's changed fact

Data Science Track · 3 teaching days + capstone day · 6 min talk and demo · 2 min Q&A · DS-207

#### [capstone#agenda] How the defences run

*Capstone*

- **Expectations and final prep**: the rubric, the format, one last look at the impact assessment
- **Defences**: eight minutes each: the pack, then one changed fact
- **Review and closing**: peer feedback, the trainer's review, what next

#### [capstone#rubric] The rubric

*How the pack is scored*

| Item | Value |
| --- | --- |
| Minimisation and rights | 20% |
| Release tables and suppression | 20% |
| Bias profile of the data | 20% |
| Proxy, feedback and review checks | 20% |
| Impact assessment | 20% |

> **Every claim has a number and an owner.** A rating, a verdict or a control without its evidence and the role that approves it is a guess.

#### [capstone#format] Eight minutes for each defence

*Format*

- **1 · The pack · 6 minutes.** The engagement, one release table, the largest gap in the data and its cause, the three use checks, and the highest residual risk.
- **2 · One fact changes · 2 minutes.** The assessor changes one fact of the engagement. You revise the impact assessment aloud: triggers, ratings, measures.

> **Peer feedback.** After each defence, everyone writes one strength, one question and one suggestion.

#### [capstone#running-order] Who defends when

*Running order*

| # | Participant | Engagement |
| --- | --- | --- |
| 1 |  |  |
| 2 |  |  |
| 3 |  |  |
| 4 |  |  |
| 5 |  |  |
| 6 |  |  |
| 7 |  |  |
| 8 |  |  |

#### [capstone#final-prep] Final prep · 20 minutes

*Before the first defence*

Open your repository on this screen, choose the table you will show, and reread your impact assessment's ratings.

#### [capstone#now-presenting] The pack

*Now defending*

##### One fact changes

#### [capstone#review] What the defences showed

*Trainer review*

- **Strongest patterns.** What several packs got right.
- **Common gaps.** What most packs would fix next.
- **One surprise.** Something nobody expected.

#### [capstone#what-next] Keep going

*After the course*

- **The follow-up task:** an impact screen for one analysis you run at work, agreed with its data owner
- **Your pack stays yours:** reuse the minimisation log, the bias profile and the impact assessment template in your next analysis
- **Next Academy course:** DS-309, Responsible Data Science: Privacy, Fairness and Documentation, takes it further: re-identification risk, differential privacy and differencing attacks, masked test data and output filters, fairness metrics for models and their review after release

#### [capstone#thanks] Thank you

*SDAIA Academy*

Responsible Data Practice in Analytical Work
