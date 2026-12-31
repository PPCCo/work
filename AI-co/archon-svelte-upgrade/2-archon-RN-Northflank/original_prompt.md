I have a custom ClaudeCode framework named Archon with skills, agents, commands, rules, hooks, standards, patterns, scripts, templates, and workflows. The purpose of the framework is to use ClaudeCode to do full stack development in an automated and autonomous fashion.

Archon already has skills and standards for the following technologies, so no need to create skills and standards for those technologies, and no need to add instruction for these technologies, unless they are relevant or need to be updated for the new technology stack I'm adding (Flutter and Northflank):

The technologies we are comfortable include:

- Flutter (Android and iOS)
- SvelteKit (SSR/SPA)
- Hono on Railway (REST/SSE endpoints)
- Cloudflare (WAF, DNS, Edge Caching/Rate Limiting)
- Github Actions, Postgres and Redis
- External LLM/Embedding providers if needed

I would like to replace Flutter with ReactNative for Android and iOS apps, and for hosting, replace Railway with Northflank. I would like Railway and Flutter to archived (Archon's existing archive skill).

I want you to act as a ClaudeCode Framework expert and write a prompt that would instruct my ClaudeCode to update my framework to replace Flutter with ReactNative and Railway with Northflank. No need to create extra files since Archon understands my existing Claude framework better, but do add instructions to create any relevant rules, standards, skills, templates, etc with proper guardrails that would prevent Claude from using legacy or less secure code, and follow standards and industry best practices to generate the highest quality code. I'll be using Opus 5.5, but WebSearch tools is not available in my ClaudeCode, so do generate files or the content which might require WebSearch to ensure latest data is used for implementation. The prompt should also instruct Claude to generate good automated tests (Unit tests, Integration tests, API tests, e2e tests, etc). I also want to use the framework to have good guardrails and testing.

Also instructs on security protocols, guardrails, rules, standards, skills, etc specific to ReactNative and Northflank.

## Northflank Skills

- Northflank offers an official MCP server at `https://mcp.northflank.com/mcp`, allowing coding agents to deploy applications, manage databases and jobs, and inspect cloud resources directly.
- It also CLI Skill (`https://github.com/northflank/skills/tree/master/skills/northflank`). Running nf agent setup installs the Northflank agent skill/plugin and automatically configures the MCP connection.

But since a full MCP server consumes too many tokens and even the official CLI Skill seems too much, I would like you to build lightweight and focused custom CLI-backed skills for routine deployment and infrastructure workflows. Also add instructions to align it to the existing Archon framework

## IMPORTANT

- The prompt should also instruct my Claude to , wherever it sees an opportunity to improve the Archon framework by adding, refactoring or updating it, or if it sees any gaps or misalignments or flaws in my Archon, then it should feel free to enhance it.
- No need to generate the actual files, my ClaudeCode should be able to do that. What is important is to add in the prompt all the considerations (rules, standards, guardrails) that my ClaudeCode should take care of for each of the above technologies.
- I'll be using Opus 5.5, but WebSearch tools is not available in my ClaudeCode, so do generate files or the content which might require WebSearch to ensure latest data is used for implementation.
- Expected response to this prompt should be a zip file with the prompt and any files you create.