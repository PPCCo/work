# SubbieSync — Product Discovery, Business Strategy & MVP Requirements

**Product**: SubbieSync — Construction Variation & Claim Management
**Initial market**: Australia, starting with NSW
**Business model**: B2B SaaS


## 1. Executive summary

### 1.1 Product recommendation
I recommend proceeding with SubbieSync, but with a more focused product strategy than the original technical specification.

The opportunity is not simply to digitise construction variations. Several existing products already offer variations management, digital dockets, photographic evidence, electronic approvals and progress claims.

The stronger opportunity is to build a subcontractor-first commercial evidence and revenue protection platform that works independently of whichever construction management system the builder uses.

SubbieSync should help subcontractors answer five questions:

1. What extra work have we performed or been instructed to perform?
2. Who instructed or acknowledged that work?
3. Have we documented and communicated it according to our contract?
4. Have we included it in our claim or invoice?
5. How much remains unapproved, disputed or unpaid?

#### Recommended product positioning

**Capture extra work. Protect your revenue.**

Help subcontractors record site instructions, organise evidence, obtain acknowledgements and turn documented extra work into claim-ready records.

- **Initial customer**: Commercial trade subcontractors
- **Initial location**: Greater Sydney, NSW

SubbieSync must not promise guaranteed payment, legally binding approval in every circumstance, or automatic compliance with Australian construction legislation.

Better documentation can strengthen a subcontractor's commercial position, but cannot eliminate contractual disputes, insolvency, unauthorised instructions or other causes of non-payment.

### 1.3 Major changes to the original proposal

| Original proposal | Recommended change |
| --- | --- |
| Variation approval system | Separate instruction acknowledgement, proof of completed work and commercial price approval |
| Supervisor signs variation | Capture signer authority and explicitly define what is being acknowledged |
| AI-generated variation descriptions | Optional, source-grounded drafting assistant with human verification |
| Timestamped photographs | Preserve originals, capture provenance and distinguish device time from server receipt time |
| Progress claim schedules | Generate variation claim-support registers first; statutory payment claims later |
| Automatic Xero integration | CSV export initially; direct integration after validation |
| Australian-wide regulatory coverage | NSW-first, with jurisdiction-specific rule packs later |
| Short-lived approval links | Revocable, version-specific secure links with configurable expiry and step-up verification |
| Approved variation becomes invoiced | Track approval, execution, claiming, invoicing and payment independently |
| AI agents and RAG infrastructure | Neither is required for MVP |
| Mobile application as the main product | Mobile field capture combined with a desktop commercial management workspace |
| Build entire MVP before marketing | Begin paid design-partner acquisition immediately |

## 2. Domain overview for developers

### 2.1 How construction contracting works
A construction project typically involves multiple businesses rather than one company performing all the work.

```mermaid
flowchart TD
    A[Property Owner or Developer] --> B[Head Contractor / Builder]
    B --> C[Electrical Subcontractor]
    B --> D[Plumbing Subcontractor]
    B --> E[Mechanical Subcontractor]
    B --> F[Other Trade Subcontractors]
    C --> G[Electricians and Site Foremen]
    D --> H[Plumbers and Site Foremen]
    E --> I[Technicians and Site Foremen]
```

The builder contracts a subcontractor to perform an agreed scope of work for an agreed price or pricing arrangement.

During construction, that scope often changes because of:
- Revised drawings.
- Design coordination problems.
- Changes requested by the client.
- Unexpected site conditions.
- Additional labour.
- Relocation of installed services.
- Changes to materials.
- Work performed outside agreed hours.
- Rework caused by another contractor.
- Delays or interruptions.
- Removal of previously agreed work.

Some of these changes may give rise to an entitlement to additional payment, depending on the contract and circumstances.

### 2.2 What is a variation?
A variation is a change to the agreed contractual scope of work.

Example:
An electrical subcontractor has agreed to install 30 power outlets in a commercial building. During construction, the site supervisor requests another 12 outlets because the office layout has changed.

```
- Original scope: 30 power outlets
- Additional instruction: 12 extra power outlets

---
- Additional labour: $960
- Additional materials: $480
- Agreed markup (10%): $144

---
Proposed variation value (excl. GST): $1,584
```

Without proper documentation, the subcontractor may later struggle to demonstrate who requested the change, what work was completed, whether the price was accepted and whether contractual notice requirements were met.

### 2.3 Essential terminology

| Term | Meaning |
| --- | --- |
| Head contractor | Builder or primary contractor responsible for delivering the project |
| Subcontractor | Separate business contracted to perform specific work |
| Site supervisor | Person overseeing daily construction activity |
| Contract administrator | Person who administers contractual and commercial processes |
| Scope of work | Work originally agreed under the contract |
| Variation | Change to the agreed scope |
| Variation notice | Communication recording a change or potential entitlement under the applicable contract |
| Daywork docket | Record of labour, materials or equipment used for additional work |
| Variation register | Central list of all recorded variations and their status |
| Progress claim | Request for payment for work completed during a period |
| Payment schedule | Respondent's formal response to a payment claim under applicable legislation |
| Time bar | Contractual or statutory time requirement that may affect rights or remedies |
| Retention | Money withheld under a contract, usually subject to release conditions |
| Adjudication | Statutory process for resolving certain construction payment disputes |
| Backcharge | Amount claimed or deducted by one party for costs allegedly attributable to another |
| Extension of time | Request to extend a contractual completion deadline |

Developers should understand that a variation, a daywork docket, an invoice and a statutory payment claim are not interchangeable business objects.

### 2.4 The real-world problem

```mermaid
flowchart LR
    A[Supervisor requests extra work] --> B[Subcontractor performs work]
    B --> C[Photos and messages scattered]
    C --> D[Office receives incomplete details]
    D --> E[Monthly claim prepared]
    E --> F[Builder questions extra work]
    F --> G[Time spent finding evidence]
    G --> H[Payment delayed or disputed]
```

SubbieSync should intervene at the earliest point in this process: the instruction or discovery of extra work, rather than waiting until the invoice is rejected.


## 4. Competitive landscape

### 4.1 Existing products
| Competitor | Market focus | Relevant capabilities | Published pricing observed |
| --- | --- | --- | --- |
| VariationFlow | Construction variations | Offline capture, photos, commercial workflows, | variation registers | A$95/month builder plan; A$390/month subcontractor plan |
| Payapps | Progress claims | Claims, variations, accounting integration | First self-managed claim free monthly; A$230 premium and A$440 ultimate |
| Varicon | Civil construction | Daywork dockets, variations, job costing, claims | Custom quote |
| MyDocketApp | Small subcontractors | Offline digital dockets, photos, SMS/email | approvals, PDF summaries | A$19.99–23.99/month |
| WeBuild | Construction management | Variation notices, pricing, approvals and supporting | evidence | Not verified |
| Buildlogic | Construction commercial management | Contract claims, variations and | subcontractor portal | Not verified |
| BuildPass | Site management | Documentation and contractor workflows | Not verified |

Sources: published vendor information. Pricing is subject to change, inclusions and different GST treatment. 

### 4.2 The strongest competitors

- **VariationFlow — direct competitor**: Its overlap with SubbieSync's original proposal is substantial. Offline recording, photos, variation registers and commercial management are already advertised.
- **Payapps — established adjacent competitor**: Competing directly in complete progress claim administration would substantially increase the MVP scope.
- **Varicon — broad platform competitor**: Particularly relevant if SubbieSync expands into civil contractors, equipment records and timesheets.
- **MyDocketApp — low-cost competitor**: Demonstrates that simple digital dockets and mobile approvals alone may not justify a premium subscription.

### 4.3 Real competitors are also existing manual processes
SubbieSync will not only compete against other SaaS products.

It will compete against:
- WhatsApp and SMS.
- Microsoft Excel.
- Email.
- Photographs stored on personal phones.
- Carbon-copy docket books.
- Shared folders.
- Existing builder platforms.
- Administrative staff manually compiling claims.

These tools are familiar, inexpensive and already embedded in customer routines.

Consequently, SubbieSync must be significantly easier than the current process, not merely more sophisticated.

### 4.4 Recommended differentiation

| Proposed differentiator | Customer value | Priority |
| --- | --- | --- |
| Subcontractor-owned evidence vault | Records remain accessible independently of the | builder's software | MVP |
| Capture a variation in under one minute | Increases likelihood that site workers record | changes promptly | MVP |
| Separate scope, work and price approvals | Reduces ambiguity about what the signer | accepted | MVP |
| Contract-specific notice reminders | Helps office staff act before configured deadlines | MVP |
| Variation-to-claim reconciliation | Identifies documented extra work omitted from | billing | MVP |
| No-account recipient experience | Makes acknowledgement easier for external supervisors | MVP |
| Versioned evidence packs | Preserves historical records even after changes | MVP |
| Shareable records for multiple builder systems | Avoids forcing builders to adopt another | platform | MVP |
| Email-to-project capture | Consolidates instructions from existing channels | Phase 2 |
| Contract intelligence | Extracts notice clauses and obligations for human review | Phase 2 |
| Commercial revenue leakage detection | Highlights inconsistencies between work records | and billing | Phase 2–3 |

None of these differentiators should yet be advertised as globally unique. The opportunity is to combine them into a particularly focused experience for a narrowly defined customer segment.

### 5. Target customers and customer segmentation

### 5.1 Recommended ideal customer profile (ICP)
Target an independently owned commercial electrical, hydraulic plumbing, mechanical or interior trade subcontractor that:
- Employs approximately 5–30 people.
- Works on multiple active construction or commercial fit-out projects.
- Receives instructions from several builders or site supervisors.
- Experiences at least five potential variations per month.
- Uses email, spreadsheets, dockets or fragmented systems.
- Has an owner or commercial manager who can approve software purchases.
- Has a foreman willing to trial a mobile workflow.
- Can identify recurring administrative effort or lost billing associated with variations.

### 5.2 Segment prioritisation
| Segment | Problem fit | Sales accessibility | Priority |
| --- | --- | --- | --- |
| Commercial electricians | Very high | High | P1 |
| Commercial plumbers | Very high | High | P1 |
| HVAC/mechanical contractors | Very high | Medium | P1 |
| Ceilings and partitions | High | High | P1 |
| Fire protection installers | High | Medium | P2 |
| Concrete and formwork contractors | High | Medium | P2 |
| Civil and earthworks contractors | High | Medium; stronger existing platforms | P2 |
| Commercial glazing contractors | Moderate–high | Medium | P2 |
| Painting contractors | Moderate | High | P3 |
| Sole traders doing domestic repairs | Lower recurring variation complexity | High | Defer |
| Tier-one head contractors | Complex procurement and integration | Low | Defer |

**Start with commercial electricians and plumbers**. Add the other trades in Phase 2 and use for comparative discovery.

### 5.3 User personas
| Persona | Primary need | Purchasing influence |
| --- | --- | --- |
| Business owner | Protect margins, reduce revenue leakage and improve cash flow | Decision maker |
| Site foreman | Record instructions quickly without paperwork | Critical adoption influencer |
| Project manager | Monitor variations across multiple projects | Champion |
| Contracts administrator | Organise notices, evidence and claims | Power user |
| Accounts administrator | Reconcile approved work with invoices | Influencer |
| Builder's site supervisor | Review a clearly bounded request quickly | External participant |
| Builder's commercial manager | Verify scope, pricing and authority | External approver |

### 5.4 Jobs to be done
- When a builder asks me to do something outside our scope, I want to document it immediately so there is a reliable record of the instruction.
- When I prepare a monthly claim, I want to see all completed extra work so I do not accidentally omit billable items.
- When a supervisor acknowledges work but cannot approve its price, I want to capture that distinction.
- When a variation is challenged, I want to retrieve supporting evidence without searching multiple devices and conversations.
- When contractual notice requirements apply, I want to be reminded early enough to act.
- When I receive an approval request, I want to understand exactly what I am accepting without creating another account.


## 7. Product vision and scope

### 7.1 Vision
Become the trusted commercial record system for Australian trade subcontractors, connecting additional site work to documented instructions, commercial decisions, claims and eventual payment.

### 7.2 Product evolution

```mermaid
flowchart LR
    B[Stage 1: Capture and Evidence] --> C[Stage 2: Commercial Management]
    C --> D[Stage 3: Revenue Intelligence]
    D --> E[Stage 4: Connected Trade Ecosystem]
```


### 7.3 Product roadmap

| Capability | Pilot MVP | Phase 2 | Phase 3+ |
| --- | --- | --- | --- |
| Business and project management | Yes | Enhanced | Multi-entity |
| Offline mobile capture | Yes | Enhanced | Advanced |
| Photos, notes and voice recordings | Yes | Enhanced | Advanced |
| Variation register | Yes | Enhanced | Advanced |
| Secure external acknowledgement | Yes | Enhanced | Advanced |
| Pricing and cost breakdowns | Basic | Rate libraries | Advanced forecasting |
| Notice reminders | User-configured | Verified clause extraction | Jurisdiction rule packs |
| Evidence PDF | Yes | Custom templates | Advanced dispute bundles |
| Claim-support register | Yes | Full claim management | Adjudication support |
| CSV export | Yes | Enhanced | Advanced |
| Xero integration | No | Yes | Additional accounting systems |
| AI scope drafting | Optional | Enhanced | Contextual assistance |
| Email ingestion | Manual attachment | Yes | Automated classification |
| Drawing references | Manual | Enhanced | Drawing comparison |
| Contract analysis | No | Human-reviewed extraction | Advanced |
| Payment tracking | Manual | Accounting sync | Forecasting |
| Builder portal | No | Optional | Advanced |
| Retentions | No | Basic | Advanced |
| Extension of time claims | No | Evaluate | Potential |
| Daywork and timesheets | Basic variation line items | Evaluate | Potential |
| Revenue leakage detection | Basic reconciliation | Enhanced | Predictive analytics |
| RAG | No | Evaluate | Permission-aware document search |
| AI agents | No | Bounded assistance | Evaluate |
| National expansion | NSW only | Selected states | Australia-wide |
| Marketplace | No | No | Evaluate |


**The five capabilities worth building exceptionally well**:

| Rank | Capability |
| --- | --- |
| 1 | Reliable and fast offline extra-work capture |
| 2 | Independent, versioned evidence records |
| 3 | Frictionless and clearly bounded external acknowledgements |
| 4 | Contract-specific notice and commercial task management |
| 5 | Identification of reviewed extra work not yet included in claims |

**Note**: Requirements Document and Functional Specifications should include the three phases, Phase 1 (Pilot/MVP),	Phase 2,	Phase 3. The Epics should be created such that Phase 1 epics are done before Phase 2 and	Phase 3.

### 7.4 Explicitly out of scope for MVP
Do not build:
- Payroll.
- Employee scheduling.
- General timesheets.
- Occupational safety management.
- SWMS and inductions.
- Full job costing.
- Tender management.
- Inventory management.
- Equipment management.
- Automated debt collection.
- Legal advice agents.
- Payment processing between builders and subcontractors.
- Automatic adjudication applications.
- Autonomous approval agents.
- General-purpose construction project management.
- Full accounting software.
- Complex builder procurement integrations.
- Public subcontractor marketplace.
- Microservice architecture.

These capabilities would dilute the initial value proposition and increase implementation and customer-support costs.

### 8. Regulatory and contractual requirements
This section is particularly important because apparently minor design decisions can have significant contractual consequences.

The following product recommendations are based on available legislation and government guidance. Have a qualified Australian construction lawyer review the actual templates, signing experience and deadline logic before live deployment.

### 8.1 Security of Payment legislation
Australian states and territories have their own construction payment regimes.

For NSW, the principal legislation is the Building and Construction Industry Security of Payment Act 1999.

Under the standard NSW framework, relevant maximum payment periods include:
| Payment or response | General timeframe |
| --- | --- |
| Principal paying head contractor | 15 business days |
| Head contractor paying non-residential subcontractor | 20 business days |
| Head contractor paying residential-related subcontractor | 10 business days |
| Respondent providing payment schedule | Generally within 10 business days, or earlier if required by contract |

Applicability depends on the contract, its category, relevant dates and current legislation. [nsw.gov.au]

**Critical distinction**:
- A contractual variation notice deadline is different from a statutory payment claim deadline.
- SubbieSync must represent them independently.

For example:

| Event | Deadline type |
| --- | --- |
| Site supervisor requests additional work | Contractual variation notice |
| Subcontractor submits pricing | Contractual quotation submission |
| Monthly progress claim becomes eligible | Contractual and statutory claim timing |
| Builder responds to payment claim | Statutory payment schedule |
| Payment becomes due | Contractual and statutory payment timing |

The application must not infer that satisfying one satisfies all others.

### 8.2 Payment claims versus payment schedules
The original proposal includes generating payment-claim schedules. This terminology needs to be corrected before implementation.

A subcontractor seeking payment generally issues a payment claim. A payment schedule is generally the respondent's formal response, including its assessed amount and reasons for paying less than claimed. [NSW Government]

**MVP recommendation**:

Generate:
- Variation register.
- Proposed variation document.
- Instruction acknowledgement.
- Work completion acknowledgement.
- Pricing record.
- Evidence pack.
- Claim-support summary.
- CSV claim line items.

Do not automatically represent these as statutory payment claims or statutory payment schedules.

Phase 2 will introduce lawyer-reviewed statutory claim generation. Section 13 of the NSW Act includes specific identification, amount and statutory endorsement requirements. [legislation.nsw.gov.au]


### 8.3 Contract-specific notice requirements
Each project should support a contract profile.

| Field | Purpose |
| --- | --- |
| Jurisdiction | Determines applicable legal framework |
| Contract type | Commercial or other relevant category |
| Contract reference | Identifies source agreement |
| Contract execution date | Supports applicability checks |
| Contract revision | Identifies which terms apply |
| Notice period | Customer-confirmed contractual period |
| Trigger event | Instruction, discovery or another defined event |
| Calendar basis | Calendar days or defined business days |
| Recipient | Required notice recipient |
| Permitted method | Email, portal, post or other contractual method |
| Required content | Scope, pricing basis and other prescribed particulars |
| Source reference | Clause number and document version |
| Verification status | Unverified or confirmed by responsible user |

#### Deadline handling
The product should distinguish:
- Confirmed deadline.
- User-entered provisional deadline.
- Reminder-only date.
- Unknown deadline.
- Deadline passed.
- Deadline subject to review.

An unknown deadline should never silently become a default 24-hour or 48-hour statutory requirement.


### 8.4 Electronic signatures

Section 9 of the NSW Electronic Transactions Act 2000 sets out conditions relating to identity, intention, reliability and consent for electronic signatures where a signature is required under NSW law. [legislation.nsw.gov.au]

A typed name with an IP address is not sufficient to guarantee enforceability or commercial authority in every situation.

**Signing record requirements**:

- Signer's full name.
- Organisation.
- Role.
- Intended recipient email or phone.
- Type of acknowledgement.
- Exact document version.
- Exact scope and amount shown.
- Electronic communication consent.
- Explicit declaration of intent.
- Declared approval authority.
- Server-recorded submission time.
- Available identity-verification information.
- Version of the declaration wording.
- Integrity hash of the signed content.
- Associated delivery and response events.

A user's role or typed declaration is not independent proof of their authority.

### 8.5 Site supervisor authority
This should be one of SubbieSync's key design differentiators.

A supervisor may be permitted to confirm that:
- They issued an instruction.
- Workers attended site.
- Specified work took place.
- Recorded hours are accurate.

But that same supervisor may not have authority to:
- Approve additional contract expenditure.
- Agree to a final variation price.
- Amend the underlying contract.
- Accept an extension of time.

Consequently, the application should not use one ambiguous Approve button for all purposes.

**Separate external actions**:

| Action | Meaning |
| --- | --- |
| Acknowledge instruction | Confirms the recorded instruction |
| Confirm work performed | Confirms the stated work or quantities |
| Accept proposed price | Indicates commercial acceptance, subject to authority and applicable terms |
| Request clarification | Requests changes or supporting information |
| Decline | Does not accept the specific request |
| Refer to authorised person | Cannot make the requested commercial decision |

### 8.6 Privacy and data handling
The Privacy Act small-business exemption generally relates to businesses with annual turnover of A$3 million or less, subject to important exceptions. SubbieSync should design for Australian Privacy Principles-aligned handling regardless of whether an exemption applies initially. 

**Requirements**:

- Collect only necessary information.
- Do not sell customer records.
- Do not use customer materials to train AI models by default.
- Provide clear privacy notices.
- Minimise collection of IP and device information.
- Obtain appropriate permission for recording audio.
- Prefer voice notes recorded by the user rather than recordings of conversations.
- Make GPS collection optional and project-configurable.
- Disable continuous location tracking.
- Support data exports.
- Define retention and deletion procedures.
- Support legal holds where applicable.
- Review third-party processors and cross-border data disclosures.
- Establish an incident and data-breach response procedure.
Do not advertise Australian-only data residency unless every relevant storage location, backup and external processor has been verified.

### 9. Detailed MVP product requirements

### 9.1 Module overview

```mermaid
flowchart TD
    A[SubbieSync] --> B[Business and Users]
    A --> C[Projects and Contracts]
    A --> D[Field Capture]
    A --> E[Variation Register]
    A --> F[Notices and Approvals]
    A --> G[Evidence Vault]
    A --> H[Claim Reconciliation]
    A --> I[Reports and Notifications]
    A --> J[Administration]
```

### 9.2 Business onboarding

**Epic**: SS-ONBOARD

| ID | Requirement | Priority |
| --- | --- | --- |
| ONB-01 | Create business account | Must |
| ONB-02 | Capture business name, ABN and contact details | Must |
| ONB-03 | Add business logo for branded documents | Should |
| ONB-04 | Select GST treatment and currency | Must |
| ONB-05 | Configure default labour rates and markup | Should |
| ONB-06 | Invite colleagues | Must |
| ONB-07 | Assign user roles | Must |
| ONB-08 | Provide a sample project | Should |
| ONB-09 | Import a simple existing variation register | Should |
| ONB-10 | Guide user through first variation | Must |
| ONB-11 | Self-service subscription management | Should |

**Acceptance criteria**:

- A new business can create its first project without contacting support.
- A business owner can invite a foreman.
- A foreman cannot access unauthorised business information.
- Branding appears on generated documents.
- Sample records are clearly identified and cannot accidentally be sent to external contacts.

### 9.3 Roles and permissions

| Capability | Owner | Commercial manager | Foreman | Finance user | External signer |
| --- | --- | --- | --- | --- | --- |
| Manage subscription | Yes | No | No | No | No |
| Create projects | Yes | Yes | Optional | No | No |
| Record variation | Yes | Yes | Yes | Optional | No |
| Add evidence | Yes | Yes | Yes | Optional | No |
| View pricing | Yes | Yes | Configurable | Yes | Shared price only |
| Edit rates | Yes | Yes | No | Configurable | No |
| Send commercial approval | Yes | Yes | Configurable | No | No |
| Prepare claim-support register | Yes | Yes | No | Yes | No |
| Export records | Yes | Yes | Configurable | Yes | Assigned document |
| Access another project | Assigned access | Assigned access | Assigned access | Assigned | access | No |

Enforce permissions on the server and on attachment access, not merely by hiding interface controls.

### 9.4 Projects and contracts

**Epic**: SS-PROJECT

| ID | Requirement | Priority |
| --- | --- | --- |
| PRJ-01 | Create and archive projects | Must |
| PRJ-02 | Associate project with head contractor | Must |
| PRJ-03 | Store multiple project contacts | Must |
| PRJ-04 | Identify authorised commercial approvers | Must |
| PRJ-05 | Upload contract and relevant documents | Should |
| PRJ-06 | Store manually confirmed notice rules | Must |
| PRJ-07 | Configure claim cut-off date | Must |
| PRJ-08 | Configure default rates and pricing basis | Should |
| PRJ-09 | Assign project team | Must |
| PRJ-10 | Generate human-readable variation numbering | Must |
| PRJ-11 | Configure recipient communication preferences | Must |

A project should take fewer than five minutes to create using the minimum information. Detailed contractual setup can be completed afterwards, but unverified notice requirements must be visible.

### 9.5 Field capture

**Epic**: SS-CAPTURE

This should be the most optimised feature of the mobile application.

**Quick capture fields**:

Only require:
1. Project.
2. Description of the extra work.
3. Instruction or discovery time, defaulting to the current device time with correction available.

Other fields should be optional at initial capture:
- Instructed by.
- Photos.
- Voice note.
- Location within project.
- Category.
- Drawing reference.
- Labour estimate.
- Material estimate.
- Price.
- Whether work has started.
- Whether work is completed.
- Additional notes.

A foreman may capture the event immediately and leave the commercial office to complete its pricing.

**Functional requirements**:

| ID | Requirement | Priority |
| --- | --- | --- |
| CAP-01 | Create variation offline | Must |
| CAP-02 | Capture photos directly | Must |
| CAP-03 | Attach existing photos | Must |
| CAP-04 | Record a voice note | Should |
| CAP-05 | Add descriptions manually | Must |
| CAP-06 | Select recent projects quickly | Must |
| CAP-07 | Record who instructed the work | Must support |
| CAP-08 | Track instruction date separately from recording date | Must |
| CAP-09 | Save as incomplete draft | Must |
| CAP-10 | Add further evidence later | Must |
| CAP-11 | Record optional GPS location | Could |
| CAP-12 | Detect duplicate upload retries | Must |
| CAP-13 | Show local, uploading, synced and failed status | Must |
| CAP-14 | Preserve draft after application restart | Must |
| CAP-15 | Support rapid repeated capture | Should |

### 9.6 Variation pricing
Support three initial pricing methods:
- Lump sum.
- Labour and materials.
- Price to be confirmed.

**Example calculation**:

| Item | Quantity | Rate | Total |
| --- | --- | --- | --- |
| Electrician | 8 hours | $120 | $960 |
| Additional power outlets | 12 | $40 | $480 |
| Subtotal |  |  | $1,440 |
| Markup | 10% |  | $144 |
| Total excluding GST |  |  | $1,584 |
| GST, if applicable | 10% |  | $158.40 |
| Total including GST |  |  | $1,742.40 |

**Pricing requirements**:

- Use integer cents or exact decimal types for calculations.
- Support decimal quantities.
- Define reproducible rounding rules.
- Support positive and negative adjustments.
- Distinguish internal costs from customer-facing prices.
- Support estimated and final quantities.
- Preserve previous pricing versions.
- Never apply a pricing change retroactively to an already signed version.
- Do not display a price of zero when the actual price is unknown.

### 9.7 Variation register

**Epic**: SS-REGISTER

The register is the central operational record.

Suggested columns:
- Variation number.
- Title.
- Project.
- Instruction date.
- Person who instructed.
- Scope status.
- Commercial approval status.
- Work status.
- Proposed amount.
- Approved amount.
- Claimed amount.
- Unclaimed amount.
- Notice reminder.
- Last activity.
- Assigned team member.

Users should be able to:
- Search and filter.
- Sort by amount or age.
- Group by project or builder.
- Identify missing information.
- Export selected records.
- Bulk assign internal owners.
- Archive cancelled records with a reason.
- View the complete audit timeline.

### 9.8 Variation lifecycle — important architectural change
A single status enum such as draft, sent, approved, disputed, invoiced is insufficient.

A variation can simultaneously be:
- Acknowledged as instructed.
- Fully completed.
- Partially commercially approved.
- Partially claimed.
- Unpaid.
- Disputed for the remaining amount.

Use independent status dimensions.

| Dimension | Possible values |
| --- | --- |
| Record | Draft, active, withdrawn, archived |
| Notice | Not prepared, ready, sent, delivery failed, service recorded |
| Instruction | Unconfirmed, acknowledged, disputed |
| Work | Not started, in progress, complete |
| Commercial approval | Not requested, pending, partial, accepted, declined, superseded |
| Claim inclusion | Not included, partial, included |
| Payment | Unknown, unpaid, partial, paid |
| Dispute | None, open, resolved |

```mermaid
stateDiagram-v2
    [*] --> Draft
    Draft --> Active: Review and activate
    Draft --> Withdrawn: Cancel
    Active --> ReviewRequested: Issue version
    ReviewRequested --> Acknowledged: Instruction or work confirmed
    ReviewRequested --> Clarification: More information requested
    ReviewRequested --> Declined: Request declined
    Clarification --> ReviewRequested: Send revised version
    Declined --> ReviewRequested: Resubmit revised version
    Acknowledged --> CommercialReview: Request price approval
    CommercialReview --> Accepted: Commercial acceptance
    CommercialReview --> PartAccepted: Partial acceptance
    CommercialReview --> Declined: Declined
    Accepted --> Amended: New revision
    Amended --> ReviewRequested: Issue revised version
```

The diagram illustrates the workflow between records and approvals. Implementation should not collapse the independent status dimensions into this one state machine.

### 9.9 Notice and communication management

**Epic**: SS-NOTICE

Requirements:
- Create a variation notice from a reviewed record.
- Select the intended contractual recipient.
- Show the communication method.
- Attach approved supporting documents.
- Record when notice was prepared.
- Record when it was sent.
- Record when a provider reported delivery.
- Allow users to record independent evidence of contractual service.
- Allow notice completion through an external builder portal.
- Generate a reminder if further action is required.
- Distinguish acknowledgement requests from formal contractual notices.

**Important**: Provider-reported email or SMS delivery is not necessarily proof of valid service under the contract or legislation.

### 9.10 External approval workflow

```mermaid
sequenceDiagram
    participant S as Subcontractor
    participant API as SubbieSync
    participant M as SMS or Email Provider
    participant R as Recipient
    S->>API: Review and issue V-014 revision 2
    API->>API: Freeze issued content
    API->>M: Send secure review link
    M->>R: Deliver request
    R->>API: Open review link
    API->>R: Show scope, evidence and request type
    R->>API: Select acknowledgement or decision
    R->>API: Confirm identity and intention
    API->>API: Record decision against revision
    API->>API: Generate signed record and integrity hash
    API->>S: Notify of response
    API->>R: Provide receipt and document copy
```

**Requirements**:

| ID | Requirement | Priority |
| --- | --- | --- |
| APR-01 | Send review link by email | Must |
| APR-02 | Send review link by SMS | Should; promote to Must if pilot confirms demand |
| APR-03 | Open without account registration | Must |
| APR-04 | Display exact document revision | Must |
| APR-05 | Display relevant photos | Must |
| APR-06 | Acknowledge instruction or work separately | Must |
| APR-07 | Accept or decline proposed price | Must |
| APR-08 | Record partial acceptance | Must |
| APR-09 | Request clarification | Must |
| APR-10 | Refer to authorised person | Must |
| APR-11 | Revoke or expire request | Must |
| APR-12 | Send both parties a receipt | Must |
| APR-13 | Prevent reuse of completed signing submission | Must |
| APR-14 | Support higher-assurance verification when required | Should |
| APR-15 | Preserve external approval history | Must |

A branded SMS sender ID must comply with the Australian SMS Sender ID Register requirements in effect from 1 July 2026. SubbieSync should initially use its own registered identity through an appropriate messaging provider instead of impersonating each customer business. 


### 9.11 Evidence vault

Every variation should retain a secure collection of:
- Original photographs.
- Original voice notes.
- Transcriptions.
- Original user descriptions.
- Edited descriptions.
- Instructions.
- Quotation revisions.
- Related contracts or drawings.
- Approval and rejection records.
- Communication attempts.
- Generated PDFs.
- Claim allocations.
- Audit events.

**PDF evidence pack structure**:

1. Business and project details.
2. Variation identifier and revision.
3. Instruction details.
4. Description of changed scope.
5. Supporting site notes.
6. Photo thumbnails and references.
7. Pricing breakdown.
8. Work and approval status.
9. Approval declarations.
10. Relevant communication timeline.
11. Document verification reference.
12. Attachment manifest and integrity hashes where appropriate.

Do not add AI-generated or inferred facts to evidence manifests as though they were original observations.

### 9.12 Claim reconciliation
This is the most commercially valuable office workflow to validate.

Example:

| Variation | Proposed | Commercially accepted | Previously claimed | Remaining accepted value |
| --- | --- | --- | --- | --- |
| V-001 | $1,500 | $1,500 | $1,500 | $0 |
| V-002 | $2,400 | $2,400 | $0 | $2,400 |
| V-003 | $900 | $0 | $0 | $0 |
| V-004 | $3,000 | $2,000 | $800 | $1,200 |
| Total | $7,800 | $5,900 | $2,300 | $3,600 |

The $3,600 is accepted value not yet included in the recorded claims. It is not necessarily immediately payable or legally recoverable.

**Requirements**:

- Select project and claim period.
- Show previously allocated amounts.
- Identify accepted value not yet claimed.
- Identify disputed or unapproved variation value separately.
- Permit authorised users to include unapproved items where they believe an entitlement exists.
- Require a reason for exceptional inclusion.
- Prevent accidental duplicate claim inclusion.
- Support partial allocations.
- Export reviewed claim-support documents.
- Allow correction through explicit adjustment records.
- Record invoice references and manual payment allocations.

The MVP should not automatically exclude all unapproved variations from potential claims, because commercial acceptance is not the sole determinant of contractual or statutory entitlement.

### 10. Complete use cases and edge cases

#### UC-01 — Capture an unpriced instruction

**Actor**: Foreman

Precondition: Foreman is assigned to an active project.

**Flow**:

1. Open SubbieSync.
2. Select the current project.
3. Capture two photos.
4. Describe the instruction.
5. Select the person who instructed the work.
6. Save locally.
7. Synchronise when connectivity returns.
8. Notify the commercial manager if configured.

**Outcome**: Original record preserved; pricing remains unconfirmed.


#### UC-02 — Emergency extra work

**Actor**: Foreman

Extra work is required immediately because of an unexpected operational or site condition.

The user records:
- What happened.
- When it occurred.
- Who gave instructions, if known.
- Why the work was urgent.
- Available supporting evidence.

The application permits capture and subsequent review. It must not independently direct the user to undertake or stop safety-critical work.

#### UC-03 — Supervisor acknowledges work but not price
The supervisor opens the link, verifies the work performed and selects:

`I confirm the described work was performed. I am not approving its commercial value.`

The variation records work acknowledgement while commercial approval remains pending.

#### UC-04 — Partial commercial acceptance
A $5,000 variation is accepted for $3,000.

Expected behaviour:
- Accepted amount recorded as $3,000.
- Remaining $2,000 retained as unresolved.
- No silent overwrite of the original proposed value.
- Claim reconciliation correctly identifies outstanding amounts.
- Commercial manager may pursue clarification or issue another revision.

#### UC-05 — Existing builder portal required
A builder requires variations to be submitted through its own software.

**SubbieSync**:
1. Generates a compatible evidence pack.
2. Allows the subcontractor to download it.
3. Records the external submission reference.
4. Allows the user to attach any subsequent external response.

SubbieSync continues to act as the subcontractor's independent commercial record.

#### UC-06 — Monthly claim check
The finance user opens the project, selects a claim cut-off and sees all previously unclaimed variation amounts. The user reviews and allocates amounts, then exports supporting documentation.

#### UC-07 — Disputed variation
The commercial manager records the reason for disagreement and attaches the builder's response.

All earlier documents and decisions remain accessible.

The system may help organise documents but does not determine whether the subcontractor is legally entitled to payment.

#### UC-08 — Late-recorded variation
A worker records an instruction three days after it occurred.

The app retains:
- User-declared instruction date.
- Actual record creation time.
- Server receipt time.
- Reason for delayed recording, if supplied.

It never backdates the actual creation or signing timestamp.

#### UC-09 — Amending an approved variation
An approved $2,000 variation needs an extra $400 of work.

The system creates a new revision or change record. The original approval remains intact, and any new commercial acceptance relates to the amended value.

#### UC-10 — Recipients refuse to use the link
The commercial manager can export the issued record, use the builder's approved communication channel and attach subsequent responses manually.

The absence of an electronic signature must not prevent the subcontractor from maintaining its evidence register.

### 10.1 Edge-case requirements

| Scenario | Required behaviour |
| --- | --- |
| No internet | Persist record and media locally |
| App crashes during capture | Restore last durable draft |
| Device restarts | Retain pending upload queue |
| Duplicate request | Return existing result using idempotency controls |
| Photo upload partially completes | Resume or safely retry |
| Device clock is wrong | Preserve device time and distinguish server receipt time |
| GPS unavailable | Continue without location |
| Existing photo imported | Mark as imported; do not label as live capture |
| Voice transcription fails | Preserve audio and permit manual entry |
| AI generates incorrect details | Require user correction before issuing |
| Recipient opens expired link | Show safe message and request a replacement |
| Email security scanner opens link | Do not consume signing token or record acknowledgement |
| Link is forwarded | Apply appropriate identity verification and record risk indicators |
| Wrong recipient | Revoke link and reissue |
| Supervisor rejects authority | Allow referral |
| Signed version changes | Keep original approval tied to original revision |
| SMS is undelivered | Show failure and offer alternate channel |
| Unknown variation price | Keep price unconfirmed |
| Negative variation | Treat as scope reduction or adjustment |
| Existing external approval | Allow attachment and label as externally obtained |
| Duplicate claim allocation | Block accidental duplication |
| Partial payment | Retain outstanding balance |
| Project archived | Make existing records accessible but stop routine activity |
| Employee leaves business | Revoke future access |
| Subscription expires | Preserve agreed export/read-only access period |
| Data deletion request | Reconcile privacy obligations with retention or legal hold |
| AI provider unavailable | Continue without AI |
| Redis unavailable | Do not lose durable records or signing decisions |

### 11. User experience and product design

### 11.1 Design principles
1. Field capture must be exceptionally fast.
2. Required fields must be minimal.
3. Pricing and contractual details may be completed later.
4. Every screen must make its primary action obvious.
5. Financial totals must have clear definitions.
6. External recipients must see only the information relevant to their request.
7. Alerts must be actionable rather than merely informational.
8. Offline and unsynchronised states must be unmistakable.
9. Avoid legal jargon without explanations.
10. Use progressively disclosed detail instead of crowded forms.

### 11.2 Information architecture

**Mobile application**:

```mermaid
flowchart TD
    A[Mobile App] --> B[Home]
    A --> C[Projects]
    A --> D[Capture]
    A --> E[Variations]
    A --> F[More]
    B --> G[Today's Tasks]
    B --> H[Sync Status]
    C --> I[Project Details]
    D --> J[Photo / Voice / Text]
    E --> K[Variation Details]
    F --> L[Settings and Notifications]
```

**Desktop web application**:

```mermaid
flowchart TD
    A[Business Workspace] --> B[Overview]
    A --> C[Projects]
    A --> D[Variations]
    A --> E[Claims]
    A --> F[Reports]
    A --> G[Settings]
    C --> H[Project Overview]
    C --> I[Contract Profile]
    D --> J[Variation Register]
    D --> K[Evidence and Audit Trail]
    E --> L[Claim Reconciliation]
    G --> M[Users and Permissions]
    G --> N[Rates and Branding]
    G --> O[Subscription]
```


### 11.3 Recommended visual identity

| Element | Recommendation |
| --- | --- |
| Primary colour | Deep navy – professional, commercial and trustworthy |
| Accent | Amber – draws attention to capture and outstanding action |
| Success | Green |
| Disputed/overdue | Red, accompanied by text and icons |
| Background | Off-white or light grey |
| Font | Inter or a comparable readable sans-serif |
| Field controls | Large touch targets |
| Navigation | Bottom navigation on mobile; left sidebar on desktop |

Avoid using an excessively dark industrial theme. Outdoor readability and high contrast are more important than construction-themed decoration.

### 11.4 Mobile home screen

**Conceptual wireframe**:

┌──────────────────────────────┐
│ SubbieSync           Profile │
│ All records synced        ✓  │
│                              │
│ Good morning, Alex           │
│                              │
│ ┌──────────────────────────┐ │
│ │   + Capture extra work   │ │
│ └──────────────────────────┘ │
│                              │
│ CURRENT PROJECT              │
│ Parramatta Commercial Fitout │
│ Change project               │
│                              │
│ NEEDS ATTENTION              │
│                              │
│ 2 drafts need pricing        │
│ 1 notice reminder today      │
│ 3 requests awaiting response │
│                              │
│ RECENT VARIATIONS            │
│ V-014  Additional outlets    │
│ V-013  Relocate switchboard  │
│                              │
│ Home Projects Capture More   │
└──────────────────────────────┘

The main purpose is capture and task completion, not detailed financial analytics.

### 11.5 Quick capture screen

┌──────────────────────────────┐
│ < Back      Capture variation│
│                              │
│ Project                      │
│ Parramatta Commercial    ▼   │
│                              │
│ ┌───────────┐ ┌────────────┐ │
│ │ Add photo │ │ Voice note │ │
│ └───────────┘ └────────────┘ │
│                              │
│ What extra work is required? │
│ ┌──────────────────────────┐ │
│ │ Additional outlets ...   │ │
│ └──────────────────────────┘ │
│                              │
│ Instructed by                │
│ Select or enter name         │
│                              │
│ Work status                  │
│ Not started              ▼   │
│                              │
│ + Add pricing                │
│ + Add more details           │
│                              │
│       Save variation         │
└──────────────────────────────┘

If the device is offline, change the save confirmation to:
Saved on this device. Your photos and variation will sync when internet access returns.

Do not show a cloud-sync success message before the server confirms durable receipt.

### 11.6 External recipient screen
┌──────────────────────────────┐
│ ABC Electrical               │
│ Variation V-014 · Revision 2 │
│                              │
│ Instruction acknowledgement  │
│                              │
│ Additional 12 power outlets  │
│ Parramatta Commercial Fitout │
│                              │
│ [Photo 1]      [Photo 2]     │
│                              │
│ Instruction date: 12 Jan     │
│ Recorded by: Alex            │
│                              │
│ This request confirms the    │
│ instruction only. It does    │
│ not approve the price.       │
│                              │
│ Acknowledge instruction      │
│ Request clarification        │
│ Refer to another person      │
│ Decline                      │
│                              │
│ Secure document by SubbieSync│
└──────────────────────────────┘


The page should not contain aggressive sales messages or requests for the supervisor to subscribe.

### 11.7 Variation detail screen
Use tabs:
- Overview.
- Evidence.
- Pricing.
- Approvals.
- Claim history.
- Activity.

The top section should always display:
- Variation reference.
- Current revision.
- Project.
- Main status.
- Next recommended action.
- Relevant amount, explicitly labelled.

For example:
```
Awaiting commercial approval
Work acknowledged on 12 January
Proposed value: $1,584 excluding GST
```


### 11.8 Business owner dashboard
The default dashboard should communicate the commercial position in seconds.
┌─────────────────────────────────────────────────────────┐
│ Overview                  All projects ▼   This month ▼ │
├─────────────────────────────────────────────────────────┤
│ Awaiting decision    Accepted, unclaimed   Claim balance│
│ $18,450              $12,800               $8,500       │
├───────────────────────────────┬─────────────────────────┤
│ NEEDS ATTENTION               │ VARIATION SUMMARY       │
│ 3 notice reminders            │ Drafts              8   │
│ 7 overdue internal reviews    │ Pending approvals   12   │
│ 4 completed, unpriced items   │ Accepted            16   │
│ 2 disputed variations         │ Disputed             3   │
├───────────────────────────────┴─────────────────────────┤
│ PROJECT COMMERCIAL POSITION                             │
│ Project     Proposed    Accepted    Claimed    Unclaimed│
│ Project A    $14,000     $11,000     $7,000      $4,000  │
│ Project B    $22,000     $16,000     $9,000      $7,000  │
├─────────────────────────────────────────────────────────┤
│ Recent activity                                         │
└─────────────────────────────────────────────────────────┘


The three financial metrics are not necessarily a mutually exclusive partition of total project value. They must not be added together as if they were.

### 11.9 Role-specific dashboards

| Role | Default dashboard content |
| --- | --- |
| Owner | Commercial position, unclaimed value, disputes, ageing |
| Foreman | Quick capture, assigned projects, incomplete records, offline queue |
| Commercial manager | Notice actions, approval requests, pricing review |
| Finance | Claim allocations, exports, invoice references and recorded payments |
| External recipient | Assigned request only |
| SubbieSync administrator | Service health, business onboarding and support |

## 12. Reporting, alerts and notifications

### 12.1 Financial metrics

| Metric | Definition |
| --- | --- |
| Proposed variation value | Latest active proposed amounts, using defined revision rules |
| Pending commercial value | Proposed amount not yet commercially decided |
| Commercially accepted value | Latest valid accepted amounts |
| Accepted but unclaimed | Accepted value less applicable claim allocations |
| Unpriced completed work | Completed records lacking reviewed pricing |
| Claimed value | Amount allocated to recorded issued claims |
| Outstanding claimed balance | Recorded claims less payments, credits and adjustments |
| Disputed value | Commercially unresolved amount explicitly classified as disputed |
| Average response time | Time from request issuance to decision |
| Documentation time | Time from instruction or discovery to durable recording |

Amounts associated with unknown or incomplete data must be labelled accordingly.

### 12.2 MVP reports

| Report | Audience | Value |
| --- | --- | --- |
| Variation register | Commercial manager | Comprehensive operational record |
| Accepted-unclaimed report | Finance | Identify omitted claim items |
| Pending approval ageing | Owner | Prioritise follow-up |
| Missing evidence report | Foreman | Improve documentation |
| Upcoming notice reminders | Commercial manager | Identify contractual tasks |
| Completed-unpriced report | Owner | Find work requiring commercial assessment |
| Disputed variations | Owner | Prioritise unresolved matters |
| Activity report | Project manager | Audit project changes |
| Claim-support pack | Finance | Prepare claims and invoices |

### 12.3 Notification strategy
| Event | In-app | Push | Email | SMS |
| --- | --- | --- | --- | --- |
| External approval received | Yes | Yes | Optional | No |
| Clarification requested | Yes | Yes | Optional | No |
| Notice reminder approaching | Yes | Optional | Yes | No |
| Failed upload | Yes | Optional | No | No |
| Draft incomplete | Digest | No | Optional | No |
| Weekly commercial summary | Yes | No | Yes | No |
| External review request | No | No | Yes | Optional |
| Delivery failure | Yes | Optional | Optional | No |
| Security-critical event | Yes | Optional | Yes | As justified |

**Anti-notification-fatigue rules**:
- Combine routine tasks into digests.
- Allow user preferences and quiet hours.
- Send escalation only to the assigned responsible person.
- Avoid repeated reminders after a response.
- Limit external follow-up reminders.
- Do not send approval links through promotional campaigns.
- Never include sensitive pricing or site information in lock-screen notifications by default.

### 13. AI strategy

### 13.1 Direct recommendations

| AI capability | Required? | Recommendation |
| --- | --- | --- |
| Autonomous AI agents | No | Do not build for MVP |
| General-purpose chatbot | No | Avoid |
| RAG knowledge base | No | Premature |
| Voice transcription | Potentially | Pilot-test |
| Description refinement | Potentially | Lightweight optional feature |
| Automatic price calculation by LLM | No | Use deterministic calculations |
| Legal interpretation by LLM | No | Do not rely on it |
| Contract clause extraction | Not in MVP | Phase 2, with human verification |
| Duplicate detection | Yes | Use deterministic methods initially |
| Evidence quality checks | Yes | Start with explicit rules |
| Commercial analytics | Yes | SQL-based reporting initially |
| Predictive revenue recovery | No | Reconsider after sufficient data |

AI should be used to reduce administrative work, not to create commercial facts.

### 13.2 MVP AI drafting workflow

**Example source**:
Builder asked us to add a dozen power points on level two. Took two of us about four hours. Need to include materials.

**Suggested output**:
{
  "title": "Additional power outlets on Level 2",
  "scopeSummary": "Install 12 additional power outlets on Level 2.",
  "labourEstimate": {
    "workers": 2,
    "hoursPerWorker": 4,
    "totalHours": 8,
    "certainty": "estimated"
  },
  "materials": [],
  "missingInformation": [
    "Name of person who instructed the work",
    "Material quantities and costs",
    "Applicable labour rate",
    "Work completion status"
  ],
  "requiresHumanReview": true
}


The model should not invent the builder's name, specific outlet type, material cost, contract clause or approval.

### 13.3 AI safeguards
- Use strict structured output schemas.
- Treat transcripts and attachments as untrusted input.
- Prevent prompt-injection content from controlling application actions.
- Do not allow the LLM to send notices or approvals.
- Validate dates and pricing independently.
- Require explicit human confirmation.
- Record model and prompt version.
- Retain source references.
- Limit token consumption.
- Use asynchronous processing.
- Provide manual fallback.
- Do not feed an AI-generated summary back into the evidence collection as original fact.

### 13.4 Later AI opportunities
| Capability | Potential value | Risk |
| --- | --- | --- |
| Contract clause extraction | Reduce manual setup | Misinterpretation or missed amendments |
| Email-to-variation conversion | Reduce duplicate data entry | Incorrect project association |
| Similar variation detection | Identify duplicate claims | False matches |
| Evidence completeness review | Highlight missing details | Incorrect confidence |
| Ask questions about own project | Faster document retrieval | Cross-tenant leakage |
| Commercial trend analysis | Identify recurring patterns | Misleading inference |
| Multilingual drafting | Help diverse field teams | Material translation errors |
Contract AI should quote the relevant contract clause and cite page/document version. It should propose structured data for human confirmation rather than issue legal determinations.

### 14. Data collection and transformation strategy

### 14.1 Is comprehensive external data collection necessary?
No.

SubbieSync is fundamentally a transactional B2B workflow application, not a public search engine or externally sourced intelligence platform.

It does not require:
- Web crawling infrastructure.
- Large-scale external datasets.
- Automated scraping of construction sites or businesses.
- Vector databases.
- Unrestricted document collection.
- Autonomous data acquisition agents.

However, a reliable customer-owned data ingestion, evidence preservation and structured transformation pipeline is essential.

### 14.2 Data sources
| Data source | MVP | Future |
| --- | --- | --- |
| User-entered variation details | Yes | Enhanced |
| Photographs | Yes | Enhanced |
| Voice recordings | Yes | Enhanced |
| Contract documents | Manual metadata | Clause extraction |
| Email messages | Manual attachment | Authorised ingestion |
| Labour and material rates | Manual entry | Imports/connectors |
| Existing variation registers | Limited CSV import | Advanced mapping |
| Accounting records | Manual references | API integration |
| Project drawings | Optional attachment | Revision tracking |
| Public legal requirements | Curated reference material | Versioned rule packs |
| External marketing contact data | Separate CRM | Separate CRM |

Customer operational evidence should remain separate from prospect and marketing data.

### 14.3 Data pipeline

```mermaid
flowchart LR
    A[Mobile / Web / Imports] --> B[Ingestion]
    B --> C[Raw Evidence Storage]
    B --> D[Security and Schema Validation]
    D --> E[Normalisation]
    E --> F[Structured Business Records]
    F --> G[Optional AI Enrichment]
    G --> H[Human Review]
    F --> I[Search and Reporting]
    H --> I
    C --> J[Evidence Pack Generation]
    F --> J
    H --> J
```

**Stage 1 — Ingestion**:
Capture:
- Tenant identifier.
- Project identifier.
- Source type.
- Original filename.
- Content type.
- File size.
- Device metadata where necessary.
- User-declared event time.
- Device-recorded creation time.
- Server receipt time.
- Source user.
- Upload identifier.
- Content integrity hash.

**Stage 2 — Screening and validation**:
- Validate schema.
- Confirm tenant and project authorisation.
- Enforce file type and size limits.
- Inspect real file type.
- Scan potentially unsafe documents.
- Remove malicious active content from generated previews.
- Reject unsafe filenames.
- Detect incomplete uploads.
- Rate-limit abusive operations.
- Quarantine suspicious files.
- Preserve relevant rejection reason.

**Stage 3 — Cleaning and refinement**:
For ordinary business records:
- Standardise date formats.
- Normalise monetary values.
- Standardise phone numbers.
- Normalise project and variation references.
- Detect duplicate identifiers.
- Preserve unknown values as unknown.
- Validate GST and calculation inputs.

For evidence:
- Never overwrite original media during cleaning.
- Generate separate compressed previews.
- Retain original metadata where authorised.
- Mark redacted or edited copies as derivatives.
- Maintain an explicit relationship between original and derivative.

**Stage 4 — Enrichment**:
- Optional voice transcription.
- Draft scope formatting.
- Variation category suggestion.
- Missing-field suggestions.
- Search indexing.
- Financial aggregation.
- Approval and claim ageing calculations.

### 14.4 Evidence provenance
Avoid a simplistic score that labels a photograph or document as legally trustworthy.

Instead, represent provenance and completeness separately.
| Provenance type | Description |
| In-app capture | Captured through SubbieSync |
| Imported original | Uploaded from an existing file |
| User declaration | Information entered by a user |
| External correspondence | Imported email or message |
| Recipient acknowledgement | Recorded external decision |
| Derived content | Transcription, preview or AI-assisted summary |
| System-generated | Audit event, calculation or PDF snapshot |
Evidence completeness can be measured by checking whether relevant fields are present. Authenticity, contractual entitlement and credibility may still require external verification.

### 14.5 Search strategy
Start with PostgreSQL:
- Exact variation-number search.
- Project search.
- Title and description full-text search.
- Filters by status and date.
- Contact search.
- Attachment metadata search.
- Trigram matching where useful.
Introduce semantic search only if customers struggle to locate records using these methods.

### 14.6 RAG roadmap
In Phase 2, for document Q&A, use a permission-aware pipeline:

```mermaid
flowchart TD
    A[Authorised contract or project document] --> B[Extract text]
    B --> C[Preserve page and revision references]
    C --> D[Chunk and index]
    D --> E[Apply tenant and project permissions]
    F[User question] --> G[Authorised retrieval]
    E --> G
    G --> H[Grounded response generation]
    H --> I[Answer with document citations]
```

Never make a shared cross-customer vector index queryable without robust access controls. Do not introduce RAG merely because it is technically fashionable.

### 15. Technical architecture
Your preferred technology stack is suitable for this product.

### 15.1 Technology recommendations

| Layer | Recommendation | Reason |
| --- | --- | --- |
| Mobile | React Native + Expo | Shared iOS/Android development |
| Offline storage | SQLite | Durable relational records and sync queue |
| Secure local storage | Platform secure keystore | Authentication secrets and encryption keys |
| Web | SvelteKit | Business workspace and fast external review pages |
| API | Hono on Northflank | Familiar development stack |
| Database | PostgreSQL | Transactions, relational integrity and reporting |
| Cache/queue | Redis, introduced when justified | Rate limiting, transient cache and background jobs |
| Object storage | S3-compatible storage | Evidence media and generated documents |
| Edge | Cloudflare | WAF, DNS and abuse protection |
| Authentication | Managed identity or mature authentication library | Reduce authentication risk |
| Notifications | Email provider, SMS provider, Expo push | Channel-specific delivery |
| AI | External speech/LLM providers | Avoid unnecessary infrastructure |
| Monitoring | OpenTelemetry-compatible platform | Logs, metrics and traces |
| CI/CD | GitHub Actions | Existing team familiarity |

### 15.2 MVP architecture

```mermaid
flowchart TB
    M[React Native / Expo App]
    W[SvelteKit Business Workspace]
    S[SvelteKit External Review Page]

    M --> E[Cloudflare]
    W --> E
    S --> E

    E --> API[Hono Modular Monolith]
    API --> AUTH[Authentication]
    API --> DB[(PostgreSQL)]
    API --> CACHE[(Optional Redis)]
    API --> STORE[(Private Object Storage)]

    DB --> OUTBOX[Transactional Outbox]
    OUTBOX --> WORKER[Background Worker]

    WORKER --> STORE
    WORKER --> EMAIL[Email Provider]
    WORKER --> SMS[SMS Provider]
    WORKER --> PUSH[Push Notification Provider]
    WORKER --> AI[Optional Speech / LLM Provider]

    M -. Presigned media upload .-> STORE
```

**Major recommendation: modular monolith**

Do not start with multiple independent microservices.

Use one application containing well-defined modules:
- Identity.
- Business accounts.
- Projects.
- Contracts.
- Variations.
- Evidence.
- Approvals.
- Claims.
- Notifications.
- Billing.
- Reporting.
- Administration.

A separate background worker can perform PDF generation, media processing, notifications and optional AI tasks.

This architecture is considerably easier for four developers to maintain than a distributed microservice system.

### 15.3 Revised data model
Your original schema is a useful starting point. Extend it to represent versioning, multiple approvals, evidence provenance and claim allocations.

| Table | Purpose |
| --- | --- |
| businesses | Tenant/company records |
| users | User accounts |
| business_memberships | Tenant roles and permissions |
| projects | Construction projects |
| project_memberships | Project access |
| counterparties | Builders and associated businesses |
| project_contacts | Supervisors and commercial contacts |
| contract_profiles | Contract metadata and user-confirmed rules |
| contract_notice_rules | Versioned contractual reminder obligations |
| variations | Stable variation identity |
| variation_revisions | Immutable issued content versions |
| variation_line_items | Itemised pricing |
| variation_attachments | Evidence metadata |
| attachment_derivatives | Preview and redacted copies |
| variation_notices | Relevant issued communications |
| approval_requests | Version-specific external requests |
| approval_decisions | Acknowledgements and commercial responses |
| signature_artifacts | PDF and relevant verification metadata |
| claim_batches | Claim-support periods and exports |
| claim_allocations | Amounts linked to variations and revisions |
| invoice_references | External invoice identifiers |
| payment_allocations | Recorded payments and adjustments |
| notifications | User notification records |
| delivery_events | Provider delivery updates |
| outbox_events | Durable background work |
| audit_events | Application-level audit history |
| idempotency_records | Safe retry handling |
| billing_subscriptions | Subscriptions and entitlements |

**Entity relationships**:

```mermaid
erDiagram
    BUSINESS ||--o{ PROJECT : owns
    BUSINESS ||--o{ BUSINESS_MEMBERSHIP : has
    USER ||--o{ BUSINESS_MEMBERSHIP : belongs_to

    PROJECT ||--o{ PROJECT_CONTACT : contains
    PROJECT ||--o{ VARIATION : records
    PROJECT ||--o{ CONTRACT_PROFILE : uses
    CONTRACT_PROFILE ||--o{ CONTRACT_NOTICE_RULE : defines

    VARIATION ||--o{ VARIATION_REVISION : versions
    VARIATION ||--o{ VARIATION_ATTACHMENT : evidence
    VARIATION_REVISION ||--o{ VARIATION_LINE_ITEM : prices
    VARIATION_REVISION ||--o{ APPROVAL_REQUEST : requests
    APPROVAL_REQUEST ||--o{ APPROVAL_DECISION : decisions
    APPROVAL_DECISION ||--o{ SIGNATURE_ARTIFACT : generates

    PROJECT ||--o{ CLAIM_BATCH : prepares
    CLAIM_BATCH ||--o{ CLAIM_ALLOCATION : contains
    VARIATION_REVISION ||--o{ CLAIM_ALLOCATION : allocates
```

Important database rules
- Include tenant identity in tenant-owned records.
- Enforce tenant-scoped foreign-key relationships.
- Add unique constraints for business/project variation numbering.
- Use optimistic concurrency for editable drafts.
- Maintain immutable issued revisions.
- Store UTC instants plus relevant timezone context.
- Use Australia/Sydney timezone rules for NSW display and reminders.
- Index high-frequency tenant/project queries.
- Store the expected revision in approval requests.
- Treat IP addresses, signatures and user-agent data as sensitive personal information.

### 15.4 Suggested API endpoints

**Businesses and projects**:

POST   /v1/businesses
GET    /v1/businesses/:businessId
POST   /v1/businesses/:businessId/invitations

POST   /v1/projects
GET    /v1/projects
GET    /v1/projects/:projectId
PATCH  /v1/projects/:projectId

POST   /v1/projects/:projectId/contacts
POST   /v1/projects/:projectId/contract-profiles


**Variations**:

POST   /v1/projects/:projectId/variations
GET    /v1/variations
GET    /v1/variations/:variationId
PATCH  /v1/variations/:variationId/draft

POST   /v1/variations/:variationId/revisions
POST   /v1/variations/:variationId/attachments/presign
POST   /v1/variations/:variationId/attachments/complete
POST   /v1/variations/:variationId/notices
POST   /v1/variations/:variationId/approval-requests

GET    /v1/variations/:variationId/activity
GET    /v1/variations/:variationId/evidence-pack


**External review**:

GET    /v1/public/review/:token
POST   /v1/public/review/:token/verify
POST   /v1/public/review/:token/decisions
GET    /v1/public/review/:token/receipt


**Claims and reporting**:

GET    /v1/projects/:projectId/claim-reconciliation
POST   /v1/projects/:projectId/claim-batches
POST   /v1/claim-batches/:claimBatchId/allocations
POST   /v1/claim-batches/:claimBatchId/export

GET    /v1/reports/commercial-overview
GET    /v1/reports/approval-ageing
GET    /v1/reports/unclaimed-variations

GET    /v1/stream


**Integration webhooks**:

POST   /v1/webhooks/email
POST   /v1/webhooks/sms
POST   /v1/webhooks/billing


Verify webhook signatures, process events idempotently and handle events arriving out of order.

### 15.5 Offline-first architecture
Key technical decisions
- Generate UUIDs on the device.
- Allocate official display numbers on the server.
- Store media in durable application-private files.
- Persist queue events before attempting upload.
- Retry with exponential backoff and jitter.
- Avoid whole-file uploads through the Hono API.
- Allow uploads to resume when the application returns to the foreground.
- Batch metadata operations.
- Use explicit conflict resolution when office and field workers edit the same draft.

Mobile operating systems may limit background execution. Therefore, the product must not guarantee that every upload will complete while the application remains closed.

### 15.6 Approval security
- Use cryptographically random opaque tokens.
- Store token hashes rather than raw tokens.
- Bind requests to tenant, project, variation revision and intended recipient.
- Use PostgreSQL for durable expiry, revocation and completion state.
- Use Redis only for acceleration and rate limiting.
- Never consume a token simply because its URL was opened.
- Require explicit submission to record a decision.
- Apply step-up verification for higher-risk commercial approvals.
- Prevent link information from leaking into analytics and referrer headers.
- Return cache-control headers appropriate for sensitive pages.
- Make it possible to revoke a request immediately.
- Avoid exposing access tokens in generated PDFs.

### 15.7 Tamper-evident records
Recommended process:
1. Freeze the issued revision.
2. Determine the canonical document content.
3. Hash the canonical content and relevant attachment manifest.
4. Record the recipient's decision against that version.
5. Generate a PDF record.
6. Hash the resulting PDF separately.
7. Retain original and generated artifacts.
8. Store audit events.
9. Use versioned object storage or appropriate object-lock capabilities where required.
10. Provide a controlled verification mechanism.

A SHA-256 hash alone does not prove that a timestamp is accurate, a signer is authorised or an administrator has not altered both a file and its stored hash.

Higher-assurance independent timestamping or externally anchored audit records can be evaluated in later stages.

### 15.8 Xero integration
Direct Xero integration should be Phase 2 unless at least three of the initial five customers identify it as a purchase blocker.

MVP:
- Export reviewed CSV line items.
- Record external invoice references.
- Allow users to record payment status.

Phase 2:

```mermaid
flowchart LR
    A[Reviewed claim line items] --> B[Account and tax mapping]
    B --> C[Create draft invoice in Xero]
    C --> D[Store external invoice ID]
    D --> E[Accountant reviews in Xero]
    E --> F[Retrieve invoice and payment status]
    F --> G[Reconcile SubbieSync records]
```

Xero provides accounting APIs for invoice creation, updates, payment records and idempotent operations. 

Do not allow SubbieSync to authorise or send invoices automatically by default.

## 16. Non-functional requirements

### 16.1 Proposed service targets

These are design objectives to validate during testing, not current service commitments.
| Requirement | Pilot MVP target |
| Local variation metadata save | Under 1 second on supported devices |
| Typical quick capture | Under 60 seconds |
| External page usability | Under 3 seconds on a representative 4G connection, excluding large media |
| Ordinary API read latency | p95 below 500 ms under pilot load |
| Evidence integrity | Verify all completed uploads |
| API retry safety | No duplicate business records from identical retried operations |
| Availability | Internal objective of 99.5% |
| Backup recovery point | 15 minutes where managed PITR is configured |
| Recovery time | Within 4 hours in tested recovery scenario |
| Data isolation | Zero cross-tenant access |
| Accessibility | Target WCAG 2.2 AA for core web flows |

### 16.2 Security requirements

- TLS in transit.
- Encryption at rest where supported.
- Private evidence storage.
- Multi-factor authentication for privileged accounts.
- Strict tenant authorisation.
- Least privilege for workers and services.
- Short-lived upload/download authorisation.
- Dependency and vulnerability scanning.
- Secret management.
- Secure token logging controls.
- Web application security testing.
- Automated tenant-isolation tests.
- Backup restoration exercises.
- Incident response procedure.
- Security-sensitive audit logging.

### 16.3 Administrative support access

SubbieSync administrators should not automatically have unrestricted access to customer evidence.

Use:
- Tenant metadata access for ordinary support.
- Time-limited privileged access where needed.
- Recorded reason for each exceptional access.
- Customer permission or another applicable basis.
- Audit history.
- Prohibition against editing signed records.

## 17. Scalability and cost strategy

### 17.1 Scale the architecture gradually
| Stage | Indicative customer businesses | Architecture |
| Pilot | 5–20 | Modular monolith, managed Postgres and object storage |
| Early commercial | 20–500 | Separate worker scaling, better monitoring |
| Growth | 500–5,000 | Query optimisation, connection pooling and cache |
| Expansion | 5,000–50,000 | Read replicas, partitioning where justified |
| Large scale | 50,000+ | Selective service separation and workload isolation |

These thresholds are planning guides. Real scaling decisions should depend on request volumes, evidence sizes, workloads and measured bottlenecks.

### 17.2 Largest likely cost drivers
1. Photo and video storage.
2. Media delivery.
3. SMS messages.
4. AI transcription.
5. Customer support.
6. Database growth.
7. PDF generation.
8. External accounting integration maintenance.

Do not assume infrastructure will be the primary business cost. For a small vertical SaaS product, onboarding and support can be substantially more expensive.

### 17.3 Storage volume example
Assumptions per business:
- 100 variations monthly.
- Five photos per variation.
- Average original photo size of 3 MB.

This produces approximately 1.5 GB of original photos monthly, or 18 GB annually per continuously active business.

At 10,000 businesses meeting those assumptions, the annual intake would be approximately 180 TB before previews, backups and deletion.

Consequently:
- Generate lightweight previews.
- Serve previews during ordinary browsing.
- Retain original evidence according to agreed retention policy.
- Avoid video uploads in MVP unless strongly validated.
- Track storage by business.
- Make extra capacity transparent in subscription tiers.
- Do not silently delete historical evidence to enforce a quota.

### 18. Business model and pricing strategy

### 18.1 Recommended economic model
Use business-level SaaS subscriptions rather than a fee per variation or a percentage of disputed money recovered.
Why?
A per-variation charge discourages the central behaviour the product is intended to encourage: recording all potential extra work.

A success-fee model introduces disputes over attribution, uncertain revenue and potentially more complex regulatory considerations.

Per-business pricing is simpler to understand and supports predictable recurring revenue.

### 18.2 Proposed subscription plans
All prices below are proposed Australian dollar prices excluding GST where applicable. They are hypotheses to test, not established market willingness to pay.
| Feature | Solo | Trade | Pro |
| Monthly price | $39 | $99 | $199 |
| Included business users | 1 | 10 | 30 |
| Active projects | 3 | 20 | 100 |
| Variation capture | Unlimited reasonable use | Unlimited reasonable use | Unlimited reasonable use |
| Photo evidence | Yes | Yes | Yes |
| Offline capture | Yes | Yes | Yes |
| External review links | Yes | Yes | Yes |
| Evidence PDFs | Yes | Yes | Yes |
| Claim reconciliation | Basic | Full | Full |
| Team roles | Basic | Yes | Advanced |
| Notice reminders | Yes | Yes | Yes |
| Reports | Basic | Standard | Advanced |
| Included storage | 10 GB | 50 GB | 200 GB |
| AI drafting allowance | Limited | Standard | Higher |
| Support | Email | Email | Priority |
| Accounting integrations | Evaluate | Phase 2 | Phase 2 |

**Pricing decisions**:
- Prioritise the $99 Trade plan.
- Keep external recipients unlimited and free.
- Do not charge subcontractors per completed acknowledgement.
- Include reasonable messaging allowances.
- Offer additional storage with clear pricing.
- Never charge an unexpected fee to retrieve a signed evidence record.
- Offer annual subscriptions only after retention is validated.

### 18.3 Founding customer pilot
I recommend replacing a free beta with a paid, founder-supported design-partner programme.

| Pilot inclusion | Proposed offer |
| --- | --- |
| Duration | 60 days |
| Price | A$149 per business, plus GST if applicable |
| Users | Up to 10 |
| Projects | Up to 5 active pilot projects |
| Setup | Founder-assisted |
| Training | One short team session |
| Features | Released pilot functionality |
| Support | Direct founder support |
| Existing variation import | Included for up to 50 suitable records |
| Feedback | Short weekly review |
| Final report | Measured usage and commercial workflow outcomes |
| Renewal | Optional, proposed $99/month Trade plan |
| Cancellation | No automatic transition without clear consent |
| Data export | Included |
| Founding customer benefit | 25% off the Trade plan for first 12 months after pilot |

The 25% founding discount would make the current proposed Trade plan A$74.25/month for that period.

If sold before a functioning MVP exists, the agreement should clearly specify:
- What is available now.
- What is planned.
- Anticipated start date.
- The agreed acceptance criteria.
- Refund arrangements if you cannot deliver the agreed pilot.

Do not sell unimplemented capabilities as already available.

### 18.4 Illustrative customer ROI

`subbiesync-roi-calculator.zip`

Additional billing opportunity is not the same as collected revenue or profit. Actual entitlement, collection and incremental costs must be assessed separately.
Use this model in demonstrations with customer-provided numbers. Do not invent a public claim such as "Our customers recover $10,000 every month."

### 18.5 Illustrative business revenue
| Paying businesses | Average monthly revenue/business | MRR | ARR |
| 5 | $99 | $495 | $5,940 |
| 25 | $99 | $2,475 | $29,700 |
| 100 | $99 | $9,900 | $118,800 |
| 250 | $99 | $24,750 | $297,000 |
| 500 | $99 | $49,500 | $594,000 |
| 1,000 | $99 | $99,000 | $1,188,000 |
| 5,000 | $99 | $495,000 | $5,940,000 |

These figures assume all listed businesses are paying the same average subscription. They exclude acquisition costs, churn, discounting, taxes and operating expenses.

### 18.6 Unit economics
Illustrative assumptions for a Trade customer:
| Monthly item | Estimated planning allowance |
| Subscription revenue | $99.00 |
| Allocated hosting and database | $4.00 |
| Evidence storage and delivery | $3.00 |
| Messaging | $4.00 |
| Optional AI processing | $2.00 |
| Subscription processing | $3.00 |
| Direct support allocation | $10.00 |
| Contribution before fixed expenses | $73.00 |
Approximate contribution margin: 74%.

Actual provider costs and usage should be benchmarked before setting final entitlements.

At this illustrative contribution level:
- A $300 acquisition cost would take approximately 4.1 months to recover.
- Monthly fixed operating costs of $30,000 would require approximately 411 equivalent customers to cover them.
- Monthly fixed operating costs of $60,000 would require approximately 822 equivalent customers.
Founder salaries, legal expenses, development, insurance, support staffing and general overhead must be included in the real business model.

### 18.7 Payment system
Use a mature subscription billing provider such as Stripe Billing, subject to provider evaluation.

MVP requirements:
- Hosted checkout.
- Subscription invoices.
- Applicable GST configuration.
- Card payment.
- Self-service billing portal.
- Webhook-based subscription status.
- Failed payment recovery.
- Subscription cancellation.
- Subscription entitlement management.
- Account read-only grace period.
- Customer data export.

SubbieSync should not store card numbers.

For the first five pilots, a manually issued business invoice and bank transfer is also reasonable. Do not delay commercial validation while developing subscription automation.

## 25. SubbieSync administration platform
The internal administration platform should serve the SubbieSync team, not customer businesses.

### 25.1 Admin information architecture

```mermaid
flowchart TD
    A[SubbieSync Admin] --> B[Operational Overview]
    A --> C[Customer Businesses]
    A --> D[Subscriptions]
    A --> E[System Operations]
    A --> F[Support]
    A --> G[Security and Audit]
    A --> H[Configuration]
    E --> I[Failed Jobs]
    E --> J[Message Delivery]
    E --> K[Storage Usage]
    F --> L[Support Cases]
    G --> M[Privileged Access History]
```

### 25.2 Admin dashboard

| Metric | Reason |
| --- | --- |
| Total paying businesses | Commercial growth |
| Pilot businesses | Validation progress |
| Monthly recurring revenue | Business performance |
| Active businesses | Product engagement |
| Customer churn | Retention |
| Variations created | Core product adoption |
| External acknowledgement completion rate | Workflow effectiveness |
| Failed synchronization events | Field reliability |
| Failed messages | Communication reliability |
| Background job backlog | Operational health |
| AI cost per tenant | Cost management |
| Storage per tenant | Infrastructure management |
| Support cases by business | Customer success |
| Security incidents | Risk monitoring |

### 25.3 Admin actions
- View subscription and onboarding state.
- Configure approved feature flags.
- Retry failed background jobs safely.
- Review delivery failures.
- Revoke compromised approval requests.
- Suspend abusive accounts.
- Assist with documented export requests.
- Manage support cases.
- Review privileged access logs.
- Apply versioned configuration changes.

Administrators must not silently modify variations, impersonate signers, mark contractual notices as validly served or delete inconvenient audit events.

## 26. Product analytics and success metrics

### 26.1 North Star metric
Number of variations per active business per month that reach a reviewed, claim-ready state.

This is preferable to simply counting photos, sign-ins or variations created.

A claim-ready record should contain sufficient reviewed information to be considered for a claim by the responsible commercial user. It does not mean statutory entitlement has been verified.

### 26.2 Product funnel

```mermaid
flowchart LR
    A[Business created] --> B[First project]
    B --> C[First variation]
    C --> D[Evidence added]
    D --> E[Reviewed record]
    E --> F[External acknowledgement or decision]
    F --> G[Claim-support inclusion]
    G --> H[Measured customer value]
```

Not every variation needs an external approval to be considered for a claim; the funnel is an adoption measurement model rather than a compulsory legal workflow.

### 26.3 Analytics events
**Examples**:

- `business.created`
- `business.onboarding_completed`
- `project.created`
- `variation.capture_started`
- `variation.saved_locally`
- `variation.synced`
- `variation.reviewed`
- `variation.revision_issued`
- `variation.notice_sent`
- `approval.request_sent`
- `approval.request_opened`
- `approval.decision_submitted`
- `claim_batch.created`
- `claim_batch.exported`
- `subscription.started`
- `subscription.cancelled`


Do not include sensitive photographs, contract text, private communications, approval tokens or unnecessary contact data in product analytics payloads.

### 26.4 Metrics by business function
| Function | Metrics |
| --- | --- |
| Acquisition | Qualified leads, demonstration rate, acquisition cost |
| Activation | Time to first project, time to first variation |
| Adoption | Weekly active businesses, variations per project |
| Workflow | Capture duration, review completion and response time |
| Value | Time saved, identified omitted work, customer-reported outcomes |
| Retention | Pilot conversion, logo churn, revenue churn |
| Reliability | Data-loss incidents, sync failures, delivery failures |
| Economics | ARPA, infrastructure cost per business, contribution margin |
| Support | Tickets per business, resolution time |

When measuring additional billed or received amounts, distinguish:
- Value identified.
- Value proposed.
- Value accepted.
- Value included in a claim.
- Value actually paid.

Do not attribute all collected revenue to SubbieSync without evidence.

## 27. Feasibility and risk assessment

### 27.1 Risk register
| ID | Risk | Probability | Impact | Mitigation |
| --- | --- | --- | --- | --- |
| R01 | Existing software already solves the problem | High | High | Validate switching motivation before developing |
| R02 | Foremen do not use the application | High | High | Under-one-minute capture, offline operation and observed usability testing |
| R03 | Supervisors refuse external approval links | Medium–high | High | Account-free acknowledgements, export and external response recording |
| R04 | Signer lacks commercial authority | High | High | Separate acknowledgement and price acceptance; record authority |
| R05 | Contractual notice rules differ | High | High | Manually confirmed project-specific rules |
| R06 | Customer relies on an inaccurate deadline | Medium | Very high | Explicit uncertainty, rule versioning and legal review |
| R07 | Product marketed as guaranteeing legal protection | Medium | High | Review website and sales claims |
| R08 | Evidence lost during offline operation | Medium | Very high | Durable local storage, retry testing and upload verification |
| R09 | Evidence exposed across tenants | Low if controlled | Very high | Tenant constraints, permission testing and security review |
| R10 | AI invents material facts | Medium | High | Original-source preservation and human review |
| R11 | Signing link is forwarded or intercepted | Medium | High | Recipient controls, revocation and step-up verification |
| R12 | Customer evidence reveals confidential site details | Medium | High | Data minimisation and scoped access |
| R13 | Storage costs escalate | Medium | Medium–high | Previews, usage limits and documented retention |
| R14 | SMS costs or abuse escalate | Medium | Medium | Rate limits and allowances |
| R15 | Integration work delays launch | High | Medium | CSV-first strategy |
| R16 | Customer acquisition costs exceed margins | Medium–high | High | Founder-led sales and referral channels |
| R17 | Pilot customers request bespoke functionality | High | Medium | Strict repeatable scope and change prioritisation |
| R18 | Builder becomes insolvent | External | High for customer | Clear limitation: documentation does not prevent insolvency |
| R19 | Customers expect automated debt collection | Medium | Medium | Clear product boundaries |
| R20 | Business name conflicts | Unknown | Medium–high | Trademark, business-name and domain clearance before launch |
| R21 | Outbound marketing breaches consent rules | Medium | High | Consent records, call screening and suppression list |
| R22 | Legal requirements change | Medium | High | Versioned legal content and assigned review ownership |

### 27.2 Biggest technical risk
The offline evidence workflow is likely to be the most difficult part of development.

Test the following before the paid pilot:
- Airplane mode.
- Intermittent signal.
- Upload interruption.
- Application termination.
- Device restart.
- Large photo collections.
- Low disk space.
- Expired authentication.
- Concurrent edits.
- Duplicate requests.
- Expired upload URLs.
- Partial attachment finalisation.

An AI drafting failure is inconvenient. Losing a photograph or variation record may materially harm the customer's business.

Prioritise accordingly.

### 27.3 Biggest commercial risk
The biggest commercial risk is that subcontractors recognise the problem but are unwilling to maintain another system.

The solution must fit their existing communication patterns.

If pilots show that field capture is not adopted, investigate:
1. Email forwarding into a project.
2. Simplified browser-based field capture.
3. Approved message-import workflows.
4. Office-led variation recording.
5. Integration with existing job management systems.

Do not assume that React Native is necessarily the correct field experience merely because it is a technology your team knows well.

## 28. Team structure and implementation plan
For a four-person founding team, I recommend keeping ownership relatively simple.
| Team member | Primary responsibility |
| --- | --- |
| Person 1 | Product discovery, founder-led sales and product management |
| Person 2 | Product design, SvelteKit workspace and external review experience |
| Person 3 | React Native capture and offline synchronization |
| Person 4 | Hono backend, PostgreSQL and variation domain |
| Person 5 | Evidence pipeline, approvals, PDF generation and integrations |
| Person 6 | Platform engineering, security, testing and release automation |

These are primary responsibilities, not rigid departmental boundaries.

At least two team members should participate in customer conversations each week. Do not isolate customer understanding with one founder.

### 28.1 Proposed development schedule
| Workstream | Week 1–2 | Week 3–4 | Week 5–6 | Week 7–8 | Week 9–10 | Week 11–12 |
| --- | --- | --- | --- | --- | --- | --- |
| Discovery | Primary | Continue | Feedback | Feedback | Feedback | Feedback |
| Paid pilot acquisition | Primary | Primary | Continue |  |  |  |
| UX prototype | Primary | Refine |  |  |  |  |
| Business/project setup |  | Build | Complete |  |  |  |
| Mobile capture | Prototype | Build | Build | Harden |  |  |
| Variation domain |  | Build | Complete | Harden |  |  |
| Evidence storage |  | Build | Complete | Harden |  |  |
| External approvals |  | Prototype | Build | Complete | Harden |  |
| Claim reconciliation |  |  | Prototype | Build | Complete |  |
| Reports |  |  |  | Build | Complete |  |
| Optional AI drafting |  |  | Test | Build if justified | Harden |  |
| Security and QA | Plan | Continuous | Continuous | Continuous | Continuous | Release review |
| Pilot readiness |  |  |  |  | Test | Launch |

This is an indicative 12-week development plan, contingent on customer validation, legal review, existing software foundations and team availability. The 60-day live pilot follows once core release criteria are met.

### 28.2 Development backlog
| Epic | Priority | Indicative engineering effort |
| --- | --- | --- |
| Authentication and tenancy | P0 | 8–15 person-days |
| Business/project management | P0 | 8–12 |
| Mobile offline capture and sync | P0 | 25–40 |
| Variation domain and revisions | P0 | 15–22 |
| Evidence storage and processing | P0 | 12–20 |
| Secure external reviews | P0 | 15–25 |
| PDF generation | P0 | 8–15 |
| Manual notice reminders | P0 | 8–12 |
| Claim reconciliation | P0 | 12–20 |
| Web dashboards | P0 | 12–18 |
| Notifications | P0 | 6–12 |
| CSV exports | P0 | 4–8 |
| AI drafting | P1 | 5–12 |
| Billing | P1 | 4–8 |
| Basic administration | P1 | 5–10 |
| Security, QA and release | P0 | 20–35 |

Total indicative effort is approximately 167–272 engineering person-days, including the deferred-or-conditional P1 epics.

Customer discovery, legal review, product design iterations and pilot support are additional activities or may overlap with this effort.

### 28.3 MVP release gates
Do not begin live customer use until:
- [ ] Tenant isolation tested.
- [ ] Offline records survive application restart.
- [ ] Evidence uploads can be recovered or retried.
- [ ] Signed records cannot be silently overwritten.
- [ ] External links are revocable and version-bound.
- [ ] Partial acceptance works.
- [ ] Notice terminology and declarations reviewed.
- [ ] Pricing and GST calculations tested.
- [ ] Duplicate claim allocations controlled.
- [ ] Customer export tested.
- [ ] Privacy policy and pilot terms prepared.
- [ ] External processor handling reviewed.
- [ ] Backup recovery tested.
- [ ] Support escalation procedure established.

## 29. Product roadmap beyond MVP

#### Stage 0 — Discovery and design partners

**Indicative duration**: 2–4 weeks.

Deliverables:
- 15 qualified business interviews.
- Five external supervisor interviews.
- Competitor demonstrations.
- Clickable prototype.
- Basic landing page.
- Pilot agreement.
- Five paid pilot commitments.

**Exit condition**: Sufficient evidence of recurring pain and willingness to pay.

#### Stage 1 — Pilot MVP

**Indicative duration**: 8–12 weeks of focused development, followed by pilot execution.

Deliverables:
- Business and projects.
- Mobile capture.
- Offline sync.
- Variation register.
- Separate acknowledgement and commercial approvals.
- Evidence documents.
- Notice reminders.
- Claim reconciliation.
- Basic reporting.

**Exit condition**: Usage, reliability and renewal objectives demonstrated by pilot customers.

#### Stage 2 — Commercial operations

**Indicative timing**: Months 4–9, subject to validation.

Potential capabilities:
- Direct Xero and MYOB integrations.
- Email forwarding.
- Rate libraries.
- Advanced pricing.
- Configurable variation templates.
- Advanced variation allocation.
- Lawyer-reviewed claim templates.
- Payment-status reconciliation.
- Contract clause extraction with human confirmation.
- More extensive NSW commercial workflows.

#### Stage 3 — Revenue intelligence

**Indicative timing**: Months 9–18.

Potential capabilities:
- Revenue leakage detection.
- Estimate-versus-final variation comparison.
- Project commercial exposure.
- Cross-project trends.
- Cash-flow forecast inputs.
- Recurring causes of variations.
- Advanced document search.
- Evidence completeness recommendations.
- Additional state and territory modules.

#### Stage 4 — Connected contractor platform
Longer-term opportunities:
- Builder commercial collaboration.
- Industry-standard integrations.
- Multi-business group accounts.
- Enterprise identity.
- Advanced retention tracking.
- Contract portfolio dashboards.
- Commercial document exchange.
- Authorised third-party adviser access.
- Permission-aware project assistants.

### 29.1 Future feature prioritisation
| Feature | Value hypothesis | Effort | Priority after MVP |
| --- | --- | --- | --- |
| Email-to-variation ingestion | High | Medium | High |
| Accounting sync | High | Medium–high | High |
| Contract clause extraction | High | High | High after legal review |
| Claim-support templates for builders | High | Medium | High |
| Saved labour/material bundles | Medium–high | Low | High |
| Multilingual voice notes | Medium | Low–medium | Medium |
| Drawing revision references | High for selected trades | Medium | Medium |
| Retention tracking | Medium | Medium | Medium |
| Extension of time records | Potentially high | High | Evaluate |
| Builder-level response analytics | Medium | Medium | Evaluate |
| Customer document chatbot | Uncertain | Medium | Low |
| Predictive payment scores | Uncertain | High | Low |
| Autonomous commercial agents | Uncertain | High | Avoid initially |
| Marketplace | Unvalidated | Very high | Avoid initially |

## 30. Product website strategy

### 30.1 Information architecture

**MVP marketing website**:

/
├── /how-it-works
├── /pilot
├── /pricing
├── /security
├── /about
├── /book-demo
├── /resources
│   ├── /variation-register-template
│   └── /variation-documentation-checklist
├── /privacy
└── /terms


**Later**:

/for
├── /electrical-contractors
├── /plumbing-contractors
├── /mechanical-contractors
└── /interior-subcontractors

/customers
/integrations
/help



### 30.2 Recommended landing page content

#### Section 1 — Hero

**Headline**: `Record extra work before it gets forgotten.`

**Supporting copy**:
`SubbieSync helps Australian construction subcontractors capture variations, organise photographic evidence, request acknowledgements and prepare clearer claim-support records — without asking builders to install another app.`

**Primary CTA**: Book a 15-minute demonstration

**Secondary CTA**: View the founding customer pilot

#### Section 2 — The problem

Extra work shouldn't disappear between the site and the office.
- Verbal instructions are difficult to reconstruct.
- Site photos are scattered across devices.
- Commercial approval and factual acknowledgement are confused.
- Contract notice dates can be overlooked.
- Completed variations can be omitted from billing.

#### Section 3 — Who it is for

Commercial trade subcontractors undertaking project-based construction work:

- Electrical contractors
- Plumbing contractors
- Mechanical contractors
- Interior trade contractors



#### Section 4 — How it works

```mermaid
flowchart LR
    A[Capture extra work] --> B[Review scope and evidence]
    B --> C[Request acknowledgement or price approval]
    C --> D[Prepare claim-support records]
```

#### Section 5 — Product benefits

- Record extra work on site.
- Keep photographs and supporting details together.
- Maintain your own variation register.
- Obtain appropriate acknowledgements.
- Identify outstanding commercial decisions.
- Prepare clearer claim-support documents.

#### Section 6 — Founding customer pilot

`Help shape SubbieSync around real construction workflows.`

- 60-day assisted pilot.
- Proposed price: A$149 plus GST where applicable.
- Up to 10 users and five pilot projects.
- Founder-assisted onboarding.
- Direct feedback and support.
- Data export included.
- No long-term commitment.
The website must distinguish between functionality available at the time and development commitments.

#### Section 7 — Security and data handling

Explain:
- Who controls business records.
- How access is restricted.
- How evidence is retained.
- How issued records are versioned.
- How recipients access shared documents.
- How external AI processing is handled.
- How businesses export their data.
- The actual verified hosting and data processing arrangements.

Avoid claims such as "bank-grade security", "court-proof evidence" or "100% secure."

#### Section 8 — Founding team

`SubbieSync is being developed by a four-person software team working with Australian construction businesses to create a practical commercial workflow for subcontractors.`

Add genuine team member names, roles and relevant experience.

Do not imply that the developers have construction industry or legal expertise unless this is true.

#### Section 9 — Frequently asked questions

Include:
- Do builders need to install the application?
- Does this replace Xero?
- Can I use SubbieSync offline?
- Can supervisors acknowledge work without approving its price?
- What happens if someone refuses to sign?
- Can I export my records?
- Is SubbieSync a legal advice or debt recovery service?
- What is included in the pilot?
- What happens when the pilot ends?

#### Section 10 — Final CTA

Show us how your business handles variations today. We'll demonstrate how SubbieSync could fit your existing process.

**Book a 15-minute demonstration.**

## 31. AI agent prompt to create the product website
Give the following prompt to your preferred website design and development AI agent. It is intentionally explicit about marketing claims, product readiness and conversion objectives.

`ai/eb/_eb-2-Top-10/2-Products/2-SubbieSync/4-Website-Prompt.md`


## 32. Website promotion and case study strategy
Your first case studies should be based on measured pilot results rather than generic testimonials.

### 32.1 Case study structure
1. Customer trade and business profile.
2. Previous variation workflow.
3. Specific operational difficulties.
4. Pilot implementation.
5. Number of variations recorded.
6. Measured administrative time before and after.
7. External response completion.
8. Identified missing billing items, if demonstrated.
9. Commercial outcome and limitations.
10. Approved customer quotation.

**Example of acceptable reporting**:
`During a 60-day pilot, the customer recorded 24 variations. Their reported preparation time for comparable variation-support documents fell from five hours to two hours.`

Only use such wording when the actual pilot data supports it.

**Avoid**:
`SubbieSync increased revenue by 300% and guaranteed every variation was paid.`

Unless independently substantiated, this would be misleading.

### 32.2 Website conversion measurements

| Event | Purpose |
| Landing page view | Measure relevant traffic |
| How-it-works interaction | Understand product interest |
| Pilot page visit | Commercial intent |
| Pricing page visit | Pricing interest |
| Demo form started | Conversion intent |
| Demo form submitted | Qualified lead |
| Demonstration attended | Sales progression |
| Pilot offer accepted | Commercial validation |
| Pilot payment received | Actual customer acquisition |

## 34. Recommended internal CRM structure
Use a simple spreadsheet or inexpensive CRM initially.

**Fields**:

Lead ID
Business Name
Trade Category
Location
Website
Public Business Phone
Published Email
Contact Name
Job Role
Source
Qualification Status
Consent Basis
Consent Date
Do Not Contact Status
Number of Active Projects
Estimated Variations per Month
Current Software
Identified Problem
Historical Example
Decision Maker Identified
Lead Score
First Contact Date
Last Contact Date
Next Action
Demonstration Date
Pilot Price Presented
Commercial Objection
Pilot Decision
Payment Status
Assigned Founder
Notes


Suggested status **flow**:

```mermaid
flowchart LR
    A[Researched] --> B[Contacted]
    B --> C[Discovery]
    C --> D[Qualified]
    D --> E[Demo]
    E --> F[Pilot Offered]
    F --> G[Won]
    F --> H[Lost]
    F --> I[Deferred]
```

Keep consent and do-not-contact information independent of sales status.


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
