## Domain overview for developers

Commercial cleaning is typically a recurring B2B service. A contractor agrees to a scope with a building owner or facility manager: areas, tasks, frequency, service windows, exclusions, and standards. A site is a contracted building or separately managed service location; a zone is a room, floor or defined area. A cleaning visit is the team's period of work; a scheduled obligation is a task/checklist due for a zone in a window. A checklist is what the cleaner declares they have done. An inspection is a different activity, where a supervisor observes and scores against agreed criteria. A complaint or issue may be raised by staff or the client; a corrective action is the assigned response with deadline and verification. An SLA is a contractual service-level agreement, not a generic software score.

Example: A contractor services 20 office buildings. Kitchen tasks are due each weekday; high dusting is weekly; an inaccessible meeting room is an exception. A cleaner scans a QR, identifies themselves using a short session, checks the current tasks, marks an inaccessible area, and submits. It appears as an exception, not completed. A supervisor sees it, arranges next-shift access, verifies resolution, and releases a weekly report. The client sees agreed performance and exceptions, not cleaner personal details. The contractor invoices using its existing accounting software.

Do not confuse expected tasks, submitted tasks, observed passed inspections and completed corrective actions. Do not infer payroll hours from QR timestamps. A tender pack describes how QA will be delivered and includes genuine historical outcomes only if authorised. No regulatory certification is implied.

```mermaid
flowchart LR
  A[Contract and scope] --> B[Site and zones]
  B --> C[Versioned recurring obligations]
  C --> D[Cleaner QR submission]
  D --> E[Supervisor exceptions queue]
  E --> F[Corrective action and recheck]
  D --> G[Report snapshot]
  F --> G
  G --> H[Client review and renewal discussion]
```
