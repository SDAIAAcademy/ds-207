---
course: "Responsible Data Practice in Analytical Work"
code: "DS-207"
version: "2027.6.0"
deck: "day1"
day: 1
language: "en"
view: "trainee"
source: "https://sdaiaacademy.github.io/ds-207/slides/day1.html"
---

# Responsible Data Practice in Analytical Work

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
| Low-attendance export | project code | the unit (drive) |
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
