I have a ClaudeCode framework with skills, agents, commands, rules, hooks, standards, patterns, scripts, templates, and workflows. The purpose of the framework is to use ClaudeCode to do full stack development in an automated and autonomous fashion.

In my framework, I want to set Svelte, Superforms, etc for frontend web app development, flutter for mobile development, Redis for caching, and Supabase, NestJS, Prisma for the backend, tools like zod and orval for schemas and validation, vitest and Playwright for testing, github Actions for CI/CD, and deployment on vercel. I also want the ability to implement AI Agents within apps both using custom RAG, as well as using SDKs (Anthropic, OpenAI, Gemini, Kimi). For the RAG and AI SDKs, you can decide whether it would be better to use Python or Typescript. I also want the framework to have the ability to do audit and implement SEO, Accessibility, and implement Stripe for payments.

I want you to write a prompt that would instruct my ClaudeCode to update my framework to add the above technologies. No need to create the files, but do add instructions to create any relevant rules, standards, skills, templates, etc with proper guardrails that would prevent Claude from using legacy or less secure code, and follow standards and industry best practices to generate the highest quality code. The prompt should also instruct Claude to generate good automated tests (Unit tests, Integration tests, API tests, e2e tests, etc). I also want to use the framework to have ability to create mobile apps with , all with goo guardrails and testing.

Also instruct on the best strategy on development paradigms, for example, I think there should be a shared JSON containing messages (for example `messages-enAU.json`) and for data validation, Prisma-first approach where data shapes/constraints/etc are defined in Prisma models and a script would generate the openAPI spec schema, frontend validation, Typescript types, etc. Suggest other development paradigms and strategies that could be implemented at framework level that Claude follows to implement the app code.

Also instructs on security protocols, guardrails, rules, standards, skills, etc for Svelte, Supabase, NestJS, Prisma, zod, etc. For example, Claude often mixes legacy Svelte 3/4 syntax (export let, $:) with Svelte 5 Runes ($state, $props) and Claude frequently uses $effect to sync state instead of $derived, hurting performance. So proper guardrails can prevent these kind of inconsistencies and legacy code. 

For example, some of the guardrails that can make Svelte work better:
- A short rules file: Svelte 5 runes only, no export let, no $:, no stores unless shared across components, derive with $derived, use $effect only for side effects (DOM, network, subscriptions)
- Run svelte-check and ESLint after every change so Claude self-corrects
- Add a Svelte auditor/autofixer that would audit and fix any Svelte related shortcomings and any idiom drifts
- Put 2-3 canonical example components in the repo for Claude to imitate

Svelte also has fewer third-party libraries, though SvelteKit includes routing, forms, and SSR out of the box. So also suggest the best libraries to use (if SvelteKit doesn't natively provide the best tooling) for example, for UI building, rich editors, data grids, auth and payment SDKs, etc.

The Svelte team ships tooling aimed at AI use (an MCP server and docs for LLMs, as of my last knowledge), which helps against the Svelte 4 syntax problem. So framework should use it where needed, but use it sparingly where possible since MCP use can also increase token usage. Maybe even a hook that would recommend user to install or activate Svelte MCP if not already enabled.

Similarly, 

## IMPORTANT

- The above are just random ideas. I'm expecting you to act like a Claude expert and Principle Engineer, and come up with the best ideas and instructions. Let me know anything I might have missed, and add to the prompt.
- The prompt should also instruct my Claude to use "Code Mode" for this enhancement, and for the development of the apps with these technologies.
- No need to generate the actual files, my ClaudeCode should be able to do that. What is important is to add in the prompt all the considerations (rules, standards, guardrails) that my ClaudeCode should take care of for each of the above technologies.
- I'll be using Opus 5.5, but WebSearch tools is not available in my ClaudeCode, so do generate files or the content which might require WebSearch to ensure latest data is used for implementation. If you do generate some files, then generate a zip file with the prompt and any files you create.

---

- generate a zip file with the prompt and any files that I can give to my ClaudeCode to implement
I also want the ability to select the tooling per project
