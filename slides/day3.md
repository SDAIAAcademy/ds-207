---
course: "Responsible Data Practice in Analytical Work"
code: "DS-207"
version: "2027.5.0"
deck: "day3"
day: 3
language: "en"
view: "trainee"
source: "https://sdaiaacademy.github.io/ds-207/slides/day3.html"
---

# Responsible Data Practice in Analytical Work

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
