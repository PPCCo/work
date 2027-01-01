# SubbieSync — Product Discovery, Business Strategy & MVP Requirements

**Product**: SubbieSync — Construction Variation & Claim Management
**Initial market**: Australia, starting with NSW
**Business model**: B2B SaaS
**Founding team**: four software developers
**Initial commercial milestone**: Five paying pilot customers
**Research date**: December 2026

`https://chatgpt.com/c/6b347cce-26b8-83ec-bc9f-b8d94852e361`

## 3. Market research and evidence

### 3.1 Market size

Australia's construction sector is particularly attractive for small-business software because of the large number of independently operated companies.

Master Builders Australia's October 2026 industry report, drawing on June 2025 ABS data, reported approximately 462,863 construction businesses nationally, including 155,927 in NSW. Nearly 178,000 nationally employed between one and 19 people.  [masterbuilders.com.au]

- Australian construction businesses: 462,863
- NSW construction businesses: 155,927
- Businesses with 1–19 employees: 177,707
- NSW businesses with 1–19 employees: 67,064

These figures demonstrate market scale, but they should not be treated as SubbieSync's total addressable customer base. Many construction businesses do not undertake subcontract work with recurring variations.

#### Illustrative addressable market

| Market segment | Potential business count | Annual SaaS revenue at $99/month |
| --- | --- | --- |
| Initial Sydney niche | 1,000 | $1.19 million |
| Broader NSW target | 10,000 | $11.88 million |
| Australian target segment | 30,000 | $35.64 million |
| Expanded national target | 75,000 | $89.10 million |

These customer counts are market sizing scenarios, not verified counts or revenue forecasts. Further research using ABS industry-class data, trade association membership and customer interviews is needed.

### 3.2 Evidence supporting the opportunity
| Evidence | Product implication | Evidence strength |
| --- | --- | --- |
| The Australian Government commissioned the Murray Review to improve protections and | timely payment for construction subcontractors.  dewr.gov.au | Payment protection is a | recognised industry problem. | Strong |
| The Murray Review identified complexity and inconsistent approaches across | jurisdictions.  FINAL REPORT (Published).docx | Avoid a single nationwide legal rules | engine. | Strong |
| NSW government guidance identifies formal payment claim and response deadlines.  nsw.gov.| au | Dates, reminders and communication history matter. | Strong |
| NSW Small Business Commissioner guidance recommends supporting work descriptions, dockets | and photographs.  NSW Small Business Commissioner | An organised evidence pack has | practical value. | Strong |
| Payapps offers subcontractor-specific paid claims management plans.  Plans to Suit Your | Business | Businesses already pay for adjacent commercial workflows. | Moderate |
| Existing digital docket platforms support on-site records and electronic approval.  | Varicon | Demand exists, but these capabilities are not unique. | Moderate |
| Construction accounted for approximately 24.5% of Australian business insolvencies entering external administration in FY2025–26, according to Master Builders NSW.  Master | Builders Association | Cash-flow risks are material, although software cannot prevent | insolvency. | Strong |

#### What is not yet validated
The available public evidence does not establish:
- How much money the target subcontractor loses specifically through undocumented variations.
- How frequently commercial supervisors refuse electronic approvals.
- Whether businesses will adopt another application alongside their current software.
- Whether $99 per month is an acceptable price.
- Whether AI drafting materially improves the workflow.
- Whether better documentation translates into higher payment recovery.

These must be validated with actual customer records and paid pilots. Competitor product pages indicate commercial activity but are not independent proof of customer satisfaction.

## 6. Product and Problem Discovery

### 6.1 Hypotheses to validate
Before building the complete product, establish whether the following assumptions are true.

| ID | Hypothesis | Validation method | Passing criterion |
| --- | --- | --- | --- |
| H01 | Subcontractors regularly lose or omit variation revenue | Review anonymised | historical registers and claims | At least 8 of 15 businesses demonstrate recurring problems |
| H02 | Site documentation is fragmented | Observe current workflow | At least 10 of 15 use multiple disconnected tools |
| H03 | Capturing variations is too time-consuming | Time the existing process | Median current process exceeds 3 minutes |
| H04 | Supervisors will respond through a web link | Test with actual supervisors | At least 70% complete a test acknowledgement without assistance |
| H05 | Businesses will pay for improved variation management | Present a priced pilot | offer | Five businesses pay |
| H06 | Contract notice reminders are valuable | Interview commercial managers | At least 5 businesses identify relevant notification obligations |
| H07 | Claim reconciliation identifies omitted work | Compare variation registers with | claims | Demonstrate omissions or measurable administrative savings |
| H08 | AI drafting provides tangible benefits | Compare assisted and manual drafting | At least 30% reduction in median drafting time |
| H09 | A standalone product is acceptable | Test alongside existing construction | software | No mandatory complex integration for the first five pilots |
| H10 | Field workers will continue using the application | Observe usage over 60 days | At least four pilots use it during most active weeks |

These are proposed go/no-go criteria rather than established market benchmarks.

### 6.2 Discovery interview questions
Do not start interviews by explaining SubbieSync's features. Start by understanding actual past behaviour.

Business owner
1. Tell me about the last variation you had difficulty getting paid for.
2. What caused that difficulty?
3. Approximately how many extra-work instructions do you receive each month?
4. How are they communicated to the office?
5. Do you know how much extra work is currently unapproved?
6. How much variation revenue was disputed or written off last year?
7. Who currently owns this process?
8. What software are you paying for?
9. Why have you not solved this problem with your existing software?
10. What would prevent you from introducing another application?

Foreman or site worker
1. What do you do when a supervisor requests additional work?
2. How do you record verbal instructions?
3. What happens if there is no internet connection?
4. Do you record work before starting or only afterwards?
5. Are supervisors normally willing to sign?
6. What happens if someone refuses to sign?
7. How often are you asked to recreate records later?
8. Would photos and a short voice note be easier than your current process?

Accounts or contracts administrator
1. How do you prepare monthly claims?
2. Where do you obtain variation details?
3. How do you identify missing variations?
4. How do you track partially approved amounts?
5. How do you know which variations were previously claimed?
6. What document format does each builder require?
7. How much time is spent compiling supporting documents?
8. Which integrations would actually save time?

Builder's supervisor
1. Are you authorised to approve additional expenditure?
2. Would you confirm that a site instruction was issued?
3. Would you acknowledge completed work without approving its price?
4. Would you open an SMS or email link to do so?
5. What information would make the request acceptable?
6. Does your employer prohibit approvals outside its existing system?
6.3 Competitor frustration research

Available review evidence does not justify assuming existing competitors are universally disliked. For example, Payapps received an aggregate rating of approximately 4.5/5 across 37 reviews on Capterra at the time of its published listing. [Capterra Australia 2026]

This makes customer interviews about switching particularly important.

Investigate these potential frustrations:

| Potential frustration | What to discover |
| --- | --- |
| Excessive functionality | Are users paying for modules they do not need? |
| Expensive subscriptions | Is the existing price genuinely a barrier? |
| Slow field capture | How many steps are required to record additional work? |
| Builder-controlled platforms | Can subcontractors retrieve their records after leaving a project? |
| Duplicate data entry | Must information be entered into several systems? |
| Approval ambiguity | Does the software distinguish factual acknowledgement from price approval? |
| Poor offline usability | Do records reliably survive loss of connectivity? |
| Difficult onboarding | How long does setting up a project take? |
| Weak reconciliation | Can users identify work that has not yet been included in a claim? |

Treat these as research questions, not verified accusations against named competitors.

### 6.4 Discovery and validation stages

```mermaid
flowchart TD
    A[Research and competitor analysis] --> B[15 subcontractor interviews]
    B --> C[5 supervisor interviews]
    C --> D[Review anonymised real variations]
    D --> E[Clickable prototype]
    E --> F[Paid pilot offer]
    F --> G{Five paying customers?}
    G -->|Yes| H[Build focused pilot MVP]
    G -->|No| I[Identify objections and revise segment or offer]
    I --> B
    H --> J[60-day pilot]
    J --> K{Usage and commercial value validated?}
    K -->|Yes| L[General availability]
    K -->|No| M[Improve workflow or reconsider product]
```

### 6.5 What would cause me to abandon or pivot the product?
- Most qualified businesses experience too few variations to justify a subscription.
- Existing software solves the problem adequately at little additional cost.
- Builders universally require records to originate in their own systems.
- Field workers refuse to maintain an additional record.
- Supervisors cannot acknowledge even factual information through external systems.
- Businesses express interest but repeatedly refuse to pay.
- Customers require a complete ERP replacement before adopting the product.

Possible pivots include a standalone variation reconciliation tool, a claim evidence pack generator, or an email-to-variation workflow that integrates with existing systems.

---

# TODO

**Contract-specific notice requirements**: Notice requirements have not been confirmed for this project. Review the contract before relying on this reminder.

