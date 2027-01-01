## Part 4 — Product and problem discovery

### 4.1. Do not begin with a full production build

I recommend a **discovery-first, concierge-pilot approach**.

You should not spend six months implementing a comprehensive NDIS platform before testing willingness to pay.

**Stage 0 — Problem discovery**:
Weeks 1–3 · Interviews, workflow observations, data samples

**Stage 1 — Concierge validation**:
Weeks 3–5 · Manual and scripted reconciliation

**Stage 2 — Five paid pilot agreements**:
Target by weeks 6–8

**Stage 3 — Production MVP**:
Build only validated workflows, subject to privacy and security gates

**Stage 4 — Measure, renew and grow**:
Convert at least three of the first five pilots into recurring subscriptions

These timelines are targets, not forecasts. Procurement, domain validation and data security work may extend them.

### 4.2. Discovery hypotheses

| Hypothesis | How to validate | Minimum target |
| --- | --- | --- |
| Providers spend significant time preparing payroll | Observe actual pay-period workflow | 10 providers demonstrating recurring manual work |
| Existing platforms leave unresolved discrepancies | Compare exports against final payroll | At least five providers showing a concrete gap |
| Providers can supply necessary data | Obtain redacted sample exports | Five usable datasets |
| Customers prefer an add-on over replacement | Offer both propositions in interviews | Clear preference in target segment |
| Providers will pay for the solution | Present a priced pilot agreement | Five signed, paid agreements |
| Exception-based review improves productivity | Compare time spent before and after | 30% reduction in reconciliation time |
| Significant findings are trustworthy | Compare against domain-expert review | At least 85% precision for selected non-critical rules |
| Staff adopt clarification workflows | Observe actual use | 80% of assigned tasks completed without manual chasing |
| Customers see ongoing value | Ask for subscription commitment | At least three paid renewals |

The numerical targets are proposed validation gates and can be refined after measuring baselines.

### 4.3. Customer interview questions

Avoid starting interviews by describing AI or the product features.

**Business owner**:
- What are the most frustrating recurring administrative tasks?
- What prevents your organisation from growing profitably?
- How many employees work on scheduling, payroll, claiming and compliance?
- What causes unexpected operating costs?
- What occurred the last time you had a payroll or claiming correction?
- Which software have you purchased and subsequently abandoned?
- Who approves new software purchases?

**Operations manager**:
- Walk me through your last completed payroll period.
- How do you know all rostered support was delivered?
- How do you discover missing shift notes?
- What happens when a worker fails to check out?
- Which records must be checked manually?
- How many phone calls or messages are needed to clarify exceptions?
- Which alerts are currently ignored, and why?

**Payroll manager**:
- Which parts of SCHADS interpretation are done manually?
- How are broken shifts, travel and sleepovers handled?
- When adjustments are made, how do you know the original shift record is correct?
- Do your payroll and rostering systems ever disagree?
- How do you handle corrections after a pay run?
- Can you show a redacted example of a particularly difficult case?

**Quality and safeguarding manager**:
- How are incidents initially identified?
- How do staff escalate potential concerns outside normal business hours?
- Where are the original notes, amendments and supporting evidence stored?
- What is particularly difficult when preparing for an audit?
- What should an automated system never decide by itself?

**Support workers**:
- How long does documenting a completed shift take?
- Which parts of the current mobile application are frustrating?
- What happens when internet connectivity is poor?
- How do you correct inaccurate time records?
- Would voice input help, or would it create privacy concerns?
- How do you report concerns without feeling discouraged or penalised?

### 4.4. First validation experiment: Shift Reconciliation Health Check
This is a particularly useful lead-generation experiment.

Ask a prospect to share an appropriately de-identified or synthetic representative sample of:

- Rostered shifts.
- Actual attendance.
- Timesheet records.
- Note-completion status.
- Employment classifications and pay periods.
- Relevant payroll export information.

Run a limited set of scripted checks.

Return a report containing:
- Number of records reviewed.
- Missing or inconsistent information.
- Possible duplicate entries.
- Attendance-to-timesheet differences.
- Unmapped earning codes.
- Potential award-rule anomalies.
- Estimated manual review effort.
- Recommended next actions.

This can be delivered before the full product exists. Do not ask prospects to email raw participant care notes or identifiable payroll records. De-identification must be assessed carefully because free-text notes can identify people indirectly.
