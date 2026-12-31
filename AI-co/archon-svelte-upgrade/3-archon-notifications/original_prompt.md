I have a ClaudeCode framework named Archon with skills, agents, commands, rules, hooks, standards, patterns, scripts, templates, and workflows. The purpose of the framework is to use ClaudeCode to do full stack development in an automated and autonomous fashion.

My current tech stack consists of: SvelteKit, Hono, Postgres, Drizzle, Redis, stripe, React Native (for Android & iOS apps), github actions, Northflank, and Cloudflare Pages (now unified under Cloudflare Workers). I already hay skills, rules, patterns/standards, workflows, scripts, etc for these technologies, so no need to create skills, standards or instruction for these technologies, unless they are relevant for the new technology stack I'm adding (pg-boss and mobilemessage).

## pg-boss

In my Archon framework, I already have PostgreSQL. I would like to use pg-boss for scheduling, delayed execution, retries, dead-letter queues and background processing without introducing another infrastructure service.

The pg-boss architecture should be well-design so that Temporal can later be introduced selectively if the product's commercial workflows become more sophisticated.

## Resend API

I would also like to add Resend API to my Claude Framework to implement email functions in the generated apps. Resend API offers an official MCP server at `https://resend.com/mcp`), and skills at `https://resend.com/agent-skills`. But since a full MCP server consumes too many tokens and even the official CLI Skill seems too much, I would like you to build lightweight skills, standard, rules, workflows etc. Also add instructions to align it to the existing Archon framework


## MobileMessage API

I would also like to add Mobile Message SMS API to Archon, to implement SMS functions in the generated apps. The complete Mobile Message SMS API reference is at `https://mobilemessage.com.au/llms-full.txt`. I would like you to build lightweight skills, standard, rules, workflows etc. Also add instructions to align it to the existing Archon framework

## Implement Notification architecture/framework in Archon
Do a Critical Review "Notification architecture Recommended by ChatGPT" below, and based on the information you have from Resend API and MobileMessage API, and my other technology stack, I want you to come up with the best Notification architecture for my existing stack. Add instructions, along with any skills, rules, patterns, standards, workflows, scripts, etc to define the necessary Notification architecture for the apps created by my framework. This would include the different types of notifications generally used in web and mobile apps  (for example, Email, SMS, Push notification, In-app notification, configurable reminder, etc). Also include any rules, standards, recommendations, etc regarding usage, cost optimisation, etc.

I would also like my framework to learn about the optimal usage of Resend API, Mobile Message, and Twilio.

**Notification architecture Recommended by ChatGPT**:

Given your preferred technology stack, I would introduce a provider-independent notification module within your Hono backend.

```mermaid
flowchart TD
    A[React Native / SvelteKit] --> B[Hono API]
    B --> C[(PostgreSQL)]
    C --> D[Transactional Outbox]
    D --> E[Notification Worker]

    E --> F[Email Provider Adapter]
    E --> G[SMS Provider Adapter]
    E --> H[Push Provider Adapter]

    F --> I[Resend]
    G --> J[Mobile Message]
    G -. Future alternative .-> K[ClickSend / Twilio]
    H --> L[Expo Push]

    I --> M[Delivery Webhooks]
    J --> M
    M --> B
```

This avoids vendor lock-in and allows you to change providers without modifying your variation and approval workflows.

### Suggested TypeScript interface

```typescript
interface SmsRequest {
  to: string;
  body: string;
  senderId: string;
  referenceId: string;
}

interface SmsResult {
  providerMessageId: string;
  status: "queued" | "accepted" | "failed";
  segments?: number;
  costCents?: number;
}

interface SmsProvider {
  send(request: SmsRequest): Promise<SmsResult>;

  getDeliveryStatus(
    providerMessageId: string
  ): Promise<string>;
}
```

Implement only the Mobile Message adapter initially.

```plaintext
src/modules/notifications/
├── notification.service.ts
├── notification.worker.ts
├── notification.repository.ts
├── providers/
│   ├── sms/
│   │   ├── sms-provider.interface.ts
│   │   └── mobile-message.provider.ts
│   ├── email/
│   │   └── sender.provider.ts
│   └── push/
│       └── expo.provider.ts
├── templates/
│   ├── variation-approval.ts
│   ├── approval-reminder.ts
│   └── approval-completed.ts
└── webhooks/
    └── mobile-message.webhook.ts
```

Mobile Message provides single-message sending, message history, sender registration, custom references and delivery status webhooks.


### SMS usage and cost optimisation

I would not send an SMS for every application notification.

| Event                                      | Preferred channel             |
| ------------------------------------------ | ----------------------------- |
| External variation acknowledgement request | SMS or email                  |
| Commercial approval request                | SMS or email                  |
| Unanswered external request                | One configurable SMS reminder |
| Variation approved                         | Push notification             |
| Variation declined                         | Push notification and email   |
| Upcoming notice reminder                   | Push notification and email   |
| Weekly commercial summary                  | Email                         |
| Missing evidence                           | In-app notification           |
| Monthly variation report                   | Email                         |
| Marketing campaign                         | Resend                    |

### Additional recommendations

- Keep SMS messages within one GSM-7 segment (normally 160 characters).
- Avoid emojis and unnecessary Unicode characters that can increase segment counts.
- Use your own recognisable HTTPS signing domain instead of public URL shorteners.
- Disable third-party click tracking for sensitive signing links.
- Set per-business sending limits to prevent abuse.
- Record provider message IDs and delivery status.
- Do not blindly retry uncertain sends, as this may create duplicate messages.
- Remember that SMS delivery does not establish valid contractual service or commercial approval.
- Provide an email fallback when SMS delivery fails.

### My final recommended communication stack

| Requirement                    | Platform                                                                       |
| ------------------------------ | ------------------------------------------------------------------------------ |
| Marketing email                | [Resend](https://resend.com/)                   |
| Transactional email            | [Resend API](https://resend.com) |
| Transactional SMS              | [Mobile Message](https://mobilemessage.com.au/)         |
| Future international SMS       | [Twilio](https://www.twilio.com/)                       |
| Mobile push notifications      | Expo Push Notifications                                                        |
| In-app real-time notifications | Hono + SSE                                                                     |
| Durable notification jobs      | PostgreSQL transactional outbox                                                |
| Background processing          | Node.js worker + Redis if required                                             |

**My recommendation is to start with Sender.net + Mobile Message + Expo Push Notifications.** This combination should keep your initial expenses low, while a provider-independent architecture will allow you to expand internationally without substantial rework.

## TASK
Create a prompt that would instruct my ClaudeCode to update my Archon framework to add the above technologies. I'll run the prompt that you generate in Opus 5.5, but WebSearch tools is not available in my ClaudeCode. So I want you to add skills, agents, commands, rules, hooks, standards, patterns, scripts, templates, workflows, etc with proper guardrails that would prevent Claude from using legacy or less secure code, and follow standards and industry best practices to generate the highest quality code.

Since you don't know about my existing Archon framework, but the ClaudeCode will have access and knowledge of it, add instructions for Claude to make sure the files are modified if needed to ensure that the newly added files are aligned to the existing framework.

Also instructs on security protocols, guardrails, rules, standards, skills, etc if needed.

## IMPORTANT

- The above are just random ideas. I'm expecting you to act like a Claude expert and Principle Engineer, and come up with the best ideas and instructions. If I have might have missed anything, add it to the prompt.
- I'll be using Opus 5.5, but WebSearch tools is not available in my ClaudeCode, so do generate files or the content which might require WebSearch to ensure latest data is used for implementation.
- Generate a zip file with the prompt and any files you create.
