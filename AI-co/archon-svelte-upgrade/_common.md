# CONTEXT

## An important note
The ideas I've proposed below are very limited, just to give you an idea of the high level vision and the products we're trying to build. I need your help in building and developing that vision into complete requirements, with detailed features, use cases, along with justification/evidence/validation and clear boundaries of what is in-scope and out-of-scope for different stages, MVP being the first stage.

I want to start small but scale up later to handle up to millions of users while keeping costs reasonable and user experience great. I have a rough idea of some of the services and features I want to offer, but in addition to those I've mentioned below, I would like you to:

- Act as a Product Researcher and do research on the domain/industry, to find out what features the businesses and customers demand, what are the frustrations and pain points with existing product, and to build the MVP with evidence backed requirements that not just builds random features but solves real problems, challenges, and pain points. In addition to MVP requirements, also generate a future roadmap, with more advanced features as well as the ones that are nice to have. Define the user problems, Segment prioritisation, success metrics, and use cases and edge-case flows. If needed, create Discovery interview questions for different personas.
- Act as a Product Manager and perform Product & Problem Discovery (and Validation), and define Business Case, User personas, Product Features (Phase 1, 2, ...), etc
- Act as a Product Designer and think in terms of UX & flow, Information Architecture, Use cases, Prospective Affiliates, Data Collection and Transformation Strategy, and so on

During the discovery, I would like you to evaluate the pros and cons, identify the caveats, and also come up with many more ideas and features, and a business model that would be efficient, effective and sustainable. I also want you to do analysis and research on feasibility and risks, and propose recommended solutions to any problems and mitigation strategy for the risks.

User Experience and reporting are both extremely important. I also want you think about the Admin and User dashboards, reporting, alerts, notifications, etc that would provide valuable information to users without being too crowded or being obstructive. App flows, Screens designs and layouts are also part of a good User Experience.

I've given some random ideas below, with understanding that these are just some limited and rough ideas, and expecting you to not just come up with many more ideas and features, but also evaluate how the approaches I'm suggesting could be made better, or completely different, to basically go with the best possible approach in every idea.

## AuthN and AuthZ Requirements
Suggest AuthN and AuthZ Requirements, what roles should be there, for which roles MFA is mandatory, what permissions they would have, which roles and which actions need .

The security is very important, but Effective security should enable work, not block it. The goal should be to balance protection with usability:
- Match security to the actual risk: High-stakes actions (like changing account permissions) warrant strict verification, while routine daily tasks should remain fast and seamless.
- Use invisible or low-friction tools: Technologies like single sign-on (SSO), passkeys, and automated background monitoring protect users without interrupting their workflow.
- Design for human behavior: If a security policy slows someone down by several minutes every hour, the policy is flawed — not the user. Good security guides people toward the safe path by making it the easiest path.

## Website Prompt
Also suggest a prompt that I can give to an AI Agent to create the product website structure and content, specially Landing page structure and content for example:

1. Clear statement of the problem.
2. Description of the specific customer segment.
3. Illustration of the proposed workflow.
4. Exactly what the pilot includes.
5. Published pilot price.
6. Security and data handling approach.
7. Introduction to the founding team.
8. Book a demonstration.

## Technology Human Skills

Although our four-developer team can build on any technology, we are most comfortable with:

- ReactNative + Expo (Android and iOS)
- SvelteKit (SSR/SPA)
- Hono on Northflank (REST/SSE endpoints)
- Cloudflare (WAF, DNS, Edge Caching/Rate Limiting)
- Github Actions, Postgres and Redis
- External LLM/Embedding providers if needed

## Data Collection and Transformation Strategy

Think about whether we should build or use AI Agent to provide any useful and helpful features, or if we need a Data Collection and Transformation Strategy. If the answer is "No" to any question, and there is no need, say so plainly. And if the answer is "Yes" to any question, then consider to what extent do we need, do we need in MVP or not, etc.

Turning raw data into valuable, actionable intelligence requires a structured pipeline that moves from ingestion to validation, cleaning, and enrichment. For what we are trying to achieve, and building a reliable search/RAG system and business intelligent pipeline, we will need a comprehensive data collection and Transformation Strategy, including:

1. Data Collection (Ingestion) - Source Identification & Mapping, Extraction & Ingestion, Metadata Tagging, Raw Staging, etc
2. Data Screening (Triage & Validation) - Schema & Format Validation, Security, Privacy & Compliance Filtering, Spam, Bot & Noise Rejection, and Relevance Gatekeeping, applying rule-based heuristics or lightweight classifiers to drop data that falls outside your domain, date range, or language requirements.
3. Data Filtering & Cleaning (Refinement) - Deduplication, Normalization & Standardization, Handling Missing & Anomalous Values, Quality Scoring, assigning a programmatic trust or quality score based on completeness, source authority, and freshness, allowing downstream applications to filter out low-confidence records dynamically.
4. Transformation into Valuable Info (Enrichment & Structuring) - Entity Extraction & Enrichment, Classification & Tagging, Chunking & Indexing (For Search & AI), and Aggregation & Modeling

## Sales, Marketing, and a good economic model

This is a major area of concern for me, because I am not a Sales and Marketing person, and don't know how to market, how to approach the clients, what to offer, what not to say, how to bring new customers, the subscriptions and pricing models, payment system, sell pitch, what can I offer as incentives to those who join early, any affiliate or referral programs, etc. Therefore, I'd like in these areas. There should be at least some offers and some unique products features we can offer that would attract companies to join.

Also do some research on any organizations that I might partner with to get fast exposure to the prospect customers, for example, some industry leaders or a community or forum, etc.

### Outreach Strategy and first five paying customers
I would like to secure the first five paying customers to do the pilot as the next milestone.

Can you make a strategic plan that includes:

- A list of up 50 businesses/customers to reach out to, along with their emails, contact numbers, location, etc.
- What to offer them as an incentive to join in the pilot.
- Whether to call or email, the email content to send in first 3 emails,  etc
- Talking points - What to say about the pilot program, what to pitch, what to offer, etc
- Anything else that would increase the chances of acquiring the pilot

### Interactive ROI Calculator

Create a Dynamic HTML Page containing an Interactive ROI Calculator that would help me show the ROI from using the product, based on size of their business.

Create a zip of all the files so i can download.

Examples of Included features:
- Professional navy and amber design.
- Interactive sliders and editable numeric inputs.
- Real-time ROI calculations.
- Monthly and annual estimated value.
- Administration cost savings.
- Additional billing opportunity.
- Dynamic value breakdown chart.
- Subscription break-even calculation.
- Reset to defaults.
- Print / Save as PDF.
- Responsive desktop and mobile layouts.

### Product and Domain simplified overview for Developer

It's important to note that Developers are not familiar with the Product and the Domain, so add a section with a simplified overview for Developer so that they understand what they are trying to build.

## Response Format
The whole response should be in markdown, for any architectural diagrams or graphical representations, use mermaid.
