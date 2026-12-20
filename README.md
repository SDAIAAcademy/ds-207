<!-- academy:title -->
# Responsible Data Practice in Analytical Work

الممارسة المسؤولة للبيانات في العمل التحليلي

Data Science Track · SDAIA Academy · DS-207 · Level 200

Handle personal data and fairness in an analysis: cut the extract to its purpose, carry out the rights that reach it, release tables that single nobody out, measure bias in the data before anyone trains on it, check proxies, feedback loops and human review, and write the impact assessment

Participants handle an analytical engagement for a fictional university's student-success unit. They cut an extract to its purpose, treat the pseudonymised extract as the personal data it still is, carry out access, correction and consent-withdrawal requests, and decide what to destroy and what to retain. They suppress small cells in aggregate outputs, measure where bias enters the data before a model is trained (who is in it, who has labels, who each cleaning step drops) and name the bias with the national guide. On the last day they test a planned referral model for a proxy target, a feedback loop and automation bias in its human review, and write the privacy impact assessment that processing health data requires. The law's vocabulary comes from FN-106; measured re-identification risk, differencing attacks and fairness metrics for models are in DS-309.

**Format:** Intensive: 3 teaching days of four sessions and a capstone day, with guided pre-work and a tracked follow-up task

**Course page:** https://sdaiaacademy.github.io/ds-207/
<!-- /academy:title -->

## Outcomes

| | Outcomes | Level | Evidence |
|---|---|---|---|
| LO1 | Cut an analysis extract to what its purpose needs and recognise when a new request is a secondary use, given the 30-column student registry and a stated purpose | Applied | a minimised extract with a log that gives each field's verdict and reason |
| LO2 | Carry out access, correction and consent-withdrawal requests and the destroy-or-retain duty on a pseudonymised extract and every copy made from it, given a batch of requests and an inventory of copies | Applied | a request log, a corrected extract and a destruction log that a reviewer can check against the law's deadlines |
| LO3 | Apply aggregation and small-cell suppression to results tables and check that no student can be singled out, given draft tables by college, nationality and disability status | Applied | release-ready tables and a log of each suppressed cell and the reason |
| LO4 | Measure where bias enters a dataset before a model is trained (who is in it, who has labels, who has values missing, who each cleaning step drops) and name the bias type behind a gap with the check that separates two candidates, given the referral data and the national bias guide | Applied | a bias profile of the training data and two gaps named with the check that separated them |
| LO5 | Detect a proxy target, a feedback loop and automation bias in a referral system and propose the measurement that keeps each visible, given the rule's history and the advisors' review log | Applied | three measured findings, each with a proposed control and what it costs |
| LO6 | Prepare a privacy impact assessment for an analysis of sensitive data, with impacts rated by severity and likelihood, measures, residual risk and the changes that trigger a new assessment, given a planned referral model and a template | Applied | an impact assessment that a data protection officer can act on |

<!-- academy:units -->
## Units

| Unit | Title | Sessions | Slides |
|---|---|---|---|
| Day 1 | Personal data in a dataset | Purpose, minimisation and secondary use; Pseudonymised data and its rights; Withdrawal: what stops, what stays; Destroy or retain | [`slides/day1.html`](slides/day1.html) |
| Day 2 | Safe outputs and fair data | Aggregate release and small cells; Where bias enters; Measuring bias in a dataset before training; Naming the bias | [`slides/day2.html`](slides/day2.html) |
| Day 3 | Bias in use and the impact assessment | Proxy targets; Feedback loops; Automation bias and human review; The impact assessment for sensitive data | [`slides/day3.html`](slides/day3.html) |
| Capstone | Capstone: the responsible-practice pack |  | [`slides/capstone.html`](slides/capstone.html) |
<!-- /academy:units -->

## Case study

**A public university, Student Success Unit.** The case organisation is a fictional public university with six colleges. Its Student Success Unit runs a referral rule that refers students to academic support from attendance and midterm marks, and plans to replace it with a model trained on past terms. Its analyst evaluates the rule, answers students' requests about their data, publishes tables and prepares the training data and the impact assessment. All 18,000 student records are synthetic, generated with a fixed seed, and planted with the problems the labs find: identifiers in free-text notes, a student's rows in four of five copies, small cells that a subtraction recovers, attendance that is under-recorded for one group, marks that are missing for another, a cleaning step that drops one group, a label that stands in for need, and a review that rarely disagrees.

<!-- academy:labs -->
## Labs

Every lab is a notebook in `labs/`. Open it in Google Colab from the course page, or run it locally with `uv`. Exercises raise `NotImplementedError` until they are done; the reference versions are in `labs/solutions/`.

| | Session | Lab | File |
|---|---|---|---|
| 1.1 | Day 1 · Session 1 | Cut the extract | [`D1_1_cut_extract.ipynb`](labs/D1_1_cut_extract.ipynb) · [Open in Colab](https://colab.research.google.com/github/SDAIAAcademy/ds-207/blob/main/labs/D1_1_cut_extract.ipynb) |
| 1.2 | Day 1 · Session 2 | Access and correction through the key | [`D1_2_rights_requests.ipynb`](labs/D1_2_rights_requests.ipynb) · [Open in Colab](https://colab.research.google.com/github/SDAIAAcademy/ds-207/blob/main/labs/D1_2_rights_requests.ipynb) |
| 1.3 | Day 1 · Session 3 | Thirty-seven withdrawals | [`D1_3_consent_withdrawal.ipynb`](labs/D1_3_consent_withdrawal.ipynb) · [Open in Colab](https://colab.research.google.com/github/SDAIAAcademy/ds-207/blob/main/labs/D1_3_consent_withdrawal.ipynb) |
| 1.4 | Day 1 · Session 4 | Twelve copies, three verdicts | [`D1_4_destroy_or_retain.ipynb`](labs/D1_4_destroy_or_retain.ipynb) · [Open in Colab](https://colab.research.google.com/github/SDAIAAcademy/ds-207/blob/main/labs/D1_4_destroy_or_retain.ipynb) |
| 2.1 | Day 2 · Session 1 | Suppress, then attack | [`D2_1_small_cells.ipynb`](labs/D2_1_small_cells.ipynb) · [Open in Colab](https://colab.research.google.com/github/SDAIAAcademy/ds-207/blob/main/labs/D2_1_small_cells.ipynb) |
| 2.2 | Day 2 · Session 2 | Four entry points | [`D2_2_bias_entry_points.ipynb`](labs/D2_2_bias_entry_points.ipynb) · [Open in Colab](https://colab.research.google.com/github/SDAIAAcademy/ds-207/blob/main/labs/D2_2_bias_entry_points.ipynb) |
| 2.3 | Day 2 · Session 3 | A bias profile of the training data | [`D2_3_bias_profile.ipynb`](labs/D2_3_bias_profile.ipynb) · [Open in Colab](https://colab.research.google.com/github/SDAIAAcademy/ds-207/blob/main/labs/D2_3_bias_profile.ipynb) |
| 2.4 | Day 2 · Session 4 | Two gaps, two names | [`D2_4_name_the_bias.ipynb`](labs/D2_4_name_the_bias.ipynb) · [Open in Colab](https://colab.research.google.com/github/SDAIAAcademy/ds-207/blob/main/labs/D2_4_name_the_bias.ipynb) |
| 3.1 | Day 3 · Session 1 | Visits are not need | [`D3_1_proxy_target.ipynb`](labs/D3_1_proxy_target.ipynb) · [Open in Colab](https://colab.research.google.com/github/SDAIAAcademy/ds-207/blob/main/labs/D3_1_proxy_target.ipynb) |
| 3.2 | Day 3 · Session 2 | Three terms of retraining | [`D3_2_feedback_loop.ipynb`](labs/D3_2_feedback_loop.ipynb) · [Open in Colab](https://colab.research.google.com/github/SDAIAAcademy/ds-207/blob/main/labs/D3_2_feedback_loop.ipynb) |
| 3.3 | Day 3 · Session 3 | Is the review real? | [`D3_3_review_log.ipynb`](labs/D3_3_review_log.ipynb) · [Open in Colab](https://colab.research.google.com/github/SDAIAAcademy/ds-207/blob/main/labs/D3_3_review_log.ipynb) |
| 3.4 | Day 3 · Session 4 | Assess the referral model | [`D3_4_impact_assessment.ipynb`](labs/D3_4_impact_assessment.ipynb) · [Open in Colab](https://colab.research.google.com/github/SDAIAAcademy/ds-207/blob/main/labs/D3_4_impact_assessment.ipynb) |
<!-- /academy:labs -->

## Capstone

A responsible-practice pack for one of three synthetic engagements (minimised extract and log, rights and destruction logs, suppressed tables, a bias profile of the training data, proxy, feedback and review checks, impact assessment) in a public repository; eight-minute defence with a changed fact

**Submission:** A public GitHub repository holding the responsible-practice pack for one of the three synthetic engagements: the minimised extract's log, the request and destruction logs, the suppressed tables with the suppression log, the bias profile of the training data with two named bias types, the proxy, feedback-loop and review checks with a proposed control for each, and the privacy impact assessment, with a README that links each part and states what the analysis must not be used for. Then an eight-minute defence: six minutes on the pack, and two minutes in which the assessor changes one fact of the engagement and the participant revises the impact assessment.

## Prerequisites

- FN-106 Responsible Data and AI Practice in the Kingdom
- Computes rates and a confidence interval for a proportion by group in SQL or a dataframe
- Has written a short analytical report for a non-specialist reader

<!-- academy:tools -->
## Tools

Each line is a capability; the examples are interchangeable.

- **Analysis environment and notebooks:** Python with JupyterLab or marimo, R with Quarto
- **Dataframes and analytical SQL engine:** DuckDB, Polars, pandas
- **Personal data detection:** Presidio, regular-expression rules
- **Group metrics:** Fairlearn, grouped metrics written in SQL or pandas
- **Documentation templates:** Markdown impact assessment and log templates in Git, Quarto documents
<!-- /academy:tools -->

<!-- academy:sources -->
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
<!-- /academy:sources -->

### National references

- Personal Data Protection Law and its implementing regulations: <https://sdaia.gov.sa/en/SDAIA/about/Documents/PersonalDataProtectionLaw.pdf> and <https://sdaia.gov.sa/en/SDAIA/about/Documents/ImplementingRegulationPersonalDataProtectionLaw.pdf>
- Regulation on Personal Data Transfer outside the Kingdom: <https://sdaia.gov.sa/Documents/RegulationonPersonalDataEN.pdf>
- PDPL guideline on destruction, anonymisation and pseudonymisation of personal data: <https://sdaia.gov.sa/Documents/PersonalDataDestructionAnonymizationAndEncryptionGuideline.pdf>
- NDMO Data Classification Policy: <https://sdaia.gov.sa/en/SDAIA/about/Documents/DataClassificationPolicy.pdf>
- NDMO Data Sharing Policy: <https://sdaia.gov.sa/en/SDAIA/about/Documents/DataSharingPolicyEN.pdf>
- General Rules for Secondary Use of Data: <https://sdaia.gov.sa/Documents/GeneralRulesForSecondaryUseOfData_EN.pdf>
- SDAIA AI Ethics Principles: <https://sdaia.gov.sa/en/SDAIA/about/Documents/ai-principles.pdf>
- SDAIA AI Bias Reference Guide: <https://sdaia.gov.sa/en/MediaCenter/KnowledgeCenter/ResearchLibrary/EN-AI-BIAS.pdf>
