I have a ClaudeCode framework named Archon with skills, agents, commands, rules, hooks, standards, patterns, scripts, templates, and workflows. The purpose of the framework is to use ClaudeCode to do full stack development in an automated and autonomous fashion.

My current tech stack consists of: SvelteKit, Hono, Postgres, Drizzle, Redis, stripe, pg-boss, Resend for emails, MobileMessage (for SMS in AU), Twilio (for Int'l SMS), React Native (for Android & iOS apps), github actions, Northflank, and Cloudflare Pages (now unified under Cloudflare Workers). I already hay skills, rules, patterns/standards, workflows, scripts, etc for these technologies, so no need to create skills, standards or instruction for these technologies, unless they are relevant for the new technology stack I'm adding (pg-boss and mobilemessage).

## Xero Accounting

In my Archon framework, I need to add integration with Xero Accounting, to build apps that integrate well with Xero. Resend API offers an official MCP server at `https://api.xero.com/mcp/v1`), and skills at `https://raw.githubusercontent.com/XeroAPI/xero-prompt-library/refs/heads/main/javascript/SKILL.md`. But since a full MCP server consumes too many tokens and even the official CLI Skill seems too much, I would like you to build lightweight skills, standard, rules, workflows etc. Also add instructions for Claude to align it to the existing Archon framework

## TASK
Create a prompt that would instruct my ClaudeCode to update my Archon framework to add Xero Accounting. I'll run the prompt that you generate in Opus 5.5, but WebSearch tools is not available in my ClaudeCode. So I want you to add skills, agents, commands, rules, hooks, standards, patterns, scripts, templates, workflows, etc with proper guardrails that would prevent Claude from using legacy or less secure code, and follow standards and industry best practices to generate the highest quality code.

Since you don't know about my existing Archon framework, but the ClaudeCode will have access and knowledge of it, add instructions for Claude to make sure the files are modified if needed to ensure that the newly added files are aligned to the existing framework.

Also instructs on security protocols, guardrails, rules, standards, skills, etc if needed.

## IMPORTANT

- The above are just random ideas. I'm expecting you to act like a Claude expert and Principle Engineer, and come up with the best ideas and instructions. If I have might have missed anything, add it to the prompt.
- I'll be using Opus 5.5, but WebSearch tools is not available in my ClaudeCode, so do generate files or the content which might require WebSearch to ensure latest data is used for implementation.
- Generate a zip file with the prompt and any files you create.
