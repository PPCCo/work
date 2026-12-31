# SubbieSync — "pg-boss now, Temporal later" Architecture

## 1. Executive recommendation

For SubbieSync MVP, we will NOT use Temporal. However, you should design the architecture so that Temporal can be introduced selectively when the product's commercial workflows become more sophisticated.

For the initial version, I want to go with **PostgreSQL + pg-boss + a dedicated Node.js background worker**.

Since we already use PostgreSQL, pg-boss provides scheduling, delayed execution, retries, dead-letter queues and background processing without introducing another infrastructure service.

Temporal becomes significantly more valuable when you need to orchestrate long-running, multi-stage business processes involving human decisions, external systems, deadlines, escalations and recovery from partial failures.

The distinction is between needing a **reliable job-processing system** and needing a **durable business-process orchestration engine**.

## My architectural recommendation

| Temporal for MVP                    | Defer                     |
| ----------------------------------- | ------------------------- |
| pg-boss                             | Recommended               |
| BullMQ                              | Good alternative          |
| Custom job-processing engine        | Avoid                     |
| Temporal Cloud for future workflows | Strong candidate          |
| Self-hosted Temporal                | Not recommended initially |

# 2. What Temporal really provides

Temporal is sometimes mistaken for a sophisticated job queue. Its real value is much broader. Temporal persists workflow execution history and can reconstruct workflow state after worker failures. Its timers can survive application restarts, and running workflows can receive external messages such as human decisions. This is not our requirement for now.

| Capability                         | Traditional job queue                | Temporal                                                 |
| ---------------------------------- | ------------------------------------ | -------------------------------------------------------- |
| Background jobs                    | Yes                                  | Yes                                                      |
| Scheduled jobs                     | Yes                                  | Yes                                                      |
| Delayed execution                  | Yes                                  | Yes                                                      |
| Automatic retries                  | Yes                                  | Yes                                                      |
| Exponential backoff                | Yes                                  | Yes                                                      |
| Concurrent processing              | Yes                                  | Yes                                                      |
| Multi-step pipelines               | Possible                             | Native                                                   |
| Long-running stateful workflows    | Requires additional design           | Native                                                   |
| Waiting for human decisions        | Requires application state           | Native                                                   |
| Durable workflow timers            | Requires persisted jobs or deadlines | Native                                                   |
| External workflow signals          | Requires application logic           | Native                                                   |
| Resume orchestration after failure | Requires explicit state management   | Native                                                   |
| Workflow versioning                | Application-managed                  | Dedicated mechanisms                                     |
| Compensating transactions          | Application-managed                  | Orchestration support; compensation logic still required |
| Workflow execution visibility      | Queue/job level                      | Full workflow history                                    |

While SubbieSync needs scheduling and retries. But for the MVP, most processes do not need to preserve the execution state of complex business processes over days, weeks or months.

# 3. Evaluation of SubbieSync workflows

## 3.1 Feature-by-feature assessment

The suitability ratings below represent my engineering assessment of Temporal's incremental value over a conventional durable job queue.

Temporal suitability by SubbieSync feature

| Feature | Suitability |
| --- | --- |
| Send emails and SMS | 2/10 |
| Photo processing | 2/10 |
| PDF generation | 2/10 |
| Voice transcription and AI drafting | 3/10 |
| Offline device synchronisation | 1/10 |
| Simple variation reminders | 3/10 |
| External variation approval lifecycle | 6/10 |
| Contract deadline management | 6/10 |
| Xero integration and reconciliation | 6/10 |
| Multi-stage commercial approvals | 9/10 |
| Progress claim lifecycle | 9/10 |
| Dispute resolution workflows | 9/10 |

| SubbieSync feature                    | MVP solution                 | Future Temporal value |
| ------------------------------------- | ---------------------------- | --------------------- |
| Email delivery through Sender.net     | pg-boss                      | Low                   |
| SMS delivery through Mobile Message   | pg-boss                      | Low                   |
| Expo push notifications               | pg-boss                      | Low                   |
| Photo compression                     | pg-boss                      | Low                   |
| Malware scanning                      | pg-boss                      | Low                   |
| Evidence integrity verification       | pg-boss                      | Low                   |
| PDF generation                        | pg-boss                      | Low                   |
| Voice transcription                   | pg-boss                      | Low                   |
| AI scope drafting                     | pg-boss                      | Low                   |
| Approval reminders                    | Scheduled pg-boss jobs       | Medium                |
| Approval link expiration              | PostgreSQL expiry validation | Low                   |
| Notice deadline reminders             | PostgreSQL + scheduled jobs  | Medium                |
| Variation acknowledgement lifecycle   | Database state + pg-boss     | Medium                |
| Weekly commercial reports             | Scheduled pg-boss jobs       | Low                   |
| Monthly claim preparation reminders   | Scheduled pg-boss jobs       | Low                   |
| Xero synchronisation                  | pg-boss initially            | Medium                |
| Multi-stage commercial approvals      | Defer                        | High                  |
| Progress claim submission lifecycle   | Defer                        | High                  |
| Long-running payment reconciliation   | Defer                        | High                  |
| Dispute management                    | Defer                        | High                  |
| Multi-system commercial orchestration | Defer                        | Very high             |

Most of the MVP's asynchronous work consists of relatively independent jobs with clear inputs, outputs and retry policies.

Temporal could execute them, but it would not necessarily make them simpler.

# 4. Where Temporal would genuinely benefit SubbieSync

There are five areas where I see a compelling future use case.

## 4.1 Variation approval lifecycle

Suppose the variation process evolves into the following:

```mermaid
flowchart TD
    A[Variation submitted] --> B[Send acknowledgement request]
    B --> C{Response received?}
    C -->|No| D[Wait 24 hours]
    D --> E[Send reminder]
    E --> F{Response received?}
    F -->|No| G[Escalate to contracts administrator]
    F -->|Yes| H[Process acknowledgement]
    C -->|Yes| H
    H --> I{Commercial approval required?}
    I -->|Yes| J[Request commercial approval]
    J --> K{Commercial decision}
    K -->|Accepted| L[Generate evidence pack]
    K -->|Partially accepted| M[Request revised pricing]
    K -->|Declined| N[Open dispute record]
    M --> J
    I -->|No| L
    L --> O[Notify subcontractor]
    O --> P[Consider for next progress claim]
```

Temporal is particularly good at orchestrating this kind of process because it can:

- Wait for external decisions.
- Maintain multiple durable timers.
- Cancel unnecessary reminders.
- Escalate when configured conditions are met.
- Retry failed external operations.
- Resume orchestration following a worker restart.
- Preserve the workflow's execution history.

However, the MVP does not need this entire process.

For a simple acknowledgement request with one reminder, PostgreSQL and pg-boss are sufficient.

## 4.2 Contractual notice reminders and deadline management

Imagine the customer configures the following reminder sequence:

| Timing                      | Action                                            |
| --------------------------- | ------------------------------------------------- |
| Instruction recorded        | Identify applicable confirmed notice requirements |
| 24 hours before deadline    | Notify commercial manager                         |
| 4 hours before deadline     | Escalate internally                               |
| Deadline reached            | Flag for urgent review                            |
| Notice recorded as served   | Cancel future reminders                           |
| Notice requirements amended | Recalculate reminder dates                        |

Temporal would make this orchestration relatively intuitive, particularly when notice rules change while workflows are running.

But for MVP, you could achieve the same result using a `project_obligations` table and scheduled jobs.

**Neither Temporal nor pg-boss determines whether a legal deadline is correct.** Contract interpretation, public holidays, business-day calculations, changes to contract terms and applicable legislation remain application-domain responsibilities.

## 4.3 Progress claim lifecycle

This is potentially the strongest future use case for Temporal.

```mermaid
flowchart TD
    A[Approaching claim cut-off] --> B[Identify unclaimed work]
    B --> C[Prepare draft claim]
    C --> D[Wait for commercial manager review]
    D --> E{Approved internally?}
    E -->|No| F[Correct claim]
    F --> D
    E -->|Yes| G[Record claim issuance]
    G --> H[Wait for payment schedule or other response]
    H --> I{Response received?}
    I -->|Yes| J[Reconcile assessed amounts]
    I -->|No| K[Flag for commercial review]
    J --> L{Difference identified?}
    L -->|Yes| M[Review disputed amounts]
    L -->|No| N[Wait for payment]
    M --> N
    N --> O[Reconcile Xero payment status]
    O --> P{Outstanding balance?}
    P -->|Yes| Q[Schedule internal follow-up]
    Q --> N
    P -->|No| R[Complete workflow]
```

This process involves:

- Multiple participants.
- Customer decisions.
- External accounting systems.
- Long waiting periods.
- Relevant notice and response dates.
- Partial payments.
- Changing commercial requirements.
- Escalations.
- Workflow cancellation and amendments.

Building and maintaining all the orchestration manually could become more complex than adopting Temporal.

For Phase 2 or Phase 3, I would seriously consider Temporal for this workflow.

## 4.4 Accounting integration and reconciliation

Consider a future Xero integration:

1. User approves claim allocations.
2. SubbieSync creates a draft invoice in Xero.
3. Xero temporarily rejects the request.
4. The request is retried.
5. The invoice is successfully created.
6. The accountant reviews and authorises it in Xero.
7. SubbieSync receives an update.
8. The invoice becomes partially paid.
9. Subsequent payments are reconciled.
10. The outstanding balance becomes zero.

Temporal could maintain the lifecycle of such a process.

However, if the initial integration simply creates draft invoices and periodically retrieves their payment status, pg-boss is enough.

## 4.5 Complex dispute resolution

A future dispute assistance module might involve:

- Collecting supporting evidence.
- Requesting missing documentation.
- Obtaining internal approval.
- Preparing a reviewed commercial response.
- Engaging an external adviser.
- Tracking deadlines.
- Recording correspondence.
- Waiting for responses.
- Recording a resolution.

Temporal is a strong candidate for orchestrating these processes.

It should still not independently make legal decisions or automatically issue sensitive correspondence without the required human review.

# 5. Comparing the alternatives

## 5.1 PostgreSQL + pg-boss

pg-boss is a Node.js background job-processing library built on PostgreSQL.

It provides:

- Persistent job queues.
- Scheduled and deferred jobs.
- Automatic retries.
- Exponential backoff.
- Concurrency controls.
- Dead-letter queues.
- Job dependencies.
- Priority handling.
- Queue monitoring.
- Transactional job creation.

The current documentation also provides transaction adapters for Drizzle and Prisma (`https://pgboss.io/api/adapters`) and opentelemetry (`https://pgboss.io/opentelemetry`).

GitHub: [timgit/pg-boss](https://github.com/timgit/pg-boss)

### Advantages

- No additional database technology.
- Fits naturally into your Hono and PostgreSQL stack.
- Persistent jobs survive worker restarts.
- Job creation can be atomic with application database changes.
- Straightforward deployment on Northflank.
- Can run multiple workers.
- Lower operational complexity than Temporal.
- No separate job-queue service subscription.

### Disadvantages

- Job traffic shares database resources with your application.
- Requires monitoring of connection pools, queue tables, maintenance and storage.
- Complex long-running business orchestration still requires application logic.
- Less sophisticated workflow-level execution visibility than Temporal.
- Application must handle business-level cancellation and reconciliation.

### Suitability for SubbieSync MVP

**Excellent.**

## 5.2 Redis + BullMQ

BullMQ is another excellent option for background processing, supporting delayed jobs, retries, scheduling, concurrency, rate limiting and job dependencies

### Advantages

- Strong job-processing capabilities.
- Well suited to high-volume workloads.
- Familiar Node.js and TypeScript integration.
- Mature Redis-backed queue architecture.
- Suitable for media processing and notification workloads.
- Job monitoring tools available.

### Disadvantages

- Requires operating Redis as a reliable queue backend.
- Redis persistence and recovery must be configured appropriately.
- Unless you use a supported shared-transaction approach, writing business state to PostgreSQL and enqueuing a Redis job is not an atomic operation.
- A transactional outbox or equivalent mechanism is typically required.
- Does not provide Temporal's general-purpose durable workflow execution model.

### Suitability for SubbieSync MVP

**Very good**, particularly if you already have a properly configured managed Redis instance.

However, I would choose pg-boss for the initial version because PostgreSQL is already indispensable to SubbieSync.

## 5.3 Temporal Cloud

Temporal provides a significantly more capable business-process orchestration model.

### Advantages

- Durable execution.
- Automatic activity retries.
- Durable timers.
- Human-in-the-loop workflows.
- Workflow signals, queries and updates.
- Execution history.
- Long-running workflow recovery.
- Workflow versioning mechanisms.
- Excellent fit for distributed system orchestration.

### Disadvantages

- Additional architectural concepts for developers to understand.
- Workflow code must remain deterministic for replay.
- Additional deployment and versioning considerations.
- Requires Temporal workers even when using Temporal Cloud.
- Introduces another dependency and data-processing environment.
- Requires care around workflow history size and sensitive payloads.
- Can encourage modelling simple operations as unnecessarily complicated workflows.

Temporal distinguishes deterministic workflow orchestration from activities that perform external operations. Activities can execute more than once, so your side effects must still be designed to tolerate retries

### Suitability for SubbieSync MVP

**Technically suitable, but not necessary.**

## 5.4 Self-hosted Temporal

I would not recommend self-hosting Temporal at this stage.

You would become responsible for:

- Temporal service deployment.
- Persistence infrastructure.
- Service configuration.
- Database migrations.
- Security and network access.
- High availability.
- Monitoring.
- Backups and recovery.
- Upgrades.
- Incident response.

For a six-developer startup, these responsibilities consume time that could otherwise be spent acquiring customers and improving the product.

If you eventually choose Temporal, I would favour **Temporal Cloud** unless you have a compelling reason to operate it yourself.

# 6. Weighted architectural decision matrix

The following is my qualitative scoring based specifically on SubbieSync's proposed MVP requirements.

A higher score is better.

| Evaluation criteria                   | Weight | pg-boss | BullMQ | Temporal Cloud | Self-hosted Temporal |
| ------------------------------------- | ------ | ------- | ------ | -------------- | -------------------- |
| Simplicity                            | 20%    | 10      | 8      | 6              | 3                    |
| MVP feature coverage                  | 20%    | 9       | 9      | 10             | 10                   |
| Reliability when properly implemented | 15%    | 8       | 8      | 10             | 8                    |
| Development productivity              | 15%    | 9       | 9      | 7              | 5                    |
| Operational cost                      | 10%    | 10      | 8      | 8              | 5                    |
| Scalability                           | 10%    | 8       | 9      | 10             | 9                    |
| Future workflow capabilities          | 10%    | 5       | 6      | 10             | 10                   |

### Weighted suitability for SubbieSync MVP

**PostgreSQL + pg-boss**

8.65/10

**Redis + BullMQ**

8.25/10

**Temporal Cloud**

8.55/10

**Self-hosted Temporal**

7.20/10

Subjective architecture evaluation, not an independent performance benchmark.

Temporal Cloud scores surprisingly close to pg-boss because its reliability and future capabilities are genuinely valuable.

If you were building the complete commercial management platform from day one, rather than the narrowly focused MVP, I could reasonably recommend Temporal Cloud instead.

# 7. Recommended MVP architecture without Temporal

```mermaid
flowchart TB
    subgraph Applications
        MOBILE[React Native + Expo]
        WEB[SvelteKit Workspace]
        REVIEW[SvelteKit External Review]
    end

    MOBILE --> CF[Cloudflare]
    WEB --> CF
    REVIEW --> CF

    CF --> API[Hono API - Modular Monolith]

    API --> PG[(PostgreSQL)]

    subgraph PostgreSQL
        DOMAIN[Business Domain Tables]
        JOBS[pg-boss Job Tables]
        AUDIT[Audit Records]
        NOTIFICATIONS[Notification Records]
    end

    PG --- DOMAIN
    PG --- JOBS
    PG --- AUDIT
    PG --- NOTIFICATIONS

    JOBS --> WORKER[Node.js Background Worker]

    WORKER --> SMS[Mobile Message]
    WORKER --> EMAIL[Sender.net]
    WORKER --> PUSH[Expo Push]
    WORKER --> PDF[PDF Generation]
    WORKER --> AI[LLM / Transcription Provider]
    WORKER --> STORAGE[(Object Storage)]

    SMS --> WEBHOOKS[Webhook Endpoints]
    EMAIL --> WEBHOOKS
    WEBHOOKS --> API

    API --> SSE[Authenticated SSE]
    SSE --> WEB
```

## 7.1 Deployment on Northflank

I would initially deploy:

| Service             | Responsibility                                             |
| ------------------- | ---------------------------------------------------------- |
| `subbiesync-web`    | SvelteKit business workspace and external review pages     |
| `subbiesync-api`    | Hono REST API and SSE                                      |
| `subbiesync-worker` | pg-boss jobs and scheduled tasks                           |
| PostgreSQL          | Business data, jobs and audit records                      |
| Redis               | Optional caching, rate limiting and transient coordination |
| Object storage      | Photographs, audio, documents and PDFs                     |

There is no need to deploy a separate microservice for notifications, another for PDFs and another for AI processing.

Use independent modules and queues within the same worker application, with separate concurrency limits for different types of work.

# 8. How to implement scheduling and retries without Temporal

## 8.1 Suggested job queues

| Queue                        | Purpose                                    | Execution           |
| ---------------------------- | ------------------------------------------ | ------------------- |
| `notification.email`         | Send transactional emails                  | Immediate           |
| `notification.sms`           | Send SMS approval links                    | Immediate           |
| `notification.push`          | Send push notifications                    | Immediate           |
| `approval.reminder`          | Follow up unanswered requests              | Scheduled           |
| `obligation.reminder`        | Notify of confirmed obligations            | Scheduled           |
| `approval.receipt.generate`  | Generate approval artifacts                | Immediate           |
| `variation.pdf.generate`     | Generate variation PDFs                    | Immediate           |
| `evidence.process`           | Validate attachments and generate previews | Immediate           |
| `evidence.integrity.verify`  | Verify media integrity                     | Immediate           |
| `audio.transcribe`           | Convert voice notes to text                | Immediate           |
| `ai.scope.draft`             | Generate reviewed scope suggestions        | Immediate           |
| `report.weekly.generate`     | Produce weekly commercial digest           | Recurring           |
| `claim.reconciliation.check` | Identify upcoming claim preparation tasks  | Recurring           |
| `integration.xero.sync`      | Future accounting synchronisation          | Recurring/on demand |
| `operations.reconcile`       | Recover incomplete processing              | Recurring           |

## 8.2 Basic pg-boss setup

The following is an illustrative TypeScript implementation using the current pg-boss API style.

```typescript
import { PgBoss } from "pg-boss";

export const boss = new PgBoss(
  process.env.DATABASE_URL!
);

boss.on("error", (error) => {
  console.error("Job queue error", error);
});

await boss.start();

await boss.createQueue(
  "notification.sms.failed"
);

await boss.createQueue(
  "notification.sms",
  {
    retryLimit: 5,
    retryDelay: 30,
    retryBackoff: true,
    deadLetter: "notification.sms.failed",
  }
);

await boss.work(
  "notification.sms",
  async ([job]) => {
    await notificationService.sendSms(
      job.data
    );
  }
);
```

This gives you persistent background execution, retries and dead-letter handling without writing your own queue engine.

**Important:** This example demonstrates the queue configuration, not a complete production SMS delivery implementation. Production code must also handle provider-specific idempotency, ambiguous responses, validation errors and duplicate execution.

## 8.3 Scheduled jobs

For example:

```typescript
await boss.send(
  "approval.reminder",
  {
    approvalRequestId: "apr-123",
    expectedRevision: 2,
    reminderSequence: 1,
  },
  {
    startAfter: reminderDate,
  }
);
```

When the worker executes the reminder, it must reload the approval request from PostgreSQL.

```typescript
await boss.work(
  "approval.reminder",
  async ([job]) => {
    const request =
      await approvalRepository.findById(
        job.data.approvalRequestId
      );

    if (!request) return;

    if (request.status !== "pending") return;

    if (
      request.revision !==
      job.data.expectedRevision
    ) return;

    if (request.expiresAt <= new Date()) return;

    await reminderService.sendIfEligible(
      request,
      job.data.reminderSequence
    );
  }
);
```

A final atomic eligibility check and deduplication reservation should be implemented in `sendIfEligible`.

There is no requirement to maintain an entire running Temporal workflow merely to send this reminder.

## 8.4 Recurring schedules

Examples:

```typescript
// Weekly commercial summary
await boss.schedule(
  "report.weekly.generate",
  "0 8 * * MON",
  {},
  {
    tz: "Australia/Sydney",
  }
);

// Reconciliation every five minutes
await boss.schedule(
  "operations.reconcile",
  "*/5 * * * *"
);
```

pg-boss supports recurring schedules with timezone configuration.


Do not create an independent cron process for every variation or customer if a shared scheduled worker can process indexed due records efficiently.

# 9. Why transactional job creation is particularly important

This is one of the strongest reasons to choose pg-boss over a separate orchestration system for the MVP.

Consider what happens when a supervisor signs a variation.

```mermaid
sequenceDiagram
    participant API as Hono API
    participant DB as PostgreSQL
    participant Q as External Queue

    API->>DB: Save approval
    DB-->>API: Committed
    Note over API: Application crashes
    API--xQ: Notification job never created
```

### Unsafe implementation

External QueuePostgreSQLHono APIExternal QueuePostgreSQLHono APIApplication crashesSave approvalCommittedNotification job never created

The approval exists, but the PDF generation and notification may never occur.

### Recommended implementation

Background WorkerPostgreSQLHono APIBackground WorkerPostgreSQLHono APIBegin transactionSave immutable approvalInsert audit eventInsert notification and PDF jobsCommit transactionSuccessReturn approval confirmationRetrieve committed jobsGenerate PDF and send notifications

```mermaid
sequenceDiagram
    participant API as Hono API
    participant DB as PostgreSQL
    participant W as Background Worker

    API->>DB: Begin transaction
    API->>DB: Save immutable approval
    API->>DB: Insert audit event
    API->>DB: Insert notification and PDF jobs
    API->>DB: Commit transaction
    DB-->>API: Success
    API-->>API: Return approval confirmation
    W->>DB: Retrieve committed jobs
    W->>W: Generate PDF and send notifications
```

Since pg-boss supports enqueuing jobs inside an existing PostgreSQL transaction, you can ensure that the approval and its associated jobs are committed together.

If the transaction rolls back, the jobs are rolled back too.

## 9.1 Do you still need a transactional outbox?

It depends.

| Situation                                                       | Outbox required?                         |
| --------------------------------------------------------------- | ---------------------------------------- |
| Domain update and pg-boss enqueue in one PostgreSQL transaction | Separate outbox not necessarily required |
| PostgreSQL update followed by Redis BullMQ enqueue              | Recommended                              |
| PostgreSQL update followed by Temporal Workflow start           | Recommended                              |
| PostgreSQL update followed by Temporal Signal                   | Recommended                              |
| Publishing domain events to multiple external systems           | Recommended                              |

For SubbieSync, I would use atomic pg-boss job creation for internal asynchronous tasks.

When introducing more complex integrations or Temporal later, add a transactional outbox for reliably communicating committed business events to other systems.

# 10. Approval lifecycle: an implementation comparison

Consider this initial requirement:

- Send approval request.
- Wait for the supervisor's response.
- Send a reminder after 24 hours if necessary.
- Expire the link after seven days.
- Generate a signed PDF when a response is submitted.
- Notify the subcontractor.

## Option A — PostgreSQL + pg-boss

```mermaid
flowchart TD
    A[Create approval request] --> B[(Save request and expiry)]
    B --> C[Queue initial SMS or email]
    B --> D[Schedule reminder]

    C --> E[Recipient opens review link]
    E --> F[Submit decision]
    F --> G[Save immutable decision]
    G --> H[Queue PDF generation]
    G --> I[Queue notification]

    D --> J[Reload latest request state]
    J --> K{Still pending and valid?}
    K -->|Yes| L[Send reminder]
    K -->|No| M[Skip reminder]
```

Advantages:

- Clear and straightforward.
- Approval state is authoritative in PostgreSQL.
- No need for a separate workflow engine.
- Easy to query and report.
- Expired links can be rejected directly by the API.

## Option B — Temporal

```mermaid
flowchart TD
    A[Start approval workflow] --> B[Send approval request activity]
    B --> C[Wait for decision signal or timer]
    C -->|Timer| D[Send reminder activity]
    D --> E[Wait for decision or expiration]
    C -->|Decision signal| F[Process decision]
    E -->|Decision signal| F
    E -->|Expired| G[Complete expired workflow]
    F --> H[Generate PDF activity]
    H --> I[Send notification activity]
    I --> J[Complete workflow]
```

Advantages:

- More natural expression of the waiting process.
- Durable orchestration.
- Explicit handling of external decisions.
- Rich execution history.
- Easier to extend when more complex escalation and approval steps are introduced.

### Illustrative Temporal workflow

```typescript
import {
  condition,
  defineSignal,
  proxyActivities,
  setHandler,
} from "@temporalio/workflow";

import type * as activities from "./activities";

const {
  sendInitialRequest,
  sendReminderIfPending,
  finaliseApprovalIfDecided,
  expireApprovalIfPending,
} = proxyActivities<typeof activities>({
  startToCloseTimeout: "30 seconds",
  retry: {
    initialInterval: "10 seconds",
    maximumInterval: "10 minutes",
    maximumAttempts: 5,
  },
});

export const approvalChanged =
  defineSignal("approvalChanged");

export async function approvalWorkflow(
  requestId: string
) {
  let changed = false;

  setHandler(approvalChanged, () => {
    changed = true;
  });

  await sendInitialRequest(requestId);

  const responded = await condition(
    () => changed,
    "24 hours"
  );

  if (!responded) {
    await sendReminderIfPending(requestId);

    await condition(
      () => changed,
      "6 days"
    );
  }

  const completed =
    await finaliseApprovalIfDecided(requestId);

  if (!completed) {
    await expireApprovalIfPending(requestId);
  }
}
```

This demonstrates why Temporal is attractive. The orchestration reads almost like a business process.

For production, I would calculate timers using the actual persisted expiration timestamp rather than relative intervals, handle revocation and revision changes explicitly, and ensure signals are eventually delivered from committed database events.

The approval itself would already have been committed to PostgreSQL by the authenticated approval submission flow.

### My verdict

For one reminder and a straightforward response, **Option A is sufficient**.

When the process has multiple approvers, escalations, amendment loops, conditional deadlines and external dependencies, **Option B becomes increasingly attractive**.

# 11. Reliability considerations that apply to both approaches

Temporal does not eliminate the need to design reliable external calls.

## 11.1 Exactly-once SMS sending

Consider this scenario:

1. SubbieSync sends an SMS through Mobile Message.
2. Mobile Message accepts the message.
3. The worker crashes before saving the provider's response.
4. The worker retries.
5. The same SMS is potentially sent again.

Both pg-boss and Temporal can encounter this problem.

Temporal's durable execution does not guarantee exactly-once effects against arbitrary external APIs. Activities may be retried.

You should maintain a notification delivery ledger containing:

```plaintext
notification_id
business_id
approval_request_id
channel
recipient
notification_type
deduplication_key
provider
provider_message_id
status
attempt_count
next_attempt_at
last_error
created_at
accepted_at
delivered_at
```

Where supported, use the provider's idempotency mechanism.

If the provider does not offer reliable idempotency, reconcile ambiguous responses using message-history records or custom references before retrying. If the outcome cannot be determined, flag the message for review rather than repeatedly sending duplicates.

## 11.2 Suggested retry policies

| Operation           | Attempts | Initial delay | Strategy                                        |
| ------------------- | -------- | ------------- | ----------------------------------------------- |
| Transactional email | 5        | 30 seconds    | Exponential backoff                             |
| SMS                 | Up to 3  | 30 seconds    | Retry only when safe; reconcile ambiguous sends |
| PDF generation      | 5        | 10 seconds    | Deterministic artifact generation               |
| Voice transcription | 3        | 30 seconds    | Retry transient failures                        |
| AI drafting         | 3        | 20 seconds    | Validate structured output                      |
| Xero API            | 5        | 60 seconds    | Respect provider rate limits and idempotency    |
| Webhook processing  | 10       | 10 seconds    | Deduplicate events                              |
| Approval reminder   | Up to 3  | 60 seconds    | Revalidate eligibility and usefulness           |

Do not retry permanent errors such as:

- Invalid mobile number.
- Revoked approval request.
- Invalid recipient.
- Unsupported document format.
- Missing permissions.
- Invalid API credentials requiring operator intervention.

## 11.3 Important distinction: business state versus job state

| Business state    | Job execution state |
| ----------------- | ------------------- |
| Approval pending  | Queued              |
| Approval accepted | Running             |
| Approval declined | Retrying            |
| Approval revoked  | Failed              |
| Approval expired  | Completed           |

These states should remain separate.

For example, a variation may already be approved even though generating its PDF is temporarily failing.

The application should show:

> Variation approved. Evidence PDF is being generated.

It should not mark the variation unapproved because a background job failed.

# 12. Operational cost comparison

Temporal Cloud's pricing has become considerably more attractive.

According to its published December 2026 pricing, Temporal Cloud now offers pay-as-you-go access without a base monthly fee, starting at $50 per million billable actions, plus storage and applicable support charges. It also advertises a $5 monthly usage credit.

## 12.1 Infrastructure comparison

| Cost component           | pg-boss                | BullMQ                       | Temporal Cloud                         |
| ------------------------ | ---------------------- | ---------------------------- | -------------------------------------- |
| PostgreSQL               | Existing               | Existing                     | Existing                               |
| Additional Redis         | Not required           | Normally required            | Not required specifically for Temporal |
| Background workers       | Required               | Required                     | Required                               |
| Orchestration platform   | None                   | None for open-source library | Usage-based                            |
| Workflow history storage | Application/job tables | Application/queue storage    | Billed by Temporal                     |
| Operational complexity   | Low                    | Medium                       | Medium                                 |
| Vendor dependency        | Low                    | Low–medium                   | Medium                                 |

pg-boss is not completely free from an infrastructure perspective. It consumes database CPU, storage, connections and maintenance resources.

## 12.2 Illustrative Temporal action cost

The following calculator estimates **action charges only**.

Actual billable actions per workflow depend on workflow design, activity invocations, signals, heartbeats, retries, timers and other operations.

### Temporal Cloud cost estimator

Illustrative monthly costs in USD using published starting rates.

Number of customer businesses

Workflows started per business/month

**30**

Assumed billable actions per workflow

**20**

Average active history storage (GB)

Average retained history storage (GB)

Monthly workflows

## 3,000

Billable actions

## 60,000

Action charges

## US$3.00

Illustrative storage charges

## US$3.83

Estimated usage charges before credits

# US$6.83 / month

Excludes support charges, worker hosting, applicable taxes, other features and volume discounts. Storage assumptions are editable, not measured forecasts.

For your first five customers, Temporal Cloud's direct financial cost could be negligible.

**Cost is therefore not my main reason for deferring Temporal. Architectural complexity is.**

# 13. Development and maintenance complexity

Indicative additional engineering effort for an initial production-quality background execution architecture:

| Work                                       | pg-boss        | BullMQ          | Temporal Cloud |
| ------------------------------------------ | -------------- | --------------- | -------------- |
| Initial setup                              | 0.5–1 day      | 1–2 days        | 1–3 days       |
| Transactional enqueue or event dispatch    | 1–2 days       | 2–4 days        | 2–4 days       |
| Common worker and retry standards          | 1–2 days       | 1–2 days        | 2–3 days       |
| Scheduling and reminder patterns           | 1–2 days       | 1–2 days        | 1–2 days       |
| Monitoring and operational tools           | 1–2 days       | 1–3 days        | 1–2 days       |
| Deployment and recovery testing            | 1–2 days       | 1–3 days        | 2–4 days       |
| Workflow model and replay/versioning tests | Not applicable | Not applicable  | 2–4 days       |
| Team training                              | 0.5–1 day      | 0.5–1 day       | 1–3 days       |
| **Total**                                  | **6–12 days**  | **8.5–17 days** | **12–25 days** |

These are my planning estimates in engineering person-days, not vendor benchmarks. They exclude implementation of the underlying commercial business logic.

Because you already have experience with Temporal, your actual adoption effort may be substantially lower.

However, consider whether all six developers can comfortably:

- Understand deterministic workflow execution.
- Debug replay problems.
- Safely modify running workflows.
- Implement idempotent activities.
- Manage activity timeout policies.
- Handle signal delivery failures.
- Understand workflow history and retention.
- Diagnose failed executions.

An architecture should be maintainable by the team, not just its original architect.

# 14. What I would build now to make Temporal adoption easy later

The important principle is to keep your domain logic independent of your background execution infrastructure.

## 14.1 Repository structure

```plaintext
src/
├── modules/
│   ├── variations/
│   ├── approvals/
│   ├── claims/
│   ├── evidence/
│   ├── contracts/
│   └── notifications/
│
├── application/
│   ├── commands/
│   ├── queries/
│   ├── events/
│   └── services/
│
├── automation/
│   ├── job-handlers/
│   │   ├── send-email.job.ts
│   │   ├── send-sms.job.ts
│   │   ├── generate-pdf.job.ts
│   │   ├── approval-reminder.job.ts
│   │   ├── notice-reminder.job.ts
│   │   └── reconcile-claims.job.ts
│   │
│   ├── schedules/
│   │   ├── commercial-summary.ts
│   │   ├── deadline-reconciliation.ts
│   │   └── integration-reconciliation.ts
│   │
│   └── queue/
│       ├── queue.interface.ts
│       └── pg-boss.adapter.ts
│
├── infrastructure/
│   ├── database/
│   ├── storage/
│   ├── messaging/
│   ├── integrations/
│   └── monitoring/
│
└── worker/
    └── main.ts
```

When you introduce Temporal, add:

```plaintext
src/
└── automation/
    └── temporal/
        ├── client.ts
        ├── worker.ts
        ├── workflows/
        │   ├── variation-approval.workflow.ts
        │   ├── progress-claim.workflow.ts
        │   └── payment-reconciliation.workflow.ts
        └── activities/
            ├── notification.activities.ts
            ├── evidence.activities.ts
            ├── approval.activities.ts
            └── accounting.activities.ts
```

## 14.2 Avoid coupling domain services to the queue

Bad approach:

```typescript
class VariationService {
  async approve() {
    // Business logic mixed directly
    // with pg-boss-specific operations.
  }
}
```

Better approach:

```typescript
interface BackgroundJobScheduler {
  enqueue(
    jobType: string,
    payload: unknown,
    options?: JobOptions
  ): Promise<string>;

  schedule(
    jobType: string,
    payload: unknown,
    executeAt: Date
  ): Promise<string>;
}
```

In production, make the transactional context explicit and use typed job payloads rather than `unknown`.

Also, do not attempt to build a generic abstraction that makes pg-boss and Temporal completely interchangeable. A job queue and a durable workflow engine have meaningfully different semantics.

Abstract simple background jobs, reusable activities and domain events. Keep orchestration-specific functionality separate.

## 14.3 Domain events

Define durable business events independently of Temporal.

```plaintext
variation.created
variation.revision_issued
variation.withdrawn

approval.requested
approval.acknowledged
approval.accepted
approval.partially_accepted
approval.declined
approval.revoked

notice.prepared
notice.sent
notice.service_recorded

claim.prepared
claim.issued
claim.response_recorded
claim.partially_paid
claim.paid

invoice.created
invoice.updated
payment.recorded
```

These events will be useful whether you use pg-boss, Temporal or another future integration platform.

# 15. Recommended data architecture

Even after Temporal is introduced, **PostgreSQL should remain the authoritative source of SubbieSync's commercial business records.**

AutomationAuthoritative_Business_Datapg-bossTemporal Cloud - FuturePostgreSQLEvidence Object StorageHono APIWorkflow ActivitiesJob HandlersShared Application ServicesTransactional event dispatcher

## Data ownership

| Data                         | Storage                 |
| ---------------------------- | ----------------------- |
| Variation scope              | PostgreSQL              |
| Pricing information          | PostgreSQL              |
| Signed approval records      | PostgreSQL              |
| Contractual obligations      | PostgreSQL              |
| Financial claim records      | PostgreSQL              |
| Business audit events        | PostgreSQL              |
| Original photographs/audio   | Object storage          |
| Generated PDF records        | Object storage          |
| Background job state         | pg-boss                 |
| Long-running execution state | Temporal, if introduced |
| Temporary cached data        | Redis                   |

### Never use Temporal as your only business audit trail

Temporal's execution history is helpful for diagnosing workflow execution, but it is not a replacement for SubbieSync's evidence and commercial audit records.

Avoid passing the following into workflow payloads unless strictly necessary:

- Photos.
- PDF contents.
- Raw contract documents.
- Approval tokens.
- Personal contact details.
- Full voice transcripts.
- Sensitive pricing information.

Pass identifiers instead.

```typescript
{
  businessId: "business-123",
  projectId: "project-456",
  approvalRequestId: "approval-789",
  revisionId: "revision-002"
}
```

This reduces workflow-history storage, privacy exposure and coupling to the orchestration engine.

# 16. Admin dashboard and operational monitoring

Implement an initial **Automation & Job Operations** area regardless of whether Temporal is introduced.

## Automation operations

Illustrative dashboard

Jobs waiting

# 24

Jobs processing

# 6

Completed today

# 1,284

Failed jobs requiring review

# 3

**Queue health**

**SMS delivery**

12 queued

Healthy

**Email delivery**

5 queued

Healthy

**PDF generation**

4 queued

Healthy

**AI drafting**

3 queued

Delayed

**Accounting sync**

3 failed

Action required

Example operational data, not actual SubbieSync metrics.

Track:

- Queue depth.
- Oldest waiting job.
- Schedule execution delay.
- Failed jobs.
- Retry counts.
- Dead-letter queue size.
- Worker health.
- Provider error rates.
- SMS and email delivery rates.
- Jobs with ambiguous external outcomes.
- Processing duration.
- Per-tenant resource consumption.

For business-critical reminders, monitor whether overdue tasks remain unprocessed, not merely whether your scheduler process is running.

# 17. When should you introduce Temporal?

I would establish explicit architectural triggers rather than introducing it simply because customer numbers increase.

| Trigger                                                                          | Decision                                            |
| -------------------------------------------------------------------------------- | --------------------------------------------------- |
| More notifications and background jobs                                           | Scale existing workers                              |
| Higher PostgreSQL queue load                                                     | Tune database or consider a dedicated queue backend |
| More customers                                                                   | Does not automatically justify Temporal             |
| Single-stage approvals with one reminder                                         | Continue with pg-boss                               |
| Several independent cron schedules                                               | Continue with pg-boss                               |
| Multiple approval stages with conditional escalation                             | Evaluate Temporal                                   |
| Workflows frequently pause for external human decisions                          | Strong Temporal candidate                           |
| Cross-system orchestration with partial failure recovery                         | Strong Temporal candidate                           |
| Complex payment claim lifecycle                                                  | Strong Temporal candidate                           |
| Developers build a custom workflow engine on top of queue jobs                   | Introduce Temporal                                  |
| Operations team struggles to diagnose multi-stage process failures               | Evaluate Temporal                                   |
| Significant custom code for workflow cancellation, state management and recovery | Introduce Temporal                                  |

The strongest signal is when you start building your own equivalent of Temporal.

If the team begins creating generic workflow execution tables, transition engines, signal handlers, durable checkpoints, nested workflow definitions and compensation frameworks, stop and reconsider whether Temporal would solve that problem more sustainably.

# 18. Recommended long-term hybrid architecture

You do not necessarily need to replace pg-boss entirely when you adopt Temporal.

Use each technology for what it does best.

SubbieSync Hono APIPostgreSQLBackground AutomationSimple Independent JobsComplex Business Processespg-boss WorkersTemporal WorkflowsEmail and SMSMedia ProcessingPDF GenerationScheduled ReportsMulti-stage ApprovalLifecycleProgress Claim LifecyclePayment ReconciliationDispute ManagementShared Application Services

| pg-boss responsibilities  | Temporal responsibilities                 |
| ------------------------- | ----------------------------------------- |
| Independent notifications | Multi-stage commercial approvals          |
| Media processing          | Long-running progress claim orchestration |
| PDF generation            | Cross-system accounting workflows         |
| Recurring reports         | Human-in-the-loop commercial processes    |
| Maintenance tasks         | Complex dispute lifecycle                 |
| Simple retries            | Stateful escalation and compensation      |

The same operation should have one execution owner. Avoid creating a Temporal Activity that enqueues a pg-boss job and immediately considers the operation successful when the actual work has not completed.

# 19. Final technology roadmap

| Technology          | MVP      | Phase 2             | Phase 3            |
| ------------------- | -------- | ------------------- | ------------------ |
| React Native + Expo | Yes      | Yes                 | Yes                |
| SvelteKit           | Yes      | Yes                 | Yes                |
| Hono                | Yes      | Yes                 | Yes                |
| PostgreSQL          | Yes      | Yes                 | Yes                |
| pg-boss             | Yes      | Yes                 | Yes or consolidate |
| Redis               | Optional | As justified        | As justified       |
| Temporal Cloud      | No       | Evaluate            | Selective adoption |
| Kafka               | No       | No unless justified | Evaluate           |
| Object storage      | Yes      | Yes                 | Yes                |
| Sender.net          | Yes      | Yes                 | Yes                |
| Mobile Message      | Yes      | Yes                 | Yes                |
| Expo Push           | Yes      | Yes                 | Yes                |
| SSE                 | Yes      | Yes                 | Yes                |
| External LLM        | Optional | As justified        | As justified       |

# 20. My final verdict

If I were the principal architect of SubbieSync, I would make the following decisions:

1. **Use pg-boss for the MVP.**
2. Use PostgreSQL transactions to ensure commercial updates and associated jobs are committed atomically.
3. Keep business state independent of automation execution state.
4. Implement robust idempotency, retries, reconciliation and monitoring.
5. Keep domain services reusable as future Temporal Activities.
6. Avoid implementing a custom general-purpose workflow engine.
7. Adopt Temporal Cloud selectively when complex business-process orchestration warrants it.
8. Avoid self-hosting Temporal initially.

## Recommended adoption strategy

1. **MVP — pg-boss**

   Scheduling, retries, reminders, notifications, evidence processing and PDF generation.
2. **Phase 2 — Temporal proof of concept**

   Evaluate using a real multi-stage variation approval or progress claim lifecycle.
3. **Phase 3 — Selective Temporal adoption**

   Introduce durable orchestration for complex commercial processes where it demonstrably reduces application complexity.

**Temporal is an excellent technology, and its current Cloud pricing makes it accessible even for startups. I would not reject it on cost grounds.**

However, for SubbieSync's initial scope, pg-boss delivers most of the functionality you need with fewer architectural moving parts.

Save Temporal for the problems where it is exceptional: **durable, long-running, stateful business processes — rather than ordinary background jobs.**