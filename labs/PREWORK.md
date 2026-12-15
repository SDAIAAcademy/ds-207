# Pre-work: the law and the classification levels

Do this before Day 1. It takes about two hours. You read the basics of the Personal Data
Protection Law and data classification; FN-106 (Responsible Data and AI Practice in the Kingdom)
teaches them, and the instruments are linked below. Then you read three short parts that go
further, and take an entry quiz of ten questions.

Day 1 recaps the terms of the law that the course uses, one line each. The course then asks a
different question: what do they mean for someone who analyses data?

**AI policy for the pre-work.** An assistant may tutor you through an instrument, but check every
answer against the official text: assistants invent article numbers. Take the entry quiz without
an assistant.

## Part 1 · The basics (about 70 minutes)

If you took FN-106, write each row from memory, then check it against the text. If not, read the
part named in the row first, then write two sentences of your own. All the instruments are on
SDAIA's regulations and policies page:
<https://sdaia.gov.sa/en/SDAIA/about/Pages/RegulationsAndPolicies.aspx>.

| # | Topic (taught in FN-106) | Where to read | Write two sentences |
|---|---|---|---|
| 1 | Personal and sensitive data | Personal Data Protection Law, Article 1 (definitions) | What makes data "personal"? Which kinds does the law call sensitive? |
| 2 | Lawful basis and minimisation | Personal Data Protection Law, Articles 5, 6 and 11 | When may data be processed without consent? What does "minimum necessary" ask you to do? |
| 3 | Pseudonymisation and its limits | Personal Data Destruction, Anonymization and Pseudonymisation Guideline | Why is a pseudonymised file still personal data? What would make it anonymous? |
| 4 | Rights and deadlines | Personal Data Protection Law, Article 4; Implementing Regulation, Article 3 | Which rights does a data subject have? How long does a controller have to answer? |
| 5 | Data classification levels | Data Classification Policy | What are the four levels, and what decides the level of a dataset? |
| 6 | What may reach an external model | Generative AI Guidelines for Government | Which data may be entered into a generative AI tool? |
| 7 | Sharing with another entity | Data Sharing Policy | What must a requester state, and what limits it afterwards? |

## Part 2 · Three short readings that go further (about 35 minutes)

| # | Instrument | Read | Answer while you read |
|---|---|---|---|
| 1 | [Personal Data Protection Law](https://sdaia.gov.sa/en/SDAIA/about/Documents/PersonalDataProtectionLaw.pdf) | Articles 10, 15 and 27 | When may data be collected or processed for a purpose other than the one it was collected for? What does the law ask of processing for scientific, research or statistical purposes? |
| 2 | [General Rules for Secondary Use of Data](https://sdaia.gov.sa/Documents/GeneralRulesForSecondaryUseOfData_EN.pdf) | The definitions and the principles | What is "secondary use"? Name two conditions a secondary use must meet. |
| 3 | [AI Bias Reference Guide](https://sdaia.gov.sa/en/MediaCenter/KnowledgeCenter/ResearchLibrary/EN-AI-BIAS.pdf) | The entries on measurement, coverage, feedback loop and automation bias | For each of the four: one sentence, and one example from your own work. |

## Part 3 · Entry quiz (about 15 minutes)

Answer without an assistant, then open the answers. Seven or more correct: you are ready. Fewer:
read again the part named beside each answer you missed. The quiz is for you; it is not part of
the course grade.

1. A file has student names removed and student numbers replaced by codes. The registrar keeps the key. For the analyst who receives it, the file is:
   a) Anonymous data  b) Personal data  c) Public data  d) Outside the law
2. Which of these fields is sensitive data under the law?
   a) College  b) Level of study  c) A registered disability  d) university email address
3. A student asks the university what data it holds about him. Without an extension, the university answers within:
   a) 72 hours  b) 7 days  c) 30 days  d) 90 days
4. "Minimum necessary" means the analyst:
   a) Takes every field in case it is useful later  b) Takes the fields the stated purpose needs  c) Takes only fields that are not personal  d) Takes what the system exports by default
5. Under the Generative AI Guidelines for Government, which data may be entered into a public generative AI tool?
   a) Restricted data with the names removed  b) Any data on an official device  c) Data classified Public only  d) Any data, if the tool is licensed
6. Which list gives the four classification levels of the Data Classification Policy?
   a) Critical, Sensitive, Internal, Public  b) Top Secret, Secret, Restricted, Public  c) High, Medium, Low, None  d) Secret, Private, Internal, Open
7. A dataset holds personal data whose disclosure would harm individuals' privacy. Under the policy its level is at least:
   a) Public  b) Restricted  c) Unclassified  d) Open
8. Another entity asks for data "for research". Under the Data Sharing Policy the requester must first:
   a) Show it has paid a fee  b) State a specific purpose  c) Promise to delete the data in a year  d) Name a senior sponsor
9. Data collected to advise students is later used to rank lecturers. This is best described as:
   a) The same purpose  b) Anonymisation  c) A new purpose  d) Minimisation
10. People who trust a system's output over their own judgement show:
    a) Measurement bias  b) Coverage bias  c) Aggregation bias  d) Automation bias

<details><summary>Answers</summary>

1. b: pseudonymised data stays personal data while a key exists (the pseudonymisation guideline, row 3 of Part 1).
2. c: health data is on the law's list of sensitive data (Article 1).
3. c: 30 days, which may be extended with notice (Implementing Regulation, Article 3).
4. b: the content of the data is limited to what the purpose needs (Article 11).
5. c: only data classified Public (Generative AI Guidelines for Government).
6. b: Top Secret, Secret, Restricted, Public (Data Classification Policy, table of levels).
7. b: Restricted (Data Classification Policy, classification steps).
8. b: purpose limitation is a principle of the policy; sharing is for a stated, specific purpose.
9. c: a purpose other than the one the data was collected for (Article 10).
10. d: automation bias (AI Bias Reference Guide).
</details>

## Before Day 1

- Run `00_setup_check.ipynb`, in Colab or locally (see [`README.md`](README.md)).
- Bring your two-sentence answers from Part 1. Day 1's recap asks for some of them.
