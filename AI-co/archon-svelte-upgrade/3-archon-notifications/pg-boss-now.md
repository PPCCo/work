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
