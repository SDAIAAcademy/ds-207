---
course: "Responsible Data Practice in Analytical Work"
code: "DS-207"
version: "2027.2.0"
language: "en"
view: "trainee"
source: "https://sdaiaacademy.github.io/ds-207/index.html"
---

# Responsible Data Practice in Analytical Work

الممارسة المسؤولة للبيانات في العمل التحليلي

Data Science Track · 3 teaching days + capstone day · 21 hours · Level 200

Handle personal data and fairness in an analysis: cut the extract to its purpose, carry out the rights that reach it, release tables that single nobody out, measure bias in the data before anyone trains on it, check proxies, feedback loops and human review, and write the impact assessment

Participants handle an analytical engagement for a fictional university's student-success unit. They cut an extract to its purpose, treat the pseudonymised extract as the personal data it still is, carry out access, correction and consent-withdrawal requests, and decide what to destroy and what to retain. They suppress small cells in aggregate outputs, measure where bias enters the data before a model is trained (who is in it, who has labels, who each cleaning step drops) and name the bias with the national guide. On the last day they test a planned referral model for a proxy target, a feedback loop and automation bias in its human review, and write the privacy impact assessment that processing health data requires. The law's vocabulary comes from FN-106; measured re-identification risk, differencing attacks and fairness metrics for models are in DS-309.

**Who it is for:** Practitioners. Graduates and early-career analysts who have completed the FN courses or passed the placement test, and analysts moving into data science.

**Format:** Intensive: 3 teaching days of four sessions and a capstone day, with guided pre-work and a tracked follow-up task

## The case study

**A public university, Student Success Unit.** The case organisation is a fictional public university with six colleges. Its Student Success Unit runs a referral rule that refers students to academic support from attendance and midterm marks, and plans to replace it with a model trained on past terms. Its analyst evaluates the rule, answers students' requests about their data, publishes tables and prepares the training data and the impact assessment. All 18,000 student records are synthetic, generated with a fixed seed, and planted with the problems the labs find: identifiers in free-text notes, a student's rows in five copies, small cells that a subtraction recovers, attendance that is under-recorded for one group, marks that are missing for another, a cleaning step that drops one group, a label that stands in for need, and a review that rarely disagrees.

## The course

### Day 1: Personal data in a dataset

Slides: https://sdaiaacademy.github.io/ds-207/slides/day1.md

- **Session 1: Purpose, minimisation and secondary use**
  - Write a purpose precise enough to decide each field against
  - Cut an extract to the fields the purpose needs, keeping, coarsening or dropping each with a reason
  - Recognise a secondary use and name what the law and the national rules require before it starts
  - [Lab 1.1: Cut the extract (25 min)](https://colab.research.google.com/github/SDAIAAcademy/ds-207/blob/main/labs/D1_1_cut_extract.ipynb)
- **Session 2: Pseudonymised data and its rights**
  - Explain why a pseudonymised extract is still personal data, and what would make it anonymous
  - Find a requester's rows in the extract and in every file made from it, through the holder of the key
  - Answer an access request and a correction within the deadline: restrict while checking, correct, and notify those who received the data
  - [Lab 1.2: Access and correction through the key (25 min)](https://colab.research.google.com/github/SDAIAAcademy/ds-207/blob/main/labs/D1_2_rights_requests.ipynb)
- **Session 3: Withdrawal: what stops, what stays**
  - Tell which datasets of an analysis rest on consent and which rest on another legal basis
  - Apply a withdrawal to the next run of an analysis, to the files that hold the student's rows and to the parties who received them
  - Explain why results computed before the withdrawal stay lawful, and what changes at the next refresh
  - [Lab 1.3: Thirty-seven withdrawals (25 min)](https://colab.research.google.com/github/SDAIAAcademy/ds-207/blob/main/labs/D1_3_consent_withdrawal.ipynb)
- **Session 4: Destroy or retain**
  - Decide for each copy of an analysis whether to destroy it, retain it until a stated date, or keep it because it identifies nobody
  - Find the copies an analysis leaves behind: extracts, notebook outputs, exports, attachments and backups
  - Write destruction log entries that a reviewer can check
  - [Lab 1.4: Twelve copies, three verdicts (25 min)](https://colab.research.google.com/github/SDAIAAcademy/ds-207/blob/main/labs/D1_4_destroy_or_retain.ipynb)

### Day 2: Safe outputs and fair data

Slides: https://sdaiaacademy.github.io/ds-207/slides/day2.md

- **Session 1: Aggregate release and small cells**
  - Explain how a small cell, a total or a rate of 0% or 100% singles out a student
  - Apply a threshold rule with complementary suppression and log each suppressed cell
  - Choose between suppression, coarser categories and rounding by what the reader loses
  - [Lab 2.1: Suppress, then attack (25 min)](https://colab.research.google.com/github/SDAIAAcademy/ds-207/blob/main/labs/D2_1_small_cells.ipynb)
- **Session 2: Where bias enters**
  - Trace a rule's data from the event to the decision and mark where bias can enter
  - Distinguish a recording problem, a coverage problem, a label problem and a use problem
  - Measure one entry point with data instead of arguing about it
  - [Lab 2.2: Four entry points (25 min)](https://colab.research.google.com/github/SDAIAAcademy/ds-207/blob/main/labs/D2_2_bias_entry_points.ipynb)
- **Session 3: Measuring bias in a dataset before training**
  - Compare each group's share of the training data with its share of the population the model will serve
  - Compute label rates and missing-value rates by group, and the rows each cleaning step drops by group
  - Find a selective row drop and choose a repair that keeps the group
  - [Lab 2.3: A bias profile of the training data (25 min)](https://colab.research.google.com/github/SDAIAAcademy/ds-207/blob/main/labs/D2_3_bias_profile.ipynb)
- **Session 4: Naming the bias**
  - Match an observed gap to candidate bias types in the AI Bias Reference Guide
  - Design the check that separates two candidate causes
  - Say what the check leaves open and who decides the rest
  - [Lab 2.4: Two gaps, two names (25 min)](https://colab.research.google.com/github/SDAIAAcademy/ds-207/blob/main/labs/D2_4_name_the_bias.ipynb)

### Day 3: Bias in use and the impact assessment

Slides: https://sdaiaacademy.github.io/ds-207/slides/day3.md

- **Session 1: Proxy targets**
  - Tell the decision's real target from the proxy that the data records
  - Measure how far the proxy and the target disagree, by group
  - Choose a better label or a correction, and state what it still misses
  - [Lab 3.1: Visits are not need (25 min)](https://colab.research.google.com/github/SDAIAAcademy/ds-207/blob/main/labs/D3_1_proxy_target.ipynb)
- **Session 2: Feedback loops**
  - Recognise a feedback loop in which a system's choices produce its next labels
  - Simulate several terms of retraining on the outcomes the system itself selected
  - Keep a share of decisions drawn by lot, and measure what it reveals
  - [Lab 3.2: Three terms of retraining (25 min)](https://colab.research.google.com/github/SDAIAAcademy/ds-207/blob/main/labs/D3_2_feedback_loop.ipynb)
- **Session 3: Automation bias and human review**
  - Measure whether reviewers add information: agreement, overrides, time per case and results on seeded cases
  - Tell a reviewer who rubber-stamps from a system that is simply right
  - Design a review that can disagree: a first look without the score, seeded cases and recorded reasons
  - [Lab 3.3: Is the review real? (25 min)](https://colab.research.google.com/github/SDAIAAcademy/ds-207/blob/main/labs/D3_3_review_log.ipynb)
- **Session 4: The impact assessment for sensitive data**
  - Recognise when an analysis needs an impact assessment under the PDPL Implementing Regulation
  - Write the assessment's elements for a planned analysis: purpose and basis, data and sources, necessity, impacts with severity and likelihood, and measures
  - Name the changes in scope or design that trigger a new assessment, and choose the capstone engagement
  - [Lab 3.4: Assess the referral model (25 min)](https://colab.research.google.com/github/SDAIAAcademy/ds-207/blob/main/labs/D3_4_impact_assessment.ipynb)

### Capstone: Capstone: the responsible-practice pack

Slides: https://sdaiaacademy.github.io/ds-207/slides/capstone.md

## Capstone

A responsible-practice pack for one of three synthetic engagements (minimised extract and log, rights and destruction logs, suppressed tables, a bias profile of the training data, proxy, feedback and review checks, impact assessment) in a public repository; eight-minute defence with a changed fact

**What you submit:** A public GitHub repository holding the responsible-practice pack for one of the three synthetic engagements: the minimised extract's log, the request and destruction logs, the suppressed tables with the suppression log, the bias profile of the training data with two named bias types, the proxy, feedback-loop and review checks with a proposed control for each, and the privacy impact assessment, with a README that links each part and states what the analysis must not be used for. Then an eight-minute defence: six minutes on the pack, and two minutes in which the assessor changes one fact of the engagement and the participant revises the impact assessment.

**Rubric:**

- Minimisation and rights: 20%
- Release tables and suppression: 20%
- Bias profile of the data: 20%
- Proxy, feedback and review checks: 20%
- Impact assessment: 20%

## Outcomes

- **LO1** Cut an analysis extract to what its purpose needs and recognise when a new request is a secondary use, given the 30-column student registry and a stated purpose (Applied) Evidence: a minimised extract with a log that gives each field's verdict and reason
- **LO2** Carry out access, correction and consent-withdrawal requests and the destroy-or-retain duty on a pseudonymised extract and every copy made from it, given a batch of requests and an inventory of copies (Applied) Evidence: a request log, a corrected extract and a destruction log that a reviewer can check against the law's deadlines
- **LO3** Apply aggregation and small-cell suppression to results tables and check that no student can be singled out, given draft tables by college, nationality and disability status (Applied) Evidence: release-ready tables and a log of each suppressed cell and the reason
- **LO4** Measure where bias enters a dataset before a model is trained (who is in it, who has labels, who has values missing, who each cleaning step drops) and name the bias type behind a gap with the check that separates two candidates, given the referral data and the national bias guide (Applied) Evidence: a bias profile of the training data and two gaps named with the check that separated them
- **LO5** Detect a proxy target, a feedback loop and automation bias in a referral system and propose the measurement that keeps each visible, given the rule's history and the advisors' review log (Applied) Evidence: three measured findings, each with a proposed control and what it costs
- **LO6** Prepare a privacy impact assessment for an analysis of sensitive data, with impacts rated by severity and likelihood, measures, residual risk and the changes that trigger a new assessment, given a planned referral model and a template (Applied) Evidence: an impact assessment that a data protection officer can act on

## Tools

- **Analysis environment and notebooks:** Python with JupyterLab or marimo, R with Quarto
- **Dataframes and analytical SQL engine:** DuckDB, Polars, pandas
- **Personal data detection:** Presidio, regular-expression rules
- **Group metrics:** Fairlearn, grouped metrics written in SQL or pandas
- **Documentation templates:** Markdown impact assessment and log templates in Git, Quarto documents

## Prerequisites

- FN-106 Responsible Data and AI Practice in the Kingdom
- Computes rates and a confidence interval for a proportion by group in SQL or a dataframe
- Has written a short analytical report for a non-specialist reader

## Sources

### National references: personal data

- [Personal Data Protection Law (SDAIA)](https://sdaia.gov.sa/en/SDAIA/about/Documents/PersonalDataProtectionLaw.pdf)
- [Implementing Regulation of the Personal Data Protection Law (SDAIA)](https://sdaia.gov.sa/en/SDAIA/about/Documents/ImplementingRegulationPersonalDataProtectionLaw.pdf)
- [Regulation on Personal Data Transfer outside the Kingdom (SDAIA)](https://sdaia.gov.sa/Documents/RegulationonPersonalDataEN.pdf)
- [Personal Data Destruction, Anonymization and Pseudonymisation Guideline (SDAIA)](https://sdaia.gov.sa/Documents/PersonalDataDestructionAnonymizationAndEncryptionGuideline.pdf)

### National references: data management (NDMO)

- [Data Classification Policy (NDMO, SDAIA)](https://sdaia.gov.sa/en/SDAIA/about/Documents/DataClassificationPolicy.pdf)
- [Data Sharing Policy, version 2.0 (NDMO, SDAIA)](https://sdaia.gov.sa/en/SDAIA/about/Documents/DataSharingPolicyEN.pdf)
- [General Rules for Secondary Use of Data, issue 1.0 (SDAIA)](https://sdaia.gov.sa/Documents/GeneralRulesForSecondaryUseOfData_EN.pdf)

### National references: AI ethics and bias

- [AI Ethics Principles (SDAIA)](https://sdaia.gov.sa/en/SDAIA/about/Documents/ai-principles.pdf)
- [AI Bias Reference Guide, first edition (SDAIA, May 2026)](https://sdaia.gov.sa/en/MediaCenter/KnowledgeCenter/ResearchLibrary/EN-AI-BIAS.pdf)
- [Generative AI Guidelines for Government (SDAIA)](https://sdaia.gov.sa/en/SDAIA/about/Files/GenAIGuidelinesForGovernmentENCompressed.pdf)
- [Regulations and policies index (SDAIA)](https://sdaia.gov.sa/en/SDAIA/about/Pages/RegulationsAndPolicies.aspx)

### Disclosure control, bias and human review

- [Frequently Asked Questions: Disclosure Avoidance (Privacy Technical Assistance Center, US Department of Education)](https://studentprivacy.ed.gov/sites/default/files/resource_document/file/FAQs_disclosure_avoidance_0.pdf)
- [Suresh and Guttag, A Framework for Understanding Sources of Harm throughout the Machine Learning Life Cycle](https://arxiv.org/abs/1901.10002)
- [Barocas, Hardt and Narayanan, Fairness and Machine Learning](https://fairmlbook.org/)
- [Obermeyer, Powers, Vogeli and Mullainathan, Dissecting racial bias in an algorithm used to manage the health of populations (Science, 2019)](https://www.science.org/doi/10.1126/science.aax2342)
- [Lakkaraju et al., The Selective Labels Problem (KDD 2017)](https://dl.acm.org/doi/10.1145/3097983.3098066)
- [Ensign et al., Runaway Feedback Loops in Predictive Policing](https://arxiv.org/abs/1706.09847)
- [Goddard, Roudsari and Wyatt, Automation bias: a systematic review of frequency, effect mediators, and mitigators (JAMIA, 2012)](https://academic.oup.com/jamia/article/19/1/121/732254)

### Tools

- [pandas](https://pandas.pydata.org/)
- [DuckDB](https://duckdb.org/)
- [Polars](https://pola.rs/)
- [JupyterLab documentation](https://jupyterlab.readthedocs.io/en/stable/)
- [marimo](https://marimo.io/)
- [Quarto](https://quarto.org/)
- [Fairlearn: common fairness metrics](https://fairlearn.org/main/user_guide/assessment/common_fairness_metrics.html)
- [Presidio, personal data detection and anonymisation](https://data-privacy-stack.github.io/presidio/)
- [statsmodels: confidence intervals for a proportion (Wilson)](https://www.statsmodels.org/stable/generated/statsmodels.stats.proportion.proportion_confint.html)

---

SDAIA Academy · Data Science Track · Responsible Data Practice in Analytical Work

Course version 2027.2.0 · engine 1.0.4 · built 2026-12-15 · commit 7ce8abb
