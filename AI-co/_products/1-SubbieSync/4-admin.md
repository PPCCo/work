
## 33. Practical first 30-day execution plan
This is what I would recommend your team do before committing to the full 12-week development programme.

**Week 1 — Understand the customer**:

- [ ] Assign one founder as commercial lead.
- [ ] Research and qualify the first 12 prospect businesses.
- [ ] Establish a simple CRM spreadsheet.
- [ ] Review three direct competitors through available demonstrations.
- [ ] Prepare an example variation document.
- [ ] Conduct five discovery interviews.
- [ ] Engage a construction lawyer for an appropriately scoped review.
- [ ] Check SubbieSync name, domain and trademark availability.
- [ ] Prepare a clickable workflow prototype.

**Week 2 — Validate the workflow**:

- [ ] Conduct ten further subcontractor interviews.
- [ ] Conduct five supervisor interviews.
- [ ] Test the mock mobile capture flow.
- [ ] Test separate acknowledgement and price approval.
- [ ] Review anonymised historical variation examples.
- [ ] Refine customer segment.
- [ ] Establish the initial pilot scope.
- [ ] Launch a simple, accurate pilot landing page.

**Week 3 — Seek paying customers**:

- [ ] Contact the next group of qualified prospects.
- [ ] Conduct at least six tailored demonstrations.
- [ ] Present the $149 pilot offer.
- [ ] Ask directly for commitment.
- [ ] Record all pricing and switching objections.
- [ ] Obtain written pilot agreements.
- [ ] Begin a technical proof of concept for offline capture.

**Week 4 — Make the development decision**:

- [ ] Reach five paid commitments, if achievable.
- [ ] Confirm pilot availability and delivery dates.
- [ ] Freeze the initial MVP scope.
- [ ] Confirm acceptance criteria.
- [ ] Finalise regulatory terminology and approval wording.
- [ ] Confirm the data retention policy.
- [ ] Start the engineering backlog.
- [ ] Establish baseline measurements for participating customers.

If you do not achieve five paying pilots within the initial month, do not automatically abandon the concept. Examine whether the issue is insufficient outreach, poor customer qualification, weak positioning, pricing or lack of a credible demonstration before extending development.

## 35. Product governance and decision-making
Your team should maintain a lightweight evidence-based decision process for each proposed feature.

### 35.1 Feature approval criteria
Before adding a feature to the MVP, answer:
1. Which customer problem does it solve?
2. Which customer segment experiences that problem?
3. What evidence demonstrates the need?
4. How frequently does it occur?
5. What do customers currently do instead?
6. Would someone pay for the improvement?
7. Does it improve activation, retention or commercial value?
8. What happens if we defer it?
9. What are its operational and legal risks?
10. Is there a simpler solution?

### 35.2 Suggested product artefacts
Maintain the requirements in your repository rather than relying on large, informal discussions.

subbiesync/
├── product/
│   ├── vision.md
│   ├── market-research.md
│   ├── customer-segments.md
│   ├── discovery-hypotheses.md
│   ├── interview-guide.md
│   ├── mvp-scope.md
│   ├── prd.md
│   ├── use-cases.md
│   ├── acceptance-criteria.md
│   ├── roadmap.md
│   ├── metrics.md
│   └── decision-log.md
├── domain/
│   ├── construction-domain-overview.md
│   ├── glossary.md
│   ├── variation-lifecycle.md
│   ├── approval-semantics.md
│   ├── contract-notice-rules.md
│   ├── claim-reconciliation.md
│   └── evidence-provenance.md
├── design/
│   ├── information-architecture.md
│   ├── user-flows.md
│   ├── screen-inventory.md
│   ├── design-system.md
│   └── accessibility.md
├── architecture/
│   ├── system-context.md
│   ├── application-architecture.md
│   ├── data-model.md
│   ├── api-contracts.md
│   ├── offline-sync.md
│   ├── approval-security.md
│   ├── evidence-storage.md
│   └── architecture-decisions/
├── compliance/
│   ├── regulatory-register.md
│   ├── privacy-and-retention.md
│   ├── signing-requirements.md
│   ├── threat-model.md
│   └── legal-review-log.md
├── commercial/
│   ├── business-model.md
│   ├── pricing-strategy.md
│   ├── sales-playbook.md
│   ├── outreach-templates.md
│   ├── partnership-strategy.md
│   ├── pilot-programme.md
│   └── website-brief.md
└── quality/
    ├── test-strategy.md
    ├── offline-test-scenarios.md
    ├── security-test-scenarios.md
    ├── financial-calculation-tests.md
    └── release-criteria.md


This is a proposed repository structure, not a set of files already created or implemented.

Your AI development framework could use these documents as domain-specific context and authoritative requirements when generating implementation tasks.

## 36. Common mistakes to avoid
1. Building an entire construction ERP. The initial opportunity is a narrow commercial workflow.
2. Assuming app-based sign-off guarantees payment. It does not.
3. Treating a supervisor's acknowledgement as approval of commercial expenditure. These are separate decisions.
4. Automatically calculating legal deadlines from generic state rules. Contracts and legal regimes require careful interpretation.
5. Making AI mandatory. The critical workflow should function without AI.
6. Using a single variation status. It cannot accurately represent concurrent work, approval, claim and payment states.
7. Deleting original photographs during compression. Preserve provenance.
8. Developing complex Xero integration before finding customers. Validate the requirement first.
9. Giving pilot access away indefinitely. Free usage does not establish willingness to pay.
10. Assuming a 50-business contact list guarantees five sales. Commercial qualification and trust matter more than list size.
11. Overloading the mobile application with office administration features. Optimise it for field work.
12. Marketing to every Australian tradie. Begin with a specific commercial construction segment.
13. Charging external supervisors. The recipient experience should remain free.
14. Using unverified claims in marketing. Demonstrate measurable outcomes from actual pilots.
15. Treating data volume as a competitive advantage. Customer trust, workflow adoption and reliable records are more important.
16. Assuming customers will accept another app. Be prepared to integrate with existing workflows if the evidence supports that direction.

## 37. Key research sources

The following are useful primary or relevant industry sources for your product team to maintain in its research and regulatory register.

### Legislation and government guidance
- NSW Building and Construction Industry Security of Payment Act 1999
- NSW Government — Security of Payment
- NSW Government — Making a payment claim
- NSW Government — Responding to a payment claim
- NSW Small Business Commissioner — Advice for construction subcontractors
- NSW Electronic Transactions Act 2000
- Australian Government — Murray Review of Security of Payment Laws
- OAIC — Privacy guidance for small businesses

### Market and industry research
- ABS — Counts of Australian Businesses
- Master Builders Australia — Quarterly Industry Report, Q3 2026
- Master Builders NSW — Construction industry insolvencies
- Infrastructure Australia — Market Capacity Report

### Marketing and communication compliance
- ACMA — Avoid sending spam
- ACMA — Do Not Call Register
- ACMA — Telemarketing requirements
- ACMA — SMS Sender ID Register

### Integration documentation
- Xero Accounting API
- Xero invoice API
- Xero idempotent requests

Maintain a review date and source version for any regulatory information used by the application.

## 38. Final recommendation
I would proceed with SubbieSync, but I would deliberately reduce the initial scope and improve the commercial proposition.

The most important product workflow is:

```mermaid
flowchart LR
    A[Capture instruction] --> B[Preserve evidence]
    B --> C[Review commercial details]
    C --> D[Record appropriate decisions]
    D --> E[Reconcile claim items]
```

Everything else should initially be secondary.

**The five capabilities worth building exceptionally well**:

| Rank | Capability |
| 1 | Reliable and fast offline extra-work capture |
| 2 | Independent, versioned evidence records |
| 3 | Frictionless and clearly bounded external acknowledgements |
| 4 | Contract-specific notice and commercial task management |
| 5 | Identification of reviewed extra work not yet included in claims |

**The five things to do before substantial development**:

| Rank | Action |
| 1 | Interview 15 qualified subcontractors |
| 2 | Test acknowledgement workflows with actual supervisors |
| 3 | Demonstrate the product using real, anonymised business scenarios |
| 4 | Obtain five paid pilot commitments |
| 5 | Have the contractual notices and approval semantics reviewed by a construction lawyer |

**Research limitations and assumptions**:

- The public research establishes that construction payment administration is a recognised problem and that adjacent software markets exist. It does not yet establish SubbieSync's product-market fit.
- The 49 prospect businesses are real, publicly sourced potential targets, but their suitability, contact availability and purchasing intentions remain unverified.
- Prices, commercial targets, engineering estimates, market sizing scenarios and pilot thresholds are proposed planning assumptions.
- Competitor capabilities were researched from public information, not verified through hands-on trials of every platform.
- The SubbieSync brand name, trademark availability and domain availability have not been cleared.
- The NSW-first focus, business-level subscription model and staged roadmap are my strategic recommendations rather than constraints you explicitly imposed.
- The product architecture and regulatory workflows require implementation testing and professional review before live deployment.

The commercial success of SubbieSync will depend less on whether your four developers can build a sophisticated application and more on whether subcontractors change their daily behaviour, continue recording variations, and realise enough measurable value to renew their subscriptions.

Make the first five paying customers—not the number of implemented features—the team's immediate milestone.
