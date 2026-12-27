# Additional Learning Modules

---

## File 15: `13-agentic-workflows.md`

```markdown
# Module 13: Agentic Workflows - Patterns, Architecture & Design

## Learning Objectives
- Understand what makes a workflow "agentic"
- Master the core agentic design patterns
- Know when to use each pattern
- Understand how patterns connect to LangChain/LangGraph
- Build production-grade agentic pipelines

---

## 1. What Makes a Workflow "Agentic"?

```
Traditional Software:              Agentic Workflow:
──────────────────────             ──────────────────────────────
if x: do_a()                       LLM decides: do_a() or do_b()?
else: do_b()
                                   LLM can call tools autonomously
Input → Fixed Logic → Output
                                   LLM can loop, retry, self-correct
Deterministic
                                   LLM can spawn sub-agents
You define every path
                                   LLM decides when it's "done"
```

### The Agentic Spectrum

```
Less Agentic ◄──────────────────────────────────────────► More Agentic

Simple Chain    Router    ReAct Agent    Multi-Agent    Fully Autonomous
    │              │           │              │               │
Fixed steps    LLM picks   LLM loops     LLM spawns     Self-directing
               a path      with tools    subagents      long-horizon
```

---

## 2. Core Agentic Patterns

### Pattern Overview

```
┌────────────────────────────────────────────────────────────────────┐
│                    AGENTIC PATTERNS                                │
│                                                                    │
│  1. PROMPT CHAINING          4. ORCHESTRATOR-WORKERS              │
│     A → B → C                   Boss → [Worker1, Worker2, Worker3]│
│                                                                    │
│  2. ROUTING                  5. EVALUATOR-OPTIMIZER               │
│     Input → [Router]            Generator → Evaluator → (loop)    │
│             ├→ Path A                                              │
│             └→ Path B       6. PLAN-AND-EXECUTE                   │
│                                 Planner → [Step1, Step2, Step3]   │
│  3. PARALLELIZATION                                                │
│     Input → Fork            7. REFLECTION                         │
│             ├→ Agent A          Agent → Self-Critic → Revise      │
│             └→ Agent B                                            │
│             └→ Merge                                              │
└────────────────────────────────────────────────────────────────────┘
```

---

## 3. Pattern 1: Prompt Chaining

The simplest pattern. Output of one LLM call feeds into the next.

```typescript
// src/agentic/01-prompt-chaining.ts
import * as dotenv from 'dotenv';
dotenv.config();

import { ChatOpenAI } from "@langchain/openai";
import { ChatPromptTemplate } from "@langchain/core/prompts";
import { StringOutputParser } from "@langchain/core/output_parsers";
import { RunnableLambda } from "@langchain/core/runnables";
import { z } from "zod";

/**
 * Prompt Chaining Pattern:
 *
 * Step 1: Extract key requirements from vague input
 *      ↓
 * Step 2: Generate technical specification
 *      ↓
 * Step 3: Generate code from specification
 *      ↓
 * Step 4: Generate tests for the code
 *
 * WHY: Breaking complex tasks into focused steps
 * improves quality vs. one giant prompt.
 */

async function promptChainingDemo() {
  const llm = new ChatOpenAI({ model: "gpt-4o-mini", temperature: 0.3 });
  const parser = new StringOutputParser();

  // ─── Step definitions ────────────────────────────────────────

  const requirementsChain = ChatPromptTemplate.fromMessages([
    ["system", `You are a requirements analyst. Extract clear, specific requirements.
    Output as a numbered list of concrete requirements. Be precise.`],
    ["human", "User request: {user_request}\n\nExtract specific requirements:"],
  ]).pipe(llm).pipe(parser);

  const specChain = ChatPromptTemplate.fromMessages([
    ["system", `You are a technical architect. Create a technical specification.
    Include: data structures, function signatures, key algorithms.`],
    ["human", "Requirements:\n{requirements}\n\nCreate technical specification:"],
  ]).pipe(llm).pipe(parser);

  const codeChain = ChatPromptTemplate.fromMessages([
    ["system", `You are an expert TypeScript developer.
    Write clean, production-ready TypeScript code.
    Include proper types, error handling, and JSDoc comments.`],
    ["human", "Specification:\n{spec}\n\nWrite the TypeScript implementation:"],
  ]).pipe(llm).pipe(parser);

  const testChain = ChatPromptTemplate.fromMessages([
    ["system", `You are a test engineer. Write comprehensive Jest unit tests.
    Cover: happy path, edge cases, error cases.`],
    ["human", "Code to test:\n{code}\n\nWrite Jest tests:"],
  ]).pipe(llm).pipe(parser);

  // ─── Build the pipeline with visibility ──────────────────────

  interface PipelineState {
    user_request: string;
    requirements?: string;
    spec?: string;
    code?: string;
    tests?: string;
  }

  async function runPipeline(userRequest: string): Promise<PipelineState> {
    const state: PipelineState = { user_request: userRequest };

    console.log("\n📋 Step 1: Extracting requirements...");
    state.requirements = await requirementsChain.invoke({
      user_request: userRequest
    });
    console.log("Requirements:\n" + state.requirements.substring(0, 200) + "...\n");

    console.log("📐 Step 2: Creating specification...");
    state.spec = await specChain.invoke({
      requirements: state.requirements
    });
    console.log("Spec:\n" + state.spec.substring(0, 200) + "...\n");

    console.log("💻 Step 3: Writing code...");
    state.code = await codeChain.invoke({
      spec: state.spec
    });
    console.log("Code:\n" + state.code.substring(0, 200) + "...\n");

    console.log("🧪 Step 4: Writing tests...");
    state.tests = await testChain.invoke({
      code: state.code
    });
    console.log("Tests:\n" + state.tests.substring(0, 200) + "...\n");

    return state;
  }

  // ─── Validation gates (quality checkpoints) ──────────────────
  // A key agentic pattern: validate before proceeding

  const validationSchema = z.object({
    passes: z.boolean(),
    issues: z.array(z.string()),
    score: z.number().min(0).max(10),
  });

  const validationLlm = llm.withStructuredOutput(validationSchema);

  async function validateOutput(
    type: string,
    content: string,
    criteria: string
  ): Promise<boolean> {
    const result = await validationLlm.invoke(
      `Validate this ${type}:\n\n${content}\n\nCriteria: ${criteria}\n\nDoes it pass? Score it 0-10.`
    );

    console.log(`  Validation [${type}]: ${result.passes ? '✅' : '❌'} Score: ${result.score}/10`);
    if (!result.passes) {
      console.log(`  Issues: ${result.issues.join(', ')}`);
    }
    return result.passes;
  }

  // ─── Run with validation ──────────────────────────────────────

  console.log("=".repeat(60));
  console.log("PROMPT CHAINING PIPELINE");
  console.log("=".repeat(60));

  const userRequest = "Build a rate limiter utility for API calls in TypeScript";
  console.log(`Request: "${userRequest}"`);

  const result = await runPipeline(userRequest);

  // Validate each output
  console.log("\n🔍 Validation Pass:");
  await validateOutput(
    "requirements",
    result.requirements!,
    "Must be specific, measurable, and actionable"
  );
  await validateOutput(
    "specification",
    result.spec!,
    "Must include TypeScript types and function signatures"
  );
  await validateOutput(
    "code",
    result.code!,
    "Must be valid TypeScript with proper error handling"
  );

  console.log("\n✅ Pipeline complete!");
}

promptChainingDemo().catch(console.error);
```

---

## 4. Pattern 2: Routing

```typescript
// src/agentic/02-routing.ts
import * as dotenv from 'dotenv';
dotenv.config();

import { ChatOpenAI } from "@langchain/openai";
import { ChatPromptTemplate } from "@langchain/core/prompts";
import { StringOutputParser } from "@langchain/core/output_parsers";
import { TavilySearchResults } from "@langchain/community/tools/tavily_search";
import { createReactAgent } from "@langchain/langgraph/prebuilt";
import { HumanMessage } from "@langchain/core/messages";
import { z } from "zod";

/**
 * Routing Pattern:
 *
 * Input → [Semantic Router] → Agent A (code questions)
 *                           → Agent B (research questions)
 *                           → Agent C (math questions)
 *                           → Agent D (general questions)
 *
 * WHY: Specialized agents outperform generalist agents.
 * Route to the right specialist.
 */

type RouteType = "code" | "research" | "math" | "creative" | "general";

interface Route {
  route: RouteType;
  confidence: number;
  reasoning: string;
}

async function routingDemo() {
  const llm = new ChatOpenAI({ model: "gpt-4o-mini", temperature: 0 });
  const parser = new StringOutputParser();

  // ─── Semantic Router ─────────────────────────────────────────

  const routeSchema = z.object({
    route: z.enum(["code", "research", "math", "creative", "general"]),
    confidence: z.number().min(0).max(1),
    reasoning: z.string(),
  });

  const routerLlm = llm.withStructuredOutput(routeSchema);

  async function semanticRouter(query: string): Promise<Route> {
    return await routerLlm.invoke(`
      Classify this query into exactly one category:
      - code: Programming, debugging, code review, technical implementation
      - research: Facts, current events, background information lookup
      - math: Calculations, statistics, mathematical reasoning
      - creative: Writing, storytelling, brainstorming, creative tasks
      - general: Anything that doesn't fit above

      Query: "${query}"
    `);
  }

  // ─── Specialized Agents/Chains ────────────────────────────────

  const codeAgent = createReactAgent({
    llm: new ChatOpenAI({ model: "gpt-4o-mini", temperature: 0 }),
    tools: [],
    stateModifier: `You are an expert software engineer specializing in TypeScript,
    Python, and system design. Provide code examples with explanations.
    Always include: time complexity, edge cases, and best practices.`,
  });

  const researchAgent = createReactAgent({
    llm: new ChatOpenAI({ model: "gpt-4o-mini", temperature: 0 }),
    tools: [new TavilySearchResults({ maxResults: 3, searchDepth: "advanced" })],
    stateModifier: `You are a research specialist. Always search for current information.
    Provide sources and distinguish between facts and opinions.`,
  });

  const mathChain = ChatPromptTemplate.fromMessages([
    ["system", `You are a mathematics expert. Show all work step by step.
    Use proper mathematical notation. Verify your answers.`],
    ["human", "{query}"],
  ]).pipe(llm).pipe(parser);

  const creativeChain = ChatPromptTemplate.fromMessages([
    ["system", `You are a creative writer and ideation expert.
    Be imaginative, original, and engaging. Think outside the box.`],
    ["human", "{query}"],
  ]).pipe(llm).pipe(parser);

  const generalChain = ChatPromptTemplate.fromMessages([
    ["system", "You are a helpful, knowledgeable assistant."],
    ["human", "{query}"],
  ]).pipe(llm).pipe(parser);

  // ─── Route and Execute ────────────────────────────────────────

  async function routeAndExecute(query: string): Promise<string> {
    console.log(`\nQuery: "${query}"`);

    const route = await semanticRouter(query);
    console.log(`→ Routed to: [${route.route.toUpperCase()}] (confidence: ${(route.confidence * 100).toFixed(0)}%)`);
    console.log(`  Reasoning: ${route.reasoning}`);

    switch (route.route) {
      case "code": {
        const result = await codeAgent.invoke({
          messages: [new HumanMessage(query)],
        });
        return result.messages[result.messages.length - 1].content as string;
      }
      case "research": {
        const result = await researchAgent.invoke({
          messages: [new HumanMessage(query)],
        });
        return result.messages[result.messages.length - 1].content as string;
      }
      case "math":
        return await mathChain.invoke({ query });
      case "creative":
        return await creativeChain.invoke({ query });
      default:
        return await generalChain.invoke({ query });
    }
  }

  // ─── Test Routing ─────────────────────────────────────────────

  console.log("=".repeat(60));
  console.log("SEMANTIC ROUTING DEMO");
  console.log("=".repeat(60));

  const queries = [
    "How do I implement a binary search tree in TypeScript?",
    "What are the latest AI developments in 2024?",
    "If a train travels 120 miles in 2 hours, what is its average speed?",
    "Write a haiku about machine learning",
    "What should I have for dinner?",
  ];

  for (const query of queries) {
    const result = await routeAndExecute(query);
    console.log(`\nAnswer: ${result.substring(0, 150)}...\n`);
    console.log("-".repeat(40));
  }
}

routingDemo().catch(console.error);
```

---

## 5. Pattern 3: Parallelization

```typescript
// src/agentic/03-parallelization.ts
import * as dotenv from 'dotenv';
dotenv.config();

import { Annotation, END, START, StateGraph, Send } from "@langchain/langgraph";
import { ChatOpenAI } from "@langchain/openai";
import { TavilySearchResults } from "@langchain/community/tools/tavily_search";
import { ChatPromptTemplate } from "@langchain/core/prompts";
import { StringOutputParser } from "@langchain/core/output_parsers";

/**
 * Parallelization Patterns:
 *
 * A) Sectioning: Break task into independent subtasks
 *    Task → [Sub1, Sub2, Sub3] → Aggregate
 *
 * B) Voting: Same task, multiple agents, take best/majority
 *    Task → [Agent1, Agent2, Agent3] → Vote/Select
 *
 * WHY: 3x faster than sequential. Better coverage.
 * Different agents catch different things.
 */

// ─── A) SECTIONING PATTERN ────────────────────────────────────────

const SectioningState = Annotation.Root({
  topic: Annotation<string>({ reducer: (_, u) => u, default: () => "" }),
  sections: Annotation<string[]>({ reducer: (_, u) => u, default: () => [] }),
  section_results: Annotation<Record<string, string>>({
    reducer: (curr, update) => ({ ...curr, ...update }),
    default: () => ({}),
  }),
  final_content: Annotation<string>({ reducer: (_, u) => u, default: () => "" }),
});

// Per-section state
const SectionState = Annotation.Root({
  section: Annotation<string>({ reducer: (_, u) => u, default: () => "" }),
  topic: Annotation<string>({ reducer: (_, u) => u, default: () => "" }),
  result: Annotation<string>({ reducer: (_, u) => u, default: () => "" }),
});

async function parallelizationDemo() {
  const llm = new ChatOpenAI({ model: "gpt-4o-mini", temperature: 0.5 });
  const parser = new StringOutputParser();

  // Plan sections
  async function planSections(state: typeof SectioningState.State) {
    console.log("\n📋 Planning sections...");
    const sections = await llm.withStructuredOutput(
      { type: "array" as const, items: { type: "string" as const } } as any
    ).invoke(
      `List exactly 4 main sections for a comprehensive article about: "${state.topic}".
       Return as a JSON array of section title strings only.`
    ).catch(() => ["Introduction", "Key Concepts", "Applications", "Future Outlook"]) as string[];

    const validSections = Array.isArray(sections) ? sections.slice(0, 4) :
      ["Introduction", "Key Concepts", "Applications", "Future Outlook"];

    console.log("  Sections:", validSections);
    return { sections: validSections };
  }

  // Dispatch parallel section writing
  function dispatchSections(state: typeof SectioningState.State) {
    console.log("\n⚡ Dispatching parallel section writing...");
    return state.sections.map(section =>
      new Send("write_section", {
        section,
        topic: state.topic,
        result: "",
      })
    );
  }

  // Write a single section (runs in parallel)
  async function writeSection(state: typeof SectionState.State) {
    console.log(`  ✍️  Writing: "${state.section}"`);
    const content = await ChatPromptTemplate.fromMessages([
      ["system", "You are a technical writer. Write a focused, informative section."],
      ["human", `Write the "${state.section}" section for an article about: ${state.topic}
       Length: 2-3 paragraphs. Use markdown formatting.`],
    ]).pipe(llm).pipe(parser).invoke({});

    console.log(`  ✅ Done: "${state.section}"`);
    return {
      result: content,
      section_results: { [state.section]: content },
    };
  }

  // Assemble final article
  async function assembleFinal(state: typeof SectioningState.State) {
    console.log("\n📰 Assembling final article...");
    const sections = state.sections
      .map(s => `## ${s}\n\n${state.section_results[s] || ''}`)
      .join('\n\n');

    const finalContent = `# ${state.topic}\n\n${sections}`;
    console.log("  Article assembled!");
    return { final_content: finalContent };
  }

  // Build sectioning graph
  const sectioningWorkflow = new StateGraph(SectioningState)
    .addNode("plan_sections", planSections)
    .addNode("write_section", writeSection)
    .addNode("assemble", assembleFinal)
    .addEdge(START, "plan_sections")
    .addConditionalEdges("plan_sections", dispatchSections, ["write_section"])
    .addEdge("write_section", "assemble")
    .addEdge("assemble", END);

  const sectioningGraph = sectioningWorkflow.compile();

  // ─── B) VOTING PATTERN ────────────────────────────────────────

  interface VotingState {
    question: string;
    answers: string[];
    consensus: string;
  }

  async function votingPattern(question: string): Promise<string> {
    console.log("\n🗳️  Voting Pattern - Multiple agents answer, best wins\n");

    // Run same question through 3 agents with different temperatures
    const agents = [
      new ChatOpenAI({ model: "gpt-4o-mini", temperature: 0 }),    // Conservative
      new ChatOpenAI({ model: "gpt-4o-mini", temperature: 0.5 }),  // Balanced
      new ChatOpenAI({ model: "gpt-4o-mini", temperature: 1.0 }),  // Creative
    ];

    // Run all in parallel
    const answers = await Promise.all(
      agents.map((agent, i) => {
        console.log(`  Agent ${i + 1} answering...`);
        return agent.invoke(question)
          .then(r => r.content as string);
      })
    );

    // Judge selects the best answer
    const judgeSchema = {
      best_answer_index: 0,
      reasoning: "",
    };

    const judgeLlm = new ChatOpenAI({ model: "gpt-4o-mini", temperature: 0 })
      .withStructuredOutput(
        { type: "object" as const, properties: {
          best_answer_index: { type: "number" as const },
          reasoning: { type: "string" as const }
        }, required: ["best_answer_index", "reasoning"] } as any
      );

    const judgment = await judgeLlm.invoke(
      `Question: ${question}

      Select the best answer from these options:
      ${answers.map((a, i) => `[${i}] ${a.substring(0, 200)}`).join('\n\n')}

      Return the index (0, 1, or 2) of the best answer and why.`
    ) as any;

    console.log(`\n  Judge selected answer ${judgment.best_answer_index}: ${judgment.reasoning}`);
    return answers[judgment.best_answer_index] || answers[0];
  }

  // ─── Run demos ────────────────────────────────────────────────

  console.log("=".repeat(60));
  console.log("A) SECTIONING PATTERN - Parallel Article Writing");
  console.log("=".repeat(60));

  const articleResult = await sectioningGraph.invoke({
    topic: "LangGraph Multi-Agent Systems",
  });

  console.log("\nFinal Article Preview:");
  console.log(articleResult.final_content.substring(0, 500) + "...");

  console.log("\n" + "=".repeat(60));
  console.log("B) VOTING PATTERN - Best Answer Selection");
  console.log("=".repeat(60));

  const bestAnswer = await votingPattern(
    "What is the best approach for handling errors in async TypeScript code?"
  );
  console.log("\nBest Answer:", bestAnswer.substring(0, 300) + "...");
}

parallelizationDemo().catch(console.error);
```

---

## 6. Pattern 4: Evaluator-Optimizer (Reflection Loop)

```typescript
// src/agentic/04-evaluator-optimizer.ts
import * as dotenv from 'dotenv';
dotenv.config();

import { Annotation, END, START, StateGraph } from "@langchain/langgraph";
import { ChatOpenAI } from "@langchain/openai";
import { ChatPromptTemplate } from "@langchain/core/prompts";
import { StringOutputParser } from "@langchain/core/output_parsers";
import { z } from "zod";

/**
 * Evaluator-Optimizer (Reflection) Pattern:
 *
 *   Generate → Evaluate → Passes? → Yes → Done
 *       ↑          │
 *       └──────────┘ No → Revise with feedback
 *
 * WHY: Self-correction dramatically improves output quality.
 * The LLM critiques its own work and iterates.
 *
 * Used for: code generation, essay writing, plan refinement
 */

const ReflectionState = Annotation.Root({
  task: Annotation<string>({ reducer: (_, u) => u, default: () => "" }),
  current_output: Annotation<string>({ reducer: (_, u) => u, default: () => "" }),
  feedback_history: Annotation<string[]>({
    reducer: (curr, update) => [...curr, ...update],
    default: () => [],
  }),
  score: Annotation<number>({ reducer: (_, u) => u, default: () => 0 }),
  iteration: Annotation<number>({ reducer: (curr, u) => curr + u, default: () => 0 }),
  is_done: Annotation<boolean>({ reducer: (_, u) => u, default: () => false }),
});

type ReflectionStateType = typeof ReflectionState.State;

async function evaluatorOptimizerDemo() {
  const llm = new ChatOpenAI({ model: "gpt-4o-mini", temperature: 0.7 });
  const parser = new StringOutputParser();

  const evaluationSchema = z.object({
    score: z.number().min(0).max(10),
    passes: z.boolean(),
    strengths: z.array(z.string()),
    weaknesses: z.array(z.string()),
    specific_improvements: z.array(z.string()),
  });

  const evaluatorLlm = new ChatOpenAI({ model: "gpt-4o-mini", temperature: 0 })
    .withStructuredOutput(evaluationSchema);

  // ─── Node: Generate ──────────────────────────────────────────

  async function generateNode(state: ReflectionStateType): Promise<Partial<ReflectionStateType>> {
    console.log(`\n🔨 Generation (iteration ${state.iteration + 1})`);

    let prompt: string;
    if (state.current_output === "" || state.feedback_history.length === 0) {
      // First generation
      prompt = `Complete this task:\n\n${state.task}`;
    } else {
      // Revision based on feedback
      const latestFeedback = state.feedback_history[state.feedback_history.length - 1];
      prompt = `You produced this output:

${state.current_output}

Feedback and required improvements:
${latestFeedback}

Revise the output to address ALL the feedback. Produce an improved version:`;
    }

    const output = await ChatPromptTemplate.fromMessages([
      ["system", "You are an expert developer. Produce high-quality, production-ready output."],
      ["human", prompt],
    ]).pipe(llm).pipe(parser).invoke({});

    console.log(`  Output preview: ${output.substring(0, 100)}...`);
    return { current_output: output, iteration: 1 };
  }

  // ─── Node: Evaluate ──────────────────────────────────────────

  async function evaluateNode(state: ReflectionStateType): Promise<Partial<ReflectionStateType>> {
    console.log(`\n🔍 Evaluation (iteration ${state.iteration})`);

    const evaluation = await evaluatorLlm.invoke(`
      Task: ${state.task}

      Output to evaluate:
      ${state.current_output}

      Evaluate on these criteria:
      1. Correctness - Does it solve the task?
      2. Completeness - Are all requirements addressed?
      3. Code quality - Is it clean, typed, documented?
      4. Error handling - Are edge cases handled?
      5. Best practices - Does it follow conventions?

      Score 0-10 and identify specific improvements needed.
      It passes (score >= 8) if it meets professional standards.
    `);

    console.log(`  Score: ${evaluation.score}/10 | Passes: ${evaluation.passes}`);
    console.log(`  Strengths: ${evaluation.strengths.join(', ')}`);
    if (!evaluation.passes) {
      console.log(`  Issues: ${evaluation.weaknesses.join(', ')}`);
    }

    const feedbackText = `
Score: ${evaluation.score}/10
Weaknesses: ${evaluation.weaknesses.join('; ')}
Required improvements:
${evaluation.specific_improvements.map((imp, i) => `${i + 1}. ${imp}`).join('\n')}
    `.trim();

    return {
      score: evaluation.score,
      feedback_history: evaluation.passes ? [] : [feedbackText],
      is_done: evaluation.passes || state.iteration >= 3, // Max 3 iterations
    };
  }

  // ─── Routing ─────────────────────────────────────────────────

  function shouldContinue(state: ReflectionStateType): "generate" | typeof END {
    if (state.is_done) {
      console.log(`\n✅ Done! Final score: ${state.score}/10 after ${state.iteration} iteration(s)`);
      return END;
    }
    console.log(`  ↻ Needs revision (score: ${state.score}/10)`);
    return "generate";
  }

  // ─── Build Graph ──────────────────────────────────────────────

  const workflow = new StateGraph(ReflectionState)
    .addNode("generate", generateNode)
    .addNode("evaluate", evaluateNode)
    .addEdge(START, "generate")
    .addEdge("generate", "evaluate")
    .addConditionalEdges("evaluate", shouldContinue, {
      generate: "generate",
      [END]: END,
    });

  const graph = workflow.compile();

  // ─── Run ──────────────────────────────────────────────────────

  console.log("=".repeat(60));
  console.log("EVALUATOR-OPTIMIZER (REFLECTION) PATTERN");
  console.log("=".repeat(60));

  const task = `
Write a TypeScript function called 'retry' that:
- Takes an async function and options (maxAttempts, delay, backoff factor)
- Retries on failure with exponential backoff
- Properly typed with generics
- Handles different error types
- Returns the result or throws after max attempts
- Includes JSDoc documentation
  `.trim();

  console.log(`Task: ${task.substring(0, 100)}...`);

  const result = await graph.invoke({ task });

  console.log("\n" + "=".repeat(60));
  console.log("FINAL OUTPUT:");
  console.log("=".repeat(60));
  console.log(result.current_output);
  console.log(`\nIterations needed: ${result.iteration}`);
  console.log(`Final score: ${result.score}/10`);
}

evaluatorOptimizerDemo().catch(console.error);
```

---

## 7. Pattern 5: Plan-and-Execute

```typescript
// src/agentic/05-plan-and-execute.ts
import * as dotenv from 'dotenv';
dotenv.config();

import { Annotation, END, START, StateGraph } from "@langchain/langgraph";
import { MemorySaver } from "@langchain/langgraph";
import { ChatOpenAI } from "@langchain/openai";
import { TavilySearchResults } from "@langchain/community/tools/tavily_search";
import { createReactAgent } from "@langchain/langgraph/prebuilt";
import { HumanMessage } from "@langchain/core/messages";
import { z } from "zod";

/**
 * Plan-and-Execute Pattern:
 *
 *   [Planner] creates a full plan upfront
 *       ↓
 *   [Executor] executes each step
 *       ↓
 *   [Re-planner] adjusts plan based on results
 *
 * WHY: Better for long-horizon tasks where you need
 * to think about the whole problem first.
 * Separates "what to do" from "how to do it".
 */

interface Step {
  id: number;
  description: string;
  tool: "search" | "code" | "analyze" | "write";
  status: "pending" | "in_progress" | "done" | "failed";
  result?: string;
}

const PlanExecuteState = Annotation.Root({
  goal: Annotation<string>({ reducer: (_, u) => u, default: () => "" }),
  plan: Annotation<Step[]>({ reducer: (_, u) => u, default: () => [] }),
  current_step_index: Annotation<number>({ reducer: (_, u) => u, default: () => 0 }),
  completed_steps: Annotation<Step[]>({
    reducer: (curr, update) => [...curr, ...update],
    default: () => [],
  }),
  final_answer: Annotation<string>({ reducer: (_, u) => u, default: () => "" }),
  needs_replan: Annotation<boolean>({ reducer: (_, u) => u, default: () => false }),
});

type PlanExecStateType = typeof PlanExecuteState.State;

async function planAndExecuteDemo() {
  const llm = new ChatOpenAI({ model: "gpt-4o-mini", temperature: 0 });
  const searchTool = new TavilySearchResults({ maxResults: 2 });

  const planSchema = z.object({
    steps: z.array(z.object({
      id: z.number(),
      description: z.string(),
      tool: z.enum(["search", "code", "analyze", "write"]),
      status: z.literal("pending"),
    })),
    reasoning: z.string(),
  });

  const plannerLlm = llm.withStructuredOutput(planSchema);

  // ─── Planner Node ─────────────────────────────────────────────

  async function plannerNode(state: PlanExecStateType): Promise<Partial<PlanExecStateType>> {
    console.log("\n📋 PLANNER: Creating execution plan...");

    const plan = await plannerLlm.invoke(`
      Goal: ${state.goal}

      ${state.completed_steps.length > 0 ? `
      Completed steps:
      ${state.completed_steps.map(s => `[${s.id}] ${s.description}: ${s.result?.substring(0, 100)}`).join('\n')}
      ` : ''}

      Create a step-by-step plan (3-5 steps) to achieve the goal.
      Each step should use one of: search, code, analyze, write
      Be specific about what each step should accomplish.
    `);

    console.log(`  Created ${plan.steps.length} steps:`);
    plan.steps.forEach(s => console.log(`    ${s.id}. [${s.tool}] ${s.description}`));

    const typedSteps: Step[] = plan.steps.map(s => ({
      ...s,
      status: "pending" as const
    }));

    return {
      plan: typedSteps,
      current_step_index: 0,
      needs_replan: false,
    };
  }

  // ─── Executor Node ────────────────────────────────────────────

  async function executorNode(state: PlanExecStateType): Promise<Partial<PlanExecStateType>> {
    const currentStep = state.plan[state.current_step_index];
    if (!currentStep) return { final_answer: "No steps to execute" };

    console.log(`\n⚡ EXECUTOR: Step ${currentStep.id} - ${currentStep.description}`);

    let result = "";
    try {
      switch (currentStep.tool) {
        case "search":
          const searchResult = await searchTool.invoke(currentStep.description);
          result = typeof searchResult === "string"
            ? searchResult.substring(0, 500)
            : JSON.stringify(searchResult).substring(0, 500);
          break;

        case "code":
          const codeResponse = await llm.invoke(
            `Write TypeScript code for: ${currentStep.description}
             Context from previous steps: ${state.completed_steps.map(s => s.result).join('\n')}`
          );
          result = codeResponse.content as string;
          break;

        case "analyze":
          const analysisResponse = await llm.invoke(
            `Analyze the following to: ${currentStep.description}

             Available data:
             ${state.completed_steps.map(s => `Step ${s.id}: ${s.result}`).join('\n\n')}`
          );
          result = analysisResponse.content as string;
          break;

        case "write":
          const writeResponse = await llm.invoke(
            `Write: ${currentStep.description}

             Based on this research and analysis:
             ${state.completed_steps.map(s => `[${s.description}]: ${s.result}`).join('\n\n')}`
          );
          result = writeResponse.content as string;
          break;
      }

      const completedStep: Step = { ...currentStep, status: "done", result };
      console.log(`  ✅ Completed: ${result.substring(0, 80)}...`);

      return {
        completed_steps: [completedStep],
        current_step_index: state.current_step_index + 1,
      };
    } catch (error) {
      console.log(`  ❌ Failed: ${error}`);
      const failedStep: Step = {
        ...currentStep,
        status: "failed",
        result: `Error: ${error}`,
      };
      return {
        completed_steps: [failedStep],
        current_step_index: state.current_step_index + 1,
        needs_replan: true,
      };
    }
  }

  // ─── Response Synthesizer ─────────────────────────────────────

  async function synthesizerNode(state: PlanExecStateType): Promise<Partial<PlanExecStateType>> {
    console.log("\n📝 SYNTHESIZER: Creating final answer...");

    const context = state.completed_steps
      .filter(s => s.status === "done")
      .map(s => `[${s.description}]:\n${s.result}`)
      .join('\n\n---\n\n');

    const response = await llm.invoke(
      `Goal: ${state.goal}

       Research and analysis completed:
       ${context}

       Synthesize a comprehensive, well-structured final answer.`
    );

    return { final_answer: response.content as string };
  }

  // ─── Routing ──────────────────────────────────────────────────

  function routeAfterExecution(state: PlanExecStateType): "executor" | "synthesizer" | "planner" {
    if (state.needs_replan) return "planner";
    if (state.current_step_index >= state.plan.length) return "synthesizer";
    return "executor";
  }

  // ─── Build Graph ──────────────────────────────────────────────

  const workflow = new StateGraph(PlanExecuteState)
    .addNode("planner", plannerNode)
    .addNode("executor", executorNode)
    .addNode("synthesizer", synthesizerNode)
    .addEdge(START, "planner")
    .addEdge("planner", "executor")
    .addConditionalEdges("executor", routeAfterExecution, {
      executor: "executor",
      synthesizer: "synthesizer",
      planner: "planner",
    })
    .addEdge("synthesizer", END);

  const graph = workflow.compile({ checkpointer: new MemorySaver() });

  console.log("=".repeat(60));
  console.log("PLAN-AND-EXECUTE PATTERN");
  console.log("=".repeat(60));

  const goal = "Research the top 3 JavaScript testing frameworks in 2024, compare them, and recommend one for a large TypeScript project";
  console.log(`Goal: "${goal}"\n`);

  const result = await graph.invoke(
    { goal },
    { configurable: { thread_id: "plan-exec-001" } }
  );

  console.log("\n" + "=".repeat(60));
  console.log("FINAL ANSWER:");
  console.log("=".repeat(60));
  console.log(result.final_answer);
}

planAndExecuteDemo().catch(console.error);
```

---

## 8. Production Agentic System: Combining All Patterns

```typescript
// src/agentic/06-production-system.ts
import * as dotenv from 'dotenv';
dotenv.config();

import { Annotation, END, START, StateGraph } from "@langchain/langgraph";
import { MemorySaver } from "@langchain/langgraph";
import { ChatOpenAI } from "@langchain/openai";
import { TavilySearchResults } from "@langchain/community/tools/tavily_search";
import { HumanMessage } from "@langchain/core/messages";
import { z } from "zod";

/**
 * Production system combining:
 * - Routing (which pipeline to use)
 * - Prompt chaining (multi-step processing)
 * - Reflection (self-correction)
 * - Parallel execution (multiple perspectives)
 *
 * Architecture Decision Guide:
 *
 * Use Prompt Chaining when:
 *   ✓ Task has clear sequential steps
 *   ✓ Each step builds on the previous
 *   ✓ You want visibility into each stage
 *
 * Use Routing when:
 *   ✓ Different query types need different handling
 *   ✓ You have specialized agents/chains
 *   ✓ You want to optimize cost (route to cheap models for simple queries)
 *
 * Use Parallelization when:
 *   ✓ Tasks are independent
 *   ✓ Latency is critical
 *   ✓ You want multiple perspectives
 *
 * Use Evaluator-Optimizer when:
 *   ✓ Quality matters more than speed
 *   ✓ Task has clear quality criteria
 *   ✓ You can define what "good" looks like
 *
 * Use Plan-and-Execute when:
 *   ✓ Tasks require many steps
 *   ✓ Steps depend on previous results
 *   ✓ You need to adapt the plan mid-execution
 */

// Anti-patterns to avoid:
/**
 * ❌ DON'T: Make every workflow fully agentic
 *    - Simple, predictable tasks should use simple chains
 *    - Agents add latency, cost, and unpredictability
 *
 * ❌ DON'T: Unlimited loops without safeguards
 *    - Always set max iterations
 *    - Add timeout handling
 *
 * ❌ DON'T: Agents without observability
 *    - Always use LangSmith tracing in production
 *    - Log tool calls and decisions
 *
 * ❌ DON'T: Monolithic agents trying to do everything
 *    - Break into specialized agents
 *    - Use the orchestrator pattern
 *
 * ✅ DO: Start simple, add complexity only when needed
 * ✅ DO: Use structured outputs for routing decisions
 * ✅ DO: Add circuit breakers for tool failures
 * ✅ DO: Test each pattern in isolation first
 */

console.log("Agentic Workflow Patterns - Reference Implementation");
console.log("See individual pattern files for working examples");
```

---

## 9. Pattern Decision Tree

```
Your task involves...
│
├── Sequential steps where each builds on the last?
│   → PROMPT CHAINING
│
├── Multiple types of queries needing different handling?
│   → ROUTING
│
├── Independent subtasks that can run simultaneously?
│   → PARALLELIZATION
│
├── Quality is critical, can tolerate iteration time?
│   → EVALUATOR-OPTIMIZER
│
├── Complex multi-step task with dependencies?
│   → PLAN-AND-EXECUTE
│
├── Multiple specialized domains to coordinate?
│   → ORCHESTRATOR-WORKERS
│
└── Simple, well-defined transformation?
    → SIMPLE CHAIN (no agents needed!)
```

---

## Key Takeaways

- **Start simple**: A basic chain often outperforms a complex agent
- **Agentic = LLM makes decisions**: Only use when decisions need to be dynamic
- **Reflection loops** dramatically improve quality at the cost of latency
- **Routing** lets you optimize cost by using cheap models for simple tasks
- **Parallelization** is the key to reducing latency in complex pipelines
- **All patterns compose**: A production system uses multiple patterns together
- **LangGraph is the backbone**: Every pattern maps naturally to a LangGraph workflow

---

## Next Steps
→ Proceed to `14-ollama-local-models.md`
```

---

## File 16: `14-ollama-local-models.md`

```markdown
# Module 14: Ollama - Local LLMs

## Learning Objectives
- Understand what Ollama is and why you'd use it
- Set up Ollama locally and in Docker
- Integrate Ollama with LangChain and LangGraph
- Build agents using local models
- Understand model selection for different tasks
- Compare local vs. cloud models

---

## 1. What is Ollama and Why Use It?

```
Cloud LLMs (OpenAI, Anthropic)    vs.    Ollama (Local)
──────────────────────────────────────────────────────
✅ Best quality models                  ✅ Free to run (no API costs)
✅ No setup required                    ✅ Private - data never leaves machine
✅ Always up to date                    ✅ Works offline
❌ Costs money per token               ✅ No rate limits
❌ Data sent to cloud                   ✅ Full control
❌ Rate limits                          ✅ Can run any open model
❌ Requires internet                    ❌ Slower than cloud
                                        ❌ Requires good hardware
                                        ❌ Generally lower quality
```

### Ollama Architecture

```
Your LangChain App
        │
        │ HTTP Request (same OpenAI-compatible API)
        ▼
┌───────────────────────────────────┐
│          Ollama Server            │
│  (runs on localhost:11434)        │
│                                   │
│  ┌─────────────────────────────┐  │
│  │     Model Registry          │  │
│  │                             │  │
│  │  llama3.2    (Meta)         │  │
│  │  mistral     (Mistral AI)   │  │
│  │  codellama   (Meta)         │  │
│  │  phi3        (Microsoft)    │  │
│  │  gemma2      (Google)       │  │
│  │  qwen2.5     (Alibaba)      │  │
│  └─────────────────────────────┘  │
│                                   │
│  Model stored in ~/.ollama/models  │
└───────────────────────────────────┘
        │
        ▼
  Local GPU/CPU
```

---

## 2. Installation and Setup

### 2.1 Install Ollama

```bash
# macOS
curl -fsSL https://ollama.ai/install.sh | sh

# Linux
curl -fsSL https://ollama.ai/install.sh | sh

# Windows: Download from https://ollama.ai/download

# Verify installation
ollama --version
```

### 2.2 Pull Models

```bash
# General purpose - good quality, reasonable size
ollama pull llama3.2        # 3B params, ~2GB - fast, good for testing
ollama pull llama3.2:1b     # 1B params, ~800MB - very fast
ollama pull llama3.1:8b     # 8B params, ~5GB - better quality

# Coding models
ollama pull codellama       # 7B params, code-focused
ollama pull deepseek-coder:6.7b  # Excellent for code

# Small/fast models (good for tools, classification)
ollama pull phi3.5          # 3.8B, Microsoft, very capable
ollama pull gemma2:2b       # 2B, Google, fast

# Larger/better quality (requires more RAM/VRAM)
ollama pull mistral:7b      # 7B, excellent instruction following
ollama pull qwen2.5:14b     # 14B, great multilingual

# List downloaded models
ollama list

# Test a model directly
ollama run llama3.2 "What is LangChain?"

# Show model info
ollama show llama3.2
```

### 2.3 Docker Setup (Recommended for Teams)

```yaml
# docker-compose.yml (add to your existing file)
services:
  ollama:
    image: ollama/ollama:latest
    ports:
      - "11434:11434"
    volumes:
      - ollama_data:/root/.ollama
    # GPU support (uncomment if you have NVIDIA GPU)
    # deploy:
    #   resources:
    #     reservations:
    #       devices:
    #         - driver: nvidia
    #           count: all
    #           capabilities: [gpu]

volumes:
  ollama_data:
```

```bash
# Start Ollama in Docker
docker-compose up -d ollama

# Pull a model inside Docker
docker exec -it <container_id> ollama pull llama3.2

# Or use the REST API directly
curl http://localhost:11434/api/pull -d '{"name": "llama3.2"}'
```

### 2.4 Install LangChain Ollama Package

```bash
npm install @langchain/ollama
```

---

## 3. Basic Ollama Integration

```typescript
// src/ollama/01-basic-ollama.ts
import * as dotenv from 'dotenv';
dotenv.config();

import { ChatOllama } from "@langchain/ollama";
import { OllamaEmbeddings } from "@langchain/ollama";
import { HumanMessage, SystemMessage } from "@langchain/core/messages";
import { ChatPromptTemplate } from "@langchain/core/prompts";
import { StringOutputParser } from "@langchain/core/output_parsers";

async function basicOllamaDemo() {
  // ─── 1. Basic Chat ────────────────────────────────────────
  console.log("=== 1. Basic Chat with Ollama ===\n");

  const llm = new ChatOllama({
    model: "llama3.2",              // Model name (must be pulled first)
    baseUrl: "http://localhost:11434", // Ollama server URL
    temperature: 0.7,
    // Advanced options:
    numCtx: 4096,                   // Context window size
    numPredict: 512,                // Max tokens to generate
    topP: 0.9,                      // Nucleus sampling
    topK: 40,                       // Top-K sampling
    repeatPenalty: 1.1,             // Penalize repetition
  });

  const response = await llm.invoke([
    new SystemMessage("You are a helpful assistant. Be concise."),
    new HumanMessage("What is machine learning in one paragraph?"),
  ]);

  console.log("Model:", llm.model);
  console.log("Response:", response.content);

  // ─── 2. Streaming ─────────────────────────────────────────
  console.log("\n=== 2. Streaming ===\n");

  const streamingLlm = new ChatOllama({ model: "llama3.2", temperature: 0 });
  const stream = await streamingLlm.stream([
    new HumanMessage("Count from 1 to 5, one number per line"),
  ]);

  process.stdout.write("Streaming: ");
  for await (const chunk of stream) {
    process.stdout.write(chunk.content as string);
  }
  console.log("\n");

  // ─── 3. LCEL Chain ────────────────────────────────────────
  console.log("=== 3. LCEL Chain ===\n");

  const chain = ChatPromptTemplate.fromMessages([
    ["system", "You are a {role}. Be {style}."],
    ["human", "{question}"],
  ])
    .pipe(llm)
    .pipe(new StringOutputParser());

  const result = await chain.invoke({
    role: "TypeScript expert",
    style: "concise and practical",
    question: "What is the difference between interface and type in TypeScript?",
  });

  console.log("Chain result:", result.substring(0, 200) + "...");

  // ─── 4. Structured Output ─────────────────────────────────
  console.log("\n=== 4. Structured Output ===\n");

  // Note: Not all Ollama models support function calling
  // Use format: "json" for JSON output instead
  const jsonLlm = new ChatOllama({
    model: "llama3.2",
    format: "json",       // Force JSON output
    temperature: 0,
  });

  const jsonResponse = await jsonLlm.invoke(
    `Return information about TypeScript as JSON with these exact fields:
    {"name": string, "year_created": number, "creator": string, "is_compiled": boolean}
    Return ONLY the JSON object, nothing else.`
  );

  try {
    const parsed = JSON.parse(jsonResponse.content as string);
    console.log("Structured output:", parsed);
  } catch {
    console.log("Raw JSON response:", jsonResponse.content);
  }

  // ─── 5. Embeddings ────────────────────────────────────────
  console.log("\n=== 5. Local Embeddings ===\n");

  const embeddings = new OllamaEmbeddings({
    model: "nomic-embed-text",   // Embeddings-specific model
    baseUrl: "http://localhost:11434",
  });

  // Pull the embeddings model first: ollama pull nomic-embed-text
  try {
    const embedding = await embeddings.embedQuery("What is LangChain?");
    console.log("Embedding dimensions:", embedding.length);
    console.log("First 5 values:", embedding.slice(0, 5));
  } catch (e) {
    console.log("Note: Pull 'nomic-embed-text' model first:");
    console.log("  ollama pull nomic-embed-text");

    // Fallback: use llama3.2 for embeddings (not ideal but works)
    const fallbackEmbeddings = new OllamaEmbeddings({
      model: "llama3.2",
      baseUrl: "http://localhost:11434",
    });
    const fallbackEmbedding = await fallbackEmbeddings.embedQuery("What is LangChain?");
    console.log("\nFallback embedding dimensions:", fallbackEmbedding.length);
  }
}

basicOllamaDemo().catch(console.error);
```

---

## 4. Ollama Agents with LangGraph

```typescript
// src/ollama/02-ollama-agents.ts
import * as dotenv from 'dotenv';
dotenv.config();

import { ChatOllama } from "@langchain/ollama";
import { createReactAgent } from "@langchain/langgraph/prebuilt";
import { MemorySaver, Annotation, END, START, StateGraph } from "@langchain/langgraph";
import { MessagesAnnotation, ToolNode } from "@langchain/langgraph/prebuilt";
import { HumanMessage, AIMessage } from "@langchain/core/messages";
import { tool } from "@langchain/core/tools";
import { z } from "zod";

/**
 * IMPORTANT: Tool calling support varies by model.
 *
 * Models with GOOD tool calling support:
 * ✅ llama3.1 (8b and larger)
 * ✅ llama3.2 (3b and larger)
 * ✅ mistral:7b
 * ✅ qwen2.5 (all sizes)
 *
 * Models with POOR/NO tool calling:
 * ❌ phi3 (limited)
 * ❌ gemma2 (limited)
 * ❌ older llama2 models
 *
 * For models without tool calling, use ReAct prompting instead.
 */

async function ollamaAgentsDemo() {
  // ─── 1. Tool-Calling Agent (llama3.2) ────────────────────
  console.log("=== 1. Tool-Calling Agent ===\n");

  const llm = new ChatOllama({
    model: "llama3.2",
    baseUrl: "http://localhost:11434",
    temperature: 0,
  });

  // Simple tools (no internet needed)
  const calculatorTool = tool(
    async ({ expression }: { expression: string }) => {
      try {
        // Simple math eval (use a proper math library in production)
        const result = Function(`"use strict"; return (${expression})`)();
        return `${expression} = ${result}`;
      } catch {
        return `Error evaluating: ${expression}`;
      }
    },
    {
      name: "calculator",
      description: "Evaluate a mathematical expression",
      schema: z.object({
        expression: z.string().describe("Math expression to evaluate, e.g., '2 + 2' or '10 * 5'"),
      }),
    }
  );

  const currentTimeTool = tool(
    async () => new Date().toISOString(),
    {
      name: "get_current_time",
      description: "Get the current date and time",
      schema: z.object({}),
    }
  );

  const unitConverterTool = tool(
    async ({ value, from_unit, to_unit }: {
      value: number;
      from_unit: string;
      to_unit: string;
    }) => {
      const conversions: Record<string, Record<string, number>> = {
        km: { miles: 0.621371, meters: 1000, feet: 3280.84 },
        miles: { km: 1.60934, meters: 1609.34, feet: 5280 },
        kg: { lbs: 2.20462, grams: 1000, oz: 35.274 },
        lbs: { kg: 0.453592, grams: 453.592, oz: 16 },
        celsius: { fahrenheit: 0, kelvin: 0 },
        fahrenheit: { celsius: 0, kelvin: 0 },
      };

      if (from_unit === "celsius" && to_unit === "fahrenheit") {
        return `${value}°C = ${(value * 9/5 + 32).toFixed(2)}°F`;
      }
      if (from_unit === "fahrenheit" && to_unit === "celsius") {
        return `${value}°F = ${((value - 32) * 5/9).toFixed(2)}°C`;
      }

      const factor = conversions[from_unit]?.[to_unit];
      if (!factor) return `Conversion from ${from_unit} to ${to_unit} not supported`;
      return `${value} ${from_unit} = ${(value * factor).toFixed(4)} ${to_unit}`;
    },
    {
      name: "convert_units",
      description: "Convert between units (distance, weight, temperature)",
      schema: z.object({
        value: z.number().describe("The value to convert"),
        from_unit: z.string().describe("Source unit (km, miles, kg, lbs, celsius, fahrenheit)"),
        to_unit: z.string().describe("Target unit"),
      }),
    }
  );

  const tools = [calculatorTool, currentTimeTool, unitConverterTool];

  // Test if the model supports tool calling
  try {
    const agent = createReactAgent({
      llm,
      tools,
      checkpointSaver: new MemorySaver(),
      stateModifier: "You are a helpful assistant with math, time, and unit conversion tools. Use them when appropriate.",
    });

    const questions = [
      "What is 15% of 85, and what's 100 miles in kilometers?",
      "What time is it? Also calculate 2^10.",
      "Convert 37 degrees Celsius to Fahrenheit and 5 kg to pounds",
    ];

    for (const q of questions) {
      console.log(`\nQ: ${q}`);
      try {
        const result = await agent.invoke(
          { messages: [new HumanMessage(q)] },
          { configurable: { thread_id: `ollama-${Date.now()}` } }
        );
        console.log(`A: ${result.messages[result.messages.length - 1].content}`);
      } catch (e) {
        console.log(`Error: ${e}`);
      }
    }
  } catch (e) {
    console.log("Tool calling may not be supported by this model version");
    console.log("Try: ollama pull llama3.1:8b");
  }

  // ─── 2. ReAct Prompting (for models without tool calling) ─
  console.log("\n\n=== 2. ReAct Prompting Pattern ===");
  console.log("(Works with any model - doesn't require native tool calling)\n");

  const reactLlm = new ChatOllama({
    model: "llama3.2",
    baseUrl: "http://localhost:11434",
    temperature: 0,
    stop: ["Observation:"],  // Stop when it expects an observation
  });

  const REACT_SYSTEM_PROMPT = `You are a helpful assistant that can use tools.

Available tools:
- calculator(expression): Evaluate math expressions
- get_time(): Get current time
- convert(value, from, to): Convert units

Use this EXACT format:
Thought: [your reasoning]
Action: [tool_name]
Action Input: [input to tool]
Observation: [tool result will appear here]
... (repeat as needed)
Final Answer: [your final response]

Begin!`;

  async function reactAgent(question: string): Promise<string> {
    let history = `Human: ${question}\nAssistant: `;
    let iteration = 0;

    while (iteration < 5) {
      const response = await reactLlm.invoke([
        new HumanMessage(REACT_SYSTEM_PROMPT + "\n\n" + history),
      ]);

      const text = response.content as string;
      history += text;

      // Parse and execute tool calls
      const actionMatch = text.match(/Action: (.+)/);
      const inputMatch = text.match(/Action Input: (.+)/);

      if (actionMatch && inputMatch) {
        const action = actionMatch[1].trim();
        const input = inputMatch[1].trim();

        let observation = "";
        if (action === "calculator") {
          observation = await calculatorTool.invoke({ expression: input });
        } else if (action === "get_time") {
          observation = await currentTimeTool.invoke({});
        } else if (action.startsWith("convert")) {
          const parts = input.split(",").map(p => p.trim());
          observation = await unitConverterTool.invoke({
            value: parseFloat(parts[0]),
            from_unit: parts[1],
            to_unit: parts[2],
          });
        }

        history += `\nObservation: ${observation}\n`;
      } else {
        // No action - extract final answer
        const finalMatch = text.match(/Final Answer: (.+)/s);
        if (finalMatch) return finalMatch[1].trim();
        return text;
      }

      iteration++;
    }

    return "Max iterations reached";
  }

  const reactResult = await reactAgent("What is 144 + 256? Also convert 100km to miles.");
  console.log("ReAct result:", reactResult);
}

ollamaAgentsDemo().catch(console.error);
```

---

## 5. Local RAG with Ollama

```typescript
// src/ollama/03-local-rag.ts
import * as dotenv from 'dotenv';
dotenv.config();

import { ChatOllama, OllamaEmbeddings } from "@langchain/ollama";
import { MemoryVectorStore } from "langchain/vectorstores/memory";
import { RecursiveCharacterTextSplitter } from "langchain/text_splitter";
import { TextLoader } from "langchain/document_loaders/fs/text";
import { ChatPromptTemplate } from "@langchain/core/prompts";
import { StringOutputParser } from "@langchain/core/output_parsers";
import { RunnableMap, RunnablePassthrough, RunnableLambda } from "@langchain/core/runnables";
import { Document } from "@langchain/core/documents";
import * as fs from 'fs/promises';

/**
 * 100% LOCAL RAG Pipeline:
 * - Ollama for LLM inference
 * - Ollama for embeddings
 * - MemoryVectorStore (or pgvector) for storage
 * - No API keys needed!
 * - All data stays on your machine
 *
 * Great for: sensitive documents, offline use, cost-free development
 */

async function localRAGDemo() {
  console.log("🏠 Building fully local RAG pipeline...\n");

  // ─── Setup Models ──────────────────────────────────────────

  const llm = new ChatOllama({
    model: "llama3.2",
    baseUrl: "http://localhost:11434",
    temperature: 0,
    numCtx: 4096,
  });

  // Use nomic-embed-text for embeddings (pull it first)
  // ollama pull nomic-embed-text
  const embeddings = new OllamaEmbeddings({
    model: "nomic-embed-text",
    baseUrl: "http://localhost:11434",
  });

  // ─── Create Sample Documents ──────────────────────────────

  await fs.mkdir('data/local-rag', { recursive: true });

  await fs.writeFile('data/local-rag/company-policy.txt', `
ACME CORPORATION - INTERNAL POLICY DOCUMENT
Last Updated: 2024

REMOTE WORK POLICY
Employees may work remotely up to 3 days per week.
Remote work requires manager approval for new employees in their first 90 days.
Core hours are 10 AM to 3 PM in the employee's local timezone.

VACATION POLICY
Full-time employees receive 15 days PTO per year.
Vacation days accrue at 1.25 days per month.
Unused vacation can be carried over up to 5 days to the next year.
Vacation requests must be submitted at least 2 weeks in advance.

EXPENSE POLICY
Business expenses under $50 require a receipt only.
Expenses between $50-500 require manager approval within 5 business days.
Expenses over $500 require VP approval and must be pre-approved.
Reimbursements are processed within 30 days.

EQUIPMENT POLICY
Employees receive a laptop, monitor, keyboard, and mouse.
Home office equipment allowance: $500 one-time for new employees.
Equipment must be returned upon separation from the company.
  `);

  await fs.writeFile('data/local-rag/technical-docs.txt', `
ACME TECH STACK DOCUMENTATION

BACKEND SERVICES
Primary language: TypeScript/Node.js
Database: PostgreSQL 16 with pgvector
Cache: Redis 7
Message Queue: RabbitMQ
Authentication: JWT with refresh tokens, 24hr access / 30 day refresh

API STANDARDS
All APIs follow REST conventions
Rate limiting: 1000 requests/minute per API key
API versioning: URL-based (v1, v2)
Error format: { error: string, code: string, details?: object }

DEPLOYMENT
Container orchestration: Kubernetes
CI/CD: GitHub Actions
Environments: dev, staging, production
Deployment strategy: Blue-green deployments
Infrastructure: AWS (us-east-1 primary, eu-west-1 secondary)

MONITORING
APM: Datadog
Logging: ELK Stack
Alerting: PagerDuty for P0/P1, email for P2
SLA: 99.9% uptime for production services
  `);

  // ─── Build Vector Store ───────────────────────────────────

  const loader1 = new TextLoader('data/local-rag/company-policy.txt');
  const loader2 = new TextLoader('data/local-rag/technical-docs.txt');

  const [policyDocs, techDocs] = await Promise.all([
    loader1.load(),
    loader2.load(),
  ]);

  const allDocs = [...policyDocs, ...techDocs];

  const splitter = new RecursiveCharacterTextSplitter({
    chunkSize: 400,
    chunkOverlap: 80,
  });

  const chunks = await splitter.splitDocuments(allDocs);
  console.log(`📄 Created ${chunks.length} chunks from ${allDocs.length} documents`);

  console.log("🔢 Generating local embeddings (this may take a moment)...");
  const vectorStore = await MemoryVectorStore.fromDocuments(chunks, embeddings);
  console.log("✅ Vector store ready\n");

  // ─── Build RAG Chain ─────────────────────────────────────

  const retriever = vectorStore.asRetriever({ k: 4 });

  const ragPrompt = ChatPromptTemplate.fromMessages([
    ["system", `You are a helpful company assistant. Answer questions based ONLY on the
provided context. If the answer isn't in the context, say "I don't have that information
in my knowledge base." Be concise and specific.

Context:
{context}`],
    ["human", "{question}"],
  ]);

  const ragChain = RunnableMap.from({
    context: retriever.pipe(
      new RunnableLambda({
        func: (docs: Document[]) =>
          docs.map((d, i) => `[${i + 1}] ${d.pageContent}`).join('\n\n'),
      })
    ),
    question: new RunnablePassthrough(),
  })
    .pipe(ragPrompt)
    .pipe(llm)
    .pipe(new StringOutputParser());

  // ─── Test Questions ───────────────────────────────────────

  const questions = [
    "How many vacation days do employees get?",
    "What are the remote work rules?",
    "What is the expense approval limit for managers?",
    "What database does the company use?",
    "What is the API rate limit?",
    "What are core working hours?",
    "What is the company's primary cloud provider?",
  ];

  console.log("=".repeat(60));
  console.log("LOCAL RAG Q&A (100% offline, no API keys)");
  console.log("=".repeat(60));

  for (const question of questions) {
    console.log(`\nQ: ${question}`);
    const answer = await ragChain.invoke({ question });
    console.log(`A: ${answer}`);
  }
}

localRAGDemo().catch(console.error);
```

---

## 6. Model Selection Guide

```typescript
// src/ollama/04-model-selection.ts

/**
 * OLLAMA MODEL SELECTION GUIDE
 * ─────────────────────────────────────────────────────────────────
 *
 * For Learning/Development (any machine):
 * ┌─────────────────┬──────────┬──────────────────────────────────┐
 * │ Model           │ Size     │ Best For                         │
 * ├─────────────────┼──────────┼──────────────────────────────────┤
 * │ llama3.2:1b     │ 800MB    │ Very fast testing, simple tasks  │
 * │ llama3.2        │ 2GB      │ General development, good quality│
 * │ phi3.5          │ 2.2GB    │ Instruction following, reasoning │
 * │ gemma2:2b       │ 1.6GB    │ Quick responses, low RAM         │
 * └─────────────────┴──────────┴──────────────────────────────────┘
 *
 * For Code Generation:
 * ┌─────────────────┬──────────┬──────────────────────────────────┐
 * │ codellama:7b    │ 4GB      │ General code generation          │
 * │ deepseek-coder  │ 4GB      │ Excellent code quality           │
 * │ qwen2.5-coder   │ 4GB      │ Best multilingual code           │
 * └─────────────────┴──────────┴──────────────────────────────────┘
 *
 * For Production Quality (requires 8GB+ RAM):
 * ┌─────────────────┬──────────┬──────────────────────────────────┐
 * │ llama3.1:8b     │ 5GB      │ Best tool calling support        │
 * │ mistral:7b      │ 4GB      │ Instruction following, agents    │
 * │ qwen2.5:7b      │ 5GB      │ Multilingual, tools              │
 * └─────────────────┴──────────┴──────────────────────────────────┘
 *
 * For Embeddings:
 * ┌─────────────────────┬────────┬──────────────────────────────┐
 * │ nomic-embed-text    │ 274MB  │ Best quality, 768 dimensions  │
 * │ mxbai-embed-large   │ 670MB  │ Higher quality, 1024 dims     │
 * │ all-minilm          │ 45MB   │ Fastest, 384 dimensions       │
 * └─────────────────────┴────────┴──────────────────────────────┘
 */

import { ChatOllama } from "@langchain/ollama";
import { ChatOpenAI } from "@langchain/openai";

// Factory pattern for swappable LLM backends
type LLMBackend = "openai" | "ollama-fast" | "ollama-quality" | "ollama-code";

function createLLM(backend: LLMBackend, options: { temperature?: number } = {}) {
  const temp = options.temperature ?? 0;

  switch (backend) {
    case "openai":
      return new ChatOpenAI({ model: "gpt-4o-mini", temperature: temp });

    case "ollama-fast":
      return new ChatOllama({
        model: "llama3.2:1b",
        baseUrl: "http://localhost:11434",
        temperature: temp,
      });

    case "ollama-quality":
      return new ChatOllama({
        model: "llama3.2",
        baseUrl: "http://localhost:11434",
        temperature: temp,
        numCtx: 8192,
      });

    case "ollama-code":
      return new ChatOllama({
        model: "deepseek-coder:6.7b",
        baseUrl: "http://localhost:11434",
        temperature: 0,
      });

    default:
      throw new Error(`Unknown backend: ${backend}`);
  }
}

// Usage: easily swap between local and cloud
async function modelSelectionDemo() {
  const backend: LLMBackend = process.env.USE_LOCAL === "true"
    ? "ollama-quality"
    : "openai";

  console.log(`Using backend: ${backend}`);
  const llm = createLLM(backend, { temperature: 0 });

  const response = await llm.invoke("What is TypeScript in one sentence?");
  console.log("Response:", response.content);
}

export { createLLM, modelSelectionDemo };
```

---

## 7. Ollama + LangGraph Multi-Agent

```typescript
// src/ollama/05-ollama-langgraph.ts
import * as dotenv from 'dotenv';
dotenv.config();

import { ChatOllama, OllamaEmbeddings } from "@langchain/ollama";
import { Annotation, END, START, StateGraph } from "@langchain/langgraph";
import { MemorySaver } from "@langchain/langgraph";
import { MemoryVectorStore } from "langchain/vectorstores/memory";
import { ChatPromptTemplate } from "@langchain/core/prompts";
import { StringOutputParser } from "@langchain/core/output_parsers";
import { Document } from "@langchain/core/documents";
import { z } from "zod";

/**
 * 100% Local Multi-Agent System using LangGraph + Ollama
 *
 * Flow:
 * Query → [Router] → [Code Agent | Research Agent] → [Reviewer] → Response
 */

const LocalAgentState = Annotation.Root({
  query: Annotation<string>({ reducer: (_, u) => u, default: () => "" }),
  agent_type: Annotation<string>({ reducer: (_, u) => u, default: () => "" }),
  draft: Annotation<string>({ reducer: (_, u) => u, default: () => "" }),
  reviewed: Annotation<string>({ reducer: (_, u) => u, default: () => "" }),
  iterations: Annotation<number>({ reducer: (c, u) => c + u, default: () => 0 }),
});

type LocalStateType = typeof LocalAgentState.State;

async function ollamaLangGraphDemo() {
  // Use different models for different tasks
  const fastLlm = new ChatOllama({ model: "llama3.2:1b", baseUrl: "http://localhost:11434", temperature: 0 });
  const qualityLlm = new ChatOllama({ model: "llama3.2", baseUrl: "http://localhost:11434", temperature: 0.3 });

  const routeSchema = z.object({
    agent_type: z.enum(["code", "explanation", "analysis"]),
    reasoning: z.string(),
  });

  // Router uses fast/small model
  async function routerNode(state: LocalStateType): Promise<Partial<LocalStateType>> {
    console.log("\n🔀 Router (using fast local model)...");

    // Small models may struggle with structured output
    // Use a simple classification approach instead
    const response = await fastLlm.invoke(
      `Classify this query into EXACTLY one word: code, explanation, or analysis.

      Query: "${state.query}"

      Respond with ONLY the single word classification:`
    );

    const classification = (response.content as string).toLowerCase().trim();
    let agentType = "explanation"; // default
    if (classification.includes("code")) agentType = "code";
    else if (classification.includes("analysis")) agentType = "analysis";

    console.log(`  → Routed to: ${agentType}`);
    return { agent_type: agentType };
  }

  // Code agent uses code-specific model
  async function codeAgentNode(state: LocalStateType): Promise<Partial<LocalStateType>> {
    console.log("\n💻 Code Agent...");

    const draft = await ChatPromptTemplate.fromMessages([
      ["system", `You are an expert TypeScript developer. Write clean, typed, well-commented code.
      Always include: proper TypeScript types, error handling, and a usage example.`],
      ["human", state.query],
    ])
      .pipe(qualityLlm)
      .pipe(new StringOutputParser())
      .invoke({});

    return { draft, iterations: 1 };
  }

  // Explanation agent
  async function explanationAgentNode(state: LocalStateType): Promise<Partial<LocalStateType>> {
    console.log("\n📚 Explanation Agent...");

    const draft = await ChatPromptTemplate.fromMessages([
      ["system", `You are a technical educator. Explain concepts clearly.
      Use: simple language, concrete examples, analogies where helpful.
      Structure: brief definition, key concepts, example, summary.`],
      ["human", state.query],
    ])
      .pipe(qualityLlm)
      .pipe(new StringOutputParser())
      .invoke({});

    return { draft, iterations: 1 };
  }

  // Analysis agent
  async function analysisAgentNode(state: LocalStateType): Promise<Partial<LocalStateType>> {
    console.log("\n🔬 Analysis Agent...");

    const draft = await ChatPromptTemplate.fromMessages([
      ["system", `You are an analytical expert. Provide structured analysis.
      Include: key factors, pros/cons, patterns, recommendations.`],
      ["human", state.query],
    ])
      .pipe(qualityLlm)
      .pipe(new StringOutputParser())
      .invoke({});

    return { draft, iterations: 1 };
  }

  // Reviewer uses quality model
  async function reviewerNode(state: LocalStateType): Promise<Partial<LocalStateType>> {
    console.log("\n✅ Reviewer...");

    const reviewed = await ChatPromptTemplate.fromMessages([
      ["system", `You are a quality reviewer. Improve the draft response.
      Check for: accuracy, completeness, clarity, practical value.
      Make it better but keep the same format. Output the improved version only.`],
      ["human", `Original query: ${state.query}\n\nDraft response:\n${state.draft}\n\nImproved version:`],
    ])
      .pipe(qualityLlm)
      .pipe(new StringOutputParser())
      .invoke({});

    return { reviewed };
  }

  // Routing function
  function routeToAgent(state: LocalStateType): "code_agent" | "explanation_agent" | "analysis_agent" {
    switch (state.agent_type) {
      case "code": return "code_agent";
      case "analysis": return "analysis_agent";
      default: return "explanation_agent";
    }
  }

  // Build graph
  const workflow = new StateGraph(LocalAgentState)
    .addNode("router", routerNode)
    .addNode("code_agent", codeAgentNode)
    .addNode("explanation_agent", explanationAgentNode)
    .addNode("analysis_agent", analysisAgentNode)
    .addNode("reviewer", reviewerNode)
    .addEdge(START, "router")
    .addConditionalEdges("router", routeToAgent, {
      code_agent: "code_agent",
      explanation_agent: "explanation_agent",
      analysis_agent: "analysis_agent",
    })
    .addEdge("code_agent", "reviewer")
    .addEdge("explanation_agent", "reviewer")
    .addEdge("analysis_agent", "reviewer")
    .addEdge("reviewer", END);

  const graph = workflow.compile({ checkpointer: new MemorySaver() });

  console.log("=".repeat(60));
  console.log("100% LOCAL MULTI-AGENT SYSTEM");
  console.log("=".repeat(60));

  const queries = [
    "How do I implement memoization in TypeScript?",
    "What is the difference between Docker and a virtual machine?",
    "Analyze the tradeoffs between SQL and NoSQL databases",
  ];

  for (const query of queries) {
    console.log(`\n${"─".repeat(50)}`);
    console.log(`Query: "${query}"`);
    console.log("─".repeat(50));

    const result = await graph.invoke(
      { query },
      { configurable: { thread_id: `local-${Date.now()}` } }
    );

    console.log(`\nFinal Response:\n${result.reviewed.substring(0, 300)}...`);
  }
}

ollamaLangGraphDemo().catch(console.error);
```

---

## 8. Key Takeaways

- **Ollama** runs LLMs locally - same API as OpenAI but free and private
- **Model selection matters**: Different models excel at different tasks
- **Tool calling** works with llama3.1/3.2, mistral, qwen2.5 - not all models
- **Embeddings** work with `nomic-embed-text` - optimized for semantic search
- **Local RAG** is fully possible: Ollama + OllamaEmbeddings + MemoryVectorStore
- **Swappable backends**: Design with interfaces so you can use Ollama in dev, OpenAI in prod
- **LangGraph** works identically with Ollama as with any other LLM

---

## Next Steps
→ Proceed to `15-weaviate-vector-db.md`
```

---

## File 17: `15-weaviate-vector-db.md`

```markdown
# Module 15: Weaviate - Open-Source Vector Database

## Learning Objectives
- Understand Weaviate's architecture and unique features
- Set up Weaviate locally with Docker
- Integrate Weaviate with LangChain
- Use Weaviate's GraphQL API
- Build hybrid search (vector + keyword)
- Implement multi-tenancy

---

## 1. What is Weaviate and How Does It Compare?

```
┌─────────────────────────────────────────────────────────────────┐
│                    VECTOR DATABASE LANDSCAPE                     │
├────────────────┬───────────────────────────────────────────────┤
│ Database       │ Key Characteristics                           │
├────────────────┼───────────────────────────────────────────────┤
│ Weaviate       │ Open source, GraphQL, hybrid search,          │
│                │ built-in vectorization, multi-tenancy         │
│                │ Can vectorize automatically via modules        │
├────────────────┼───────────────────────────────────────────────┤
│ pgvector       │ Extension for PostgreSQL, SQL + vectors,      │
│                │ best when you already use PostgreSQL           │
├────────────────┼───────────────────────────────────────────────┤
│ Pinecone       │ Managed cloud only, simplest API,             │
│                │ best for pure vector search at scale          │
├────────────────┼───────────────────────────────────────────────┤
│ Chroma         │ Lightweight, embedded, great for dev/testing  │
├────────────────┼───────────────────────────────────────────────┤
│ Qdrant         │ Open source, Rust-based, high performance      │
└────────────────┴───────────────────────────────────────────────┘
```

### Weaviate's Unique Features

```
┌─────────────────────────────────────────────────────────────┐
│                   WEAVIATE ARCHITECTURE                      │
│                                                             │
│  ┌──────────────────┐    ┌─────────────────────────────┐   │
│  │   Your App       │    │      Weaviate Modules       │   │
│  │   (LangChain)    │    │                             │   │
│  └────────┬─────────┘    │  text2vec-openai            │   │
│           │ GraphQL/REST │  text2vec-ollama (local!)   │   │
│           ▼              │  text2vec-huggingface       │   │
│  ┌─────────────────────┐ │  ref2vec (cross-reference)  │   │
│  │   Weaviate Core     │ │  generative-openai          │   │
│  │                     │ │  qna-openai                 │   │
│  │  - Schema           │ └─────────────────────────────┘   │
│  │  - HNSW Index       │                                   │
│  │  - BM25 Index       │  ← Hybrid: vector + keyword       │
│  │  - GraphQL API      │                                   │
│  │  - Multi-tenancy    │                                   │
│  └─────────────────────┘                                   │
│           │                                                 │
│           ▼                                                 │
│  Persistent Storage (local disk or cloud)                   │
└─────────────────────────────────────────────────────────────┘
```

---

## 2. Setup with Docker

```yaml
# docker-compose.yml - add to existing
services:
  weaviate:
    image: cr.weaviate.io/semitechnologies/weaviate:1.27.0
    ports:
      - "8080:8080"     # REST/GraphQL API
      - "50051:50051"   # gRPC (for newer clients)
    volumes:
      - weaviate_data:/var/lib/weaviate
    environment:
      # Authentication (disabled for development)
      AUTHENTICATION_ANONYMOUS_ACCESS_ENABLED: "true"
      # Persistence
      PERSISTENCE_DATA_PATH: "/var/lib/weaviate"
      # Default vectorizer (none = you provide vectors)
      DEFAULT_VECTORIZER_MODULE: "none"
      # Enabled modules
      ENABLE_MODULES: "text2vec-openai,text2vec-ollama,generative-openai"
      # Cluster
      CLUSTER_HOSTNAME: "node1"
      # OpenAI key (if using text2vec-openai module)
      OPENAI_APIKEY: "${OPENAI_API_KEY}"

volumes:
  weaviate_data:
```

```bash
# Start Weaviate
docker-compose up -d weaviate

# Verify it's running
curl http://localhost:8080/v1/meta | python3 -m json.tool

# Install client
npm install weaviate-client @langchain/weaviate
```

---

## 3. Weaviate Core Concepts

```typescript
// src/weaviate/01-core-concepts.ts
import weaviate, { WeaviateClient, vectorizer, generative } from "weaviate-client";

/**
 * Weaviate Core Concepts:
 *
 * 1. COLLECTION (formerly "Class"):
 *    - Like a table in SQL or an index in Pinecone
 *    - Has a schema (properties with types)
 *    - Has a vectorizer configuration
 *
 * 2. OBJECT:
 *    - Like a row in SQL
 *    - Has properties (fields)
 *    - Has a vector (embedding)
 *    - Has a UUID
 *
 * 3. PROPERTY:
 *    - Like a column in SQL
 *    - Types: text, int, number, boolean, date, uuid, object
 *
 * 4. TENANT:
 *    - For multi-tenant applications
 *    - Each tenant gets isolated data
 */

async function coreConceptsDemo() {
  // Connect to Weaviate
  const client: WeaviateClient = await weaviate.connectToLocal({
    host: "localhost",
    port: 8080,
  });

  // ─── Check Connection ─────────────────────────────────────

  const isReady = await client.isReady();
  console.log("Weaviate ready:", isReady);

  const meta = await client.getMeta();
  console.log("Weaviate version:", meta.version);

  // ─── Create a Collection ──────────────────────────────────
  console.log("\n=== Creating Collection ===");

  // Delete if exists (for clean demo)
  const collections = client.collections;

  try {
    await collections.delete("Article");
  } catch { /* doesn't exist yet */ }

  const articleCollection = await collections.create({
    name: "Article",
    description: "A collection of articles",

    // Properties (schema)
    properties: [
      {
        name: "title",
        dataType: weaviate.configure.dataType.TEXT,
        description: "Article title",
        // Tokenization affects keyword search
        tokenization: weaviate.configure.tokenization.WORD,
      },
      {
        name: "content",
        dataType: weaviate.configure.dataType.TEXT,
        description: "Article body content",
      },
      {
        name: "author",
        dataType: weaviate.configure.dataType.TEXT,
        description: "Article author",
      },
      {
        name: "category",
        dataType: weaviate.configure.dataType.TEXT,
        description: "Article category",
      },
      {
        name: "published_date",
        dataType: weaviate.configure.dataType.DATE,
        description: "Publication date",
      },
      {
        name: "view_count",
        dataType: weaviate.configure.dataType.INT,
        description: "Number of views",
      },
    ],

    // Vectorizer: "none" means we provide our own vectors
    // Alternative: use text2vec-openai for automatic vectorization
    vectorizers: vectorizer.none(),

    // HNSW index configuration
    vectorIndexConfig: weaviate.configure.vectorIndex.hnsw({
      distanceMetric: weaviate.configure.vectorDistances.COSINE,
      efConstruction: 128,    // Higher = better quality, slower build
      maxConnections: 64,     // Higher = better recall, more memory
      ef: -1,                 // -1 = auto
    }),
  });

  console.log("✅ Collection 'Article' created");

  // ─── Insert Objects ───────────────────────────────────────
  console.log("\n=== Inserting Objects ===");

  const articles = articleCollection.data;

  // Single insert with pre-computed vector
  // In practice, compute this with OpenAI/Ollama embeddings
  const mockVector = Array(1536).fill(0).map(() => Math.random() - 0.5);

  const uuid1 = await articles.insert({
    properties: {
      title: "Introduction to Vector Databases",
      content: "Vector databases store embeddings for semantic similarity search...",
      author: "Jane Smith",
      category: "Technology",
      published_date: new Date("2024-01-15").toISOString(),
      view_count: 1500,
    },
    vectors: mockVector,
  });

  console.log("Inserted article:", uuid1);

  // Batch insert (more efficient for large datasets)
  const batchArticles = [
    {
      properties: {
        title: "LangChain Tutorial for Beginners",
        content: "LangChain is a framework for building LLM applications...",
        author: "John Doe",
        category: "AI",
        published_date: new Date("2024-02-01").toISOString(),
        view_count: 5000,
      },
      vectors: Array(1536).fill(0).map(() => Math.random() - 0.5),
    },
    {
      properties: {
        title: "PostgreSQL Performance Tuning",
        content: "Optimizing PostgreSQL queries for better performance...",
        author: "Alice Johnson",
        category: "Database",
        published_date: new Date("2024-01-20").toISOString(),
        view_count: 2300,
      },
      vectors: Array(1536).fill(0).map(() => Math.random() - 0.5),
    },
  ];

  const batchResult = await articles.insertMany(batchArticles);
  console.log("Batch inserted:", batchResult.uuids?.length ?? 0, "objects");

  // ─── Query Objects ────────────────────────────────────────
  console.log("\n=== Querying Objects ===");

  // Get by ID
  const articleById = await articleCollection.query.fetchObjectById(uuid1);
  console.log("Found by ID:", articleById?.properties.title);

  // Fetch all
  const allArticles = await articleCollection.query.fetchObjects({ limit: 10 });
  console.log("Total objects:", allArticles.objects.length);

  client.close();
}

coreConceptsDemo().catch(console.error);
```

---

## 4. Search Types in Weaviate

```typescript
// src/weaviate/02-search-types.ts
import * as dotenv from 'dotenv';
dotenv.config();

import weaviate, { WeaviateClient } from "weaviate-client";
import { OpenAIEmbeddings } from "@langchain/openai";

async function searchTypesDemo() {
  const client: WeaviateClient = await weaviate.connectToLocal();
  const embeddings = new OpenAIEmbeddings({ model: "text-embedding-3-small" });

  // Ensure collection exists with real embeddings
  try { await client.collections.delete("Document"); } catch {}

  const docCollection = await client.collections.create({
    name: "Document",
    properties: [
      { name: "content", dataType: weaviate.configure.dataType.TEXT },
      { name: "title", dataType: weaviate.configure.dataType.TEXT },
      { name: "category", dataType: weaviate.configure.dataType.TEXT },
    ],
    vectorizers: weaviate.configure.vectorizer.none(),
  });

  // Add documents with real embeddings
  const documents = [
    { title: "LangChain Guide", content: "LangChain is a framework for LLM applications", category: "ai" },
    { title: "PostgreSQL Intro", content: "PostgreSQL is a powerful relational database system", category: "database" },
    { title: "React Tutorial", content: "React is a JavaScript library for building UIs", category: "frontend" },
    { title: "LangGraph Overview", content: "LangGraph enables stateful multi-agent workflows", category: "ai" },
    { title: "Docker Basics", content: "Docker containerizes applications for consistent deployment", category: "devops" },
    { title: "TypeScript Guide", content: "TypeScript adds static typing to JavaScript", category: "language" },
  ];

  console.log("Indexing documents...");
  const embeddingVectors = await embeddings.embedDocuments(
    documents.map(d => `${d.title}: ${d.content}`)
  );

  await docCollection.data.insertMany(
    documents.map((doc, i) => ({
      properties: doc,
      vectors: embeddingVectors[i],
    }))
  );
  console.log("✅ Indexed", documents.length, "documents\n");

  // ─── 1. Vector Search (Semantic) ──────────────────────────
  console.log("=== 1. Vector Search (Semantic) ===");

  const queryVector = await embeddings.embedQuery("machine learning frameworks");

  const vectorResults = await docCollection.query.nearVector(queryVector, {
    limit: 3,
    returnProperties: ["title", "content", "category"],
    returnMetadata: { distance: true, score: true },
  });

  console.log("Query: 'machine learning frameworks'");
  vectorResults.objects.forEach((obj, i) => {
    console.log(`  ${i + 1}. [${obj.properties.category}] ${obj.properties.title}`);
    console.log(`     Distance: ${obj.metadata?.distance?.toFixed(4)}`);
  });

  // ─── 2. BM25 Keyword Search ───────────────────────────────
  console.log("\n=== 2. BM25 Keyword Search ===");

  const keywordResults = await docCollection.query.bm25("PostgreSQL database", {
    limit: 3,
    returnProperties: ["title", "content"],
    returnMetadata: { score: true },
  });

  console.log("Query: 'PostgreSQL database'");
  keywordResults.objects.forEach((obj, i) => {
    console.log(`  ${i + 1}. ${obj.properties.title}`);
    console.log(`     BM25 Score: ${obj.metadata?.score?.toFixed(4)}`);
  });

  // ─── 3. Hybrid Search (Vector + Keyword) ──────────────────
  console.log("\n=== 3. Hybrid Search (Best of Both Worlds) ===");

  const hybridResults = await docCollection.query.hybrid(
    "JavaScript framework for UI",  // The text query
    {
      limit: 3,
      alpha: 0.75,    // 0 = pure BM25, 1 = pure vector, 0.75 = 75% vector
      vector: await embeddings.embedQuery("JavaScript framework for UI"),
      returnProperties: ["title", "content", "category"],
      returnMetadata: { score: true },
      // Fusion algorithm: "rankedFusion" or "relativeScoreFusion"
      fusionType: weaviate.configure.vectorIndex.quantizer.bq(),
    }
  );

  console.log("Hybrid query: 'JavaScript framework for UI'");
  hybridResults.objects.forEach((obj, i) => {
    console.log(`  ${i + 1}. [${obj.properties.category}] ${obj.properties.title}`);
    console.log(`     Hybrid Score: ${obj.metadata?.score?.toFixed(4)}`);
  });

  // ─── 4. Filtered Search ───────────────────────────────────
  console.log("\n=== 4. Filtered Search ===");

  const { Filter } = await import("weaviate-client");

  const filteredResults = await docCollection.query.nearVector(
    await embeddings.embedQuery("programming"),
    {
      limit: 5,
      filters: Filter.byProperty("category").equal("ai"),  // Only AI articles
      returnProperties: ["title", "category"],
    }
  );

  console.log("Query: 'programming' filtered to category='ai'");
  filteredResults.objects.forEach((obj, i) => {
    console.log(`  ${i + 1}. [${obj.properties.category}] ${obj.properties.title}`);
  });

  // ─── 5. Generative Search (RAG built into Weaviate) ───────
  console.log("\n=== 5. Generative Search (Built-in RAG) ===");
  // Note: Requires generative-openai module enabled in Weaviate
  // and OpenAI key set in Weaviate config

  try {
    const { generative } = await import("weaviate-client");
    const genCollection = client.collections.get("Document");

    const genResults = await docCollection.generate.nearVector(
      await embeddings.embedQuery("LLM frameworks"),
      {
        singlePrompt: "Summarize what {title} is about based on: {content}",
        limit: 2,
        returnProperties: ["title", "content"],
      }
    );

    console.log("Generative search results:");
    genResults.objects.forEach((obj, i) => {
      console.log(`  ${i + 1}. ${obj.properties.title}`);
      console.log(`     Generated: ${obj.generated?.substring(0, 100)}...`);
    });
  } catch {
    console.log("  (Generative search requires generative-openai module)");
  }

  client.close();
}

searchTypesDemo().catch(console.error);
```

---

## 5. LangChain + Weaviate Integration

```typescript
// src/weaviate/03-langchain-integration.ts
import * as dotenv from 'dotenv';
dotenv.config();

import { WeaviateStore } from "@langchain/weaviate";
import { OpenAIEmbeddings, ChatOpenAI } from "@langchain/openai";
import { ChatOllama, OllamaEmbeddings } from "@langchain/ollama";
import { Document } from "@langchain/core/documents";
import { ChatPromptTemplate } from "@langchain/core/prompts";
import { StringOutputParser } from "@langchain/core/output_parsers";
import { RunnableMap, RunnablePassthrough, RunnableLambda } from "@langchain/core/runnables";
import { RecursiveCharacterTextSplitter } from "langchain/text_splitter";
import weaviate, { WeaviateClient } from "weaviate-client";

async function langchainWeaviateDemo() {
  const client: WeaviateClient = await weaviate.connectToLocal();

  // Choose: OpenAI embeddings or local Ollama embeddings
  const useLocal = process.env.USE_LOCAL === "true";

  const embeddings = useLocal
    ? new OllamaEmbeddings({ model: "nomic-embed-text", baseUrl: "http://localhost:11434" })
    : new OpenAIEmbeddings({ model: "text-embedding-3-small" });

  const llm = useLocal
    ? new ChatOllama({ model: "llama3.2", baseUrl: "http://localhost:11434", temperature: 0 })
    : new ChatOpenAI({ model: "gpt-4o-mini", temperature: 0 });

  // ─── 1. Create WeaviateStore ──────────────────────────────
  console.log("=== 1. Setting up Weaviate Vector Store ===\n");

  // Clean up
  try { await client.collections.delete("LangChainDocs"); } catch {}

  const documents = [
    new Document({
      pageContent: "LangChain is a framework for developing applications powered by language models. It enables applications that are context-aware and reason.",
      metadata: { source: "langchain-docs", type: "overview" },
    }),
    new Document({
      pageContent: "LangGraph is built on top of LangChain and adds stateful, multi-actor applications using graphs. Nodes are functions, edges are connections.",
      metadata: { source: "langgraph-docs", type: "overview" },
    }),
    new Document({
      pageContent: "LangSmith is a platform for debugging, testing, evaluating, and monitoring LLM applications. It provides traces for every LLM call.",
      metadata: { source: "langsmith-docs", type: "overview" },
    }),
    new Document({
      pageContent: "Weaviate is an open-source vector database that supports hybrid search combining vector similarity with BM25 keyword search.",
      metadata: { source: "weaviate-docs", type: "overview" },
    }),
    new Document({
      pageContent: "Ollama allows you to run large language models locally on your machine. It provides an OpenAI-compatible API.",
      metadata: { source: "ollama-docs", type: "overview" },
    }),
    new Document({
      pageContent: "RAG (Retrieval-Augmented Generation) combines document retrieval with LLM generation to answer questions from your own data.",
      metadata: { source: "rag-docs", type: "concept" },
    }),
  ];

  // Create WeaviateStore from documents
  const vectorStore = await WeaviateStore.fromDocuments(
    documents,
    embeddings,
    {
      client,
      indexName: "LangChainDocs",     // Collection name in Weaviate
      textKey: "text",                  // Property name for content
      metadataKeys: ["source", "type"], // Properties to include from metadata
    }
  );

  console.log("✅ WeaviateStore created with", documents.length, "documents");

  // ─── 2. Standard Similarity Search ───────────────────────
  console.log("\n=== 2. Similarity Search ===");

  const results = await vectorStore.similaritySearch("vector databases", 3);
  console.log("Query: 'vector databases'");
  results.forEach((doc, i) => {
    console.log(`  ${i + 1}. [${doc.metadata.source}] ${doc.pageContent.substring(0, 80)}...`);
  });

  // ─── 3. Similarity Search with Score ─────────────────────
  console.log("\n=== 3. With Scores ===");

  const withScores = await vectorStore.similaritySearchWithScore("building agents", 3);
  withScores.forEach(([doc, score]) => {
    console.log(`  Score ${score.toFixed(4)}: ${doc.pageContent.substring(0, 70)}...`);
  });

  // ─── 4. Filtered Search ───────────────────────────────────
  console.log("\n=== 4. Filtered Search ===");

  const filtered = await vectorStore.similaritySearch(
    "framework",
    3,
    { type: "overview" }  // Metadata filter
  );
  console.log("Filtered to type='overview':");
  filtered.forEach(doc => {
    console.log(`  [${doc.metadata.type}] ${doc.pageContent.substring(0, 60)}...`);
  });

  // ─── 5. Use as Retriever in RAG Chain ────────────────────
  console.log("\n=== 5. RAG Chain with Weaviate ===");

  const retriever = vectorStore.asRetriever({
    k: 3,
    searchType: "similarity",
  });

  const ragChain = RunnableMap.from({
    context: retriever.pipe(
      new RunnableLambda({
        func: (docs: Document[]) =>
          docs.map(d => `[${d.metadata.source}]\n${d.pageContent}`).join('\n\n---\n\n'),
      })
    ),
    question: new RunnablePassthrough(),
  })
    .pipe(
      ChatPromptTemplate.fromMessages([
        ["system", "Answer based on context. Be concise.\n\nContext:\n{context}"],
        ["human", "{question}"],
      ])
    )
    .pipe(llm)
    .pipe(new StringOutputParser());

  const questions = [
    "What is LangGraph and how does it relate to LangChain?",
    "How does Weaviate differ from other vector databases?",
    "What is RAG and why is it useful?",
  ];

  for (const q of questions) {
    console.log(`\nQ: ${q}`);
    const answer = await ragChain.invoke({ question: q });
    console.log(`A: ${answer}`);
  }

  client.close();
}

langchainWeaviateDemo().catch(console.error);
```

---

## 6. Multi-Tenancy in Weaviate

```typescript
// src/weaviate/04-multi-tenancy.ts
import * as dotenv from 'dotenv';
dotenv.config();

import weaviate, { WeaviateClient } from "weaviate-client";
import { OpenAIEmbeddings } from "@langchain/openai";

/**
 * Multi-tenancy: Isolate data for different users/organizations
 *
 * Use case: SaaS app where each customer gets their own data
 * Each tenant's data is physically separated in Weaviate
 *
 * Benefits:
 * - Data isolation (tenant A cannot see tenant B's data)
 * - Per-tenant backup/restore
 * - Performance isolation
 */

async function multiTenancyDemo() {
  const client: WeaviateClient = await weaviate.connectToLocal();
  const embeddings = new OpenAIEmbeddings({ model: "text-embedding-3-small" });

  // ─── 1. Create Multi-Tenant Collection ───────────────────
  try { await client.collections.delete("CustomerDoc"); } catch {}

  const collection = await client.collections.create({
    name: "CustomerDoc",
    properties: [
      { name: "content", dataType: weaviate.configure.dataType.TEXT },
      { name: "doc_type", dataType: weaviate.configure.dataType.TEXT },
    ],
    vectorizers: weaviate.configure.vectorizer.none(),
    // Enable multi-tenancy!
    multiTenancy: weaviate.configure.multiTenancy({ enabled: true }),
  });

  console.log("✅ Multi-tenant collection created");

  // ─── 2. Create Tenants ────────────────────────────────────
  await collection.tenants.create([
    { name: "tenant-company-a", activityStatus: "HOT" },  // Active
    { name: "tenant-company-b", activityStatus: "HOT" },  // Active
    { name: "tenant-company-c", activityStatus: "COLD" }, // Archived (disk only)
  ]);

  console.log("✅ Tenants created: company-a, company-b, company-c");

  // ─── 3. Insert Tenant-Specific Data ───────────────────────
  const companyAData = [
    "Company A uses React for frontend development",
    "Company A's API is built with Node.js and Express",
    "Company A has 500 employees across 3 offices",
  ];

  const companyBData = [
    "Company B specializes in machine learning consultancy",
    "Company B uses Python and PyTorch for AI development",
    "Company B has 50 employees, fully remote",
  ];

  // Insert for tenant A
  const tenantA = collection.withTenant("tenant-company-a");
  const aEmbeddings = await embeddings.embedDocuments(companyAData);
  await tenantA.data.insertMany(
    companyAData.map((content, i) => ({
      properties: { content, doc_type: "company_info" },
      vectors: aEmbeddings[i],
    }))
  );

  // Insert for tenant B
  const tenantB = collection.withTenant("tenant-company-b");
  const bEmbeddings = await embeddings.embedDocuments(companyBData);
  await tenantB.data.insertMany(
    companyBData.map((content, i) => ({
      properties: { content, doc_type: "company_info" },
      vectors: bEmbeddings[i],
    }))
  );

  console.log("✅ Data inserted for each tenant");

  // ─── 4. Tenant-Isolated Queries ───────────────────────────
  console.log("\n=== Tenant-Isolated Queries ===");

  const queryVector = await embeddings.embedQuery("technology and development");

  // Query tenant A - only sees Company A's data
  const aResults = await tenantA.query.nearVector(queryVector, {
    limit: 3,
    returnProperties: ["content"],
  });

  console.log("\nTenant A query results (should only see Company A data):");
  aResults.objects.forEach(obj => {
    console.log(`  - ${obj.properties.content}`);
  });

  // Query tenant B - only sees Company B's data
  const bResults = await tenantB.query.nearVector(queryVector, {
    limit: 3,
    returnProperties: ["content"],
  });

  console.log("\nTenant B query results (should only see Company B data):");
  bResults.objects.forEach(obj => {
    console.log(`  - ${obj.properties.content}`);
  });

  // ─── 5. Tenant Management ─────────────────────────────────
  console.log("\n=== Tenant Management ===");

  const allTenants = await collection.tenants.getByNames([
    "tenant-company-a",
    "tenant-company-b",
  ]);

  console.log("Active tenants:");
  Object.entries(allTenants).forEach(([name, tenant]) => {
    console.log(`  ${name}: ${tenant.activityStatus}`);
  });

  // Deactivate a tenant (move to cold storage)
  await collection.tenants.update([
    { name: "tenant-company-a", activityStatus: "COLD" }
  ]);
  console.log("Company A moved to cold storage");

  client.close();
}

multiTenancyDemo().catch(console.error);
```

---

## 7. Key Takeaways

- **Weaviate** is the most feature-rich open-source vector database
- **Hybrid search** (vector + BM25) outperforms either alone in most cases
- **Alpha parameter**: Tune the balance between semantic and keyword matching
- **Collections** are Weaviate's equivalent of tables with built-in vector indexing
- **Multi-tenancy** is essential for production SaaS applications
- **Generative search** makes RAG a first-class feature in Weaviate
- LangChain's `WeaviateStore` provides the same interface as any other vector store

---

## Next Steps
→ Proceed to `16-huggingface-integration.md`
```

---

## File 18: `16-huggingface-integration.md`

```markdown
# Module 16: Hugging Face Integration

## Learning Objectives
- Understand the Hugging Face ecosystem
- Use Hugging Face Inference API with LangChain
- Run models locally with Transformers.js
- Use Hugging Face embeddings
- Fine-tune and use custom models
- Integrate with LangChain and LangGraph

---

## 1. The Hugging Face Ecosystem

```
┌─────────────────────────────────────────────────────────────────┐
│                    HUGGING FACE ECOSYSTEM                        │
│                                                                  │
│  ┌────────────────┐  ┌────────────────┐  ┌───────────────────┐  │
│  │  Model Hub     │  │   Datasets     │  │    Spaces         │  │
│  │                │  │                │  │                   │  │
│  │ 500k+ models   │  │ 50k+ datasets  │  │ Deploy demos      │  │
│  │ LLMs           │  │ Text           │  │ Gradio apps       │  │
│  │ Embeddings     │  │ Images         │  │ Streamlit apps    │  │
│  │ Vision         │  │ Audio          │  │                   │  │
│  │ Audio          │  │ Multimodal     │  │                   │  │
│  └────────────────┘  └────────────────┘  └───────────────────┘  │
│                                                                  │
│  ┌────────────────────────────────────────────────────────────┐  │
│  │                   Inference Options                        │  │
│  │                                                            │  │
│  │  1. Inference API (cloud, free tier available)             │  │
│  │  2. Inference Endpoints (dedicated cloud deployment)       │  │
│  │  3. Local via Transformers.js (browser/Node.js)            │  │
│  │  4. Local via Python + transformers library                │  │
│  └────────────────────────────────────────────────────────────┘  │
│                                                                  │
│  ┌────────────────────────────────────────────────────────────┐  │
│  │         Integration with LangChain                        │  │
│  │                                                            │  │
│  │  @langchain/community/llms/huggingface_inference           │  │
│  │  @langchain/community/embeddings/huggingface_inference     │  │
│  │  @xenova/transformers (local, in-process)                  │  │
│  └────────────────────────────────────────────────────────────┘  │
└─────────────────────────────────────────────────────────────────┘
```

---

## 2. Setup

```bash
# Hugging Face packages
npm install @huggingface/inference
npm install @langchain/community

# For local inference in Node.js (no Python required!)
npm install @xenova/transformers

# Get your HF token from: https://huggingface.co/settings/tokens
# Add to .env:
# HUGGINGFACEHUB_API_TOKEN=hf_xxxxxxxxxxxxx
```

---

## 3. Hugging Face Inference API

```typescript
// src/huggingface/01-inference-api.ts
import * as dotenv from 'dotenv';
dotenv.config();

import { HfInference } from "@huggingface/inference";
import { HuggingFaceInference } from "@langchain/community/llms/huggingface_inference";
import { HuggingFaceInferenceEmbeddings } from "@langchain/community/embeddings/huggingface_inference";
import { ChatPromptTemplate } from "@langchain/core/prompts";
import { StringOutputParser } from "@langchain/core/output_parsers";

async function hfInferenceAPIDemo() {
  const hfToken = process.env.HUGGINGFACEHUB_API_TOKEN!;

  // ─── 1. Direct HF Inference Client ───────────────────────
  console.log("=== 1. Direct Hugging Face Inference ===\n");

  const hf = new HfInference(hfToken);

  // Text generation
  const textResult = await hf.textGeneration({
    model: "mistralai/Mistral-7B-Instruct-v0.3",
    inputs: "<s>[INST] What is LangChain in one sentence? [/INST]",
    parameters: {
      max_new_tokens: 100,
      temperature: 0.7,
      return_full_text: false,
    },
  });
  console.log("Text generation:", textResult.generated_text);

  // Chat completion (OpenAI-compatible interface)
  const chatResult = await hf.chatCompletion({
    model: "meta-llama/Meta-Llama-3-8B-Instruct",
    messages: [
      { role: "user", content: "What is vector search?" }
    ],
    max_tokens: 150,
  });
  console.log("\nChat completion:", chatResult.choices[0].message.content);

  // Embeddings
  const embResult = await hf.featureExtraction({
    model: "sentence-transformers/all-MiniLM-L6-v2",
    inputs: "What is machine learning?",
  });
  const embedding = embResult as number[];
  console.log("\nEmbedding dimensions:", embedding.length);

  // ─── 2. LangChain HF Integration ─────────────────────────
  console.log("\n=== 2. LangChain Integration ===\n");

  // LLM via HuggingFaceInference
  const hfLlm = new HuggingFaceInference({
    model: "mistralai/Mistral-7B-Instruct-v0.3",
    apiKey: hfToken,
    temperature: 0.7,
    maxTokens: 200,
  });

  const chain = ChatPromptTemplate.fromMessages([
    ["human", "Explain {topic} in simple terms:"],
  ])
    .pipe(hfLlm)
    .pipe(new StringOutputParser());

  const result = await chain.invoke({ topic: "neural networks" });
  console.log("LangChain + HF:", result.substring(0, 200) + "...");

  // ─── 3. HF Embeddings in LangChain ───────────────────────
  console.log("\n=== 3. HF Embeddings ===\n");

  const hfEmbeddings = new HuggingFaceInferenceEmbeddings({
    apiKey: hfToken,
    model: "sentence-transformers/all-MiniLM-L6-v2",
    // Free tier model - great for development
  });

  const queryEmb = await hfEmbeddings.embedQuery("What is vector search?");
  console.log("HF embedding dimensions:", queryEmb.length);

  const docEmbs = await hfEmbeddings.embedDocuments([
    "Vector search finds similar items",
    "Machine learning uses data to learn",
    "Python is a programming language",
  ]);
  console.log("Document embeddings count:", docEmbs.length);

  // ─── 4. Popular Models Reference ─────────────────────────
  console.log("\n=== 4. Popular HF Models ===");

  const popularModels = {
    "Text Generation": [
      "mistralai/Mistral-7B-Instruct-v0.3",    // Great instruction following
      "meta-llama/Meta-Llama-3-8B-Instruct",   // Meta's latest
      "google/gemma-2-2b-it",                   // Google, small and fast
      "Qwen/Qwen2.5-7B-Instruct",              // Alibaba, multilingual
    ],
    "Embeddings": [
      "sentence-transformers/all-MiniLM-L6-v2",    // Fast, 384 dims
      "sentence-transformers/all-mpnet-base-v2",    // Better quality, 768 dims
      "BAAI/bge-m3",                               // Best multilingual
      "thenlper/gte-large",                        // High quality, 1024 dims
    ],
    "Code Generation": [
      "bigcode/starcoder2-7b",                     // Strong code model
      "deepseek-ai/deepseek-coder-6.7b-instruct",  // Excellent code
      "codellama/CodeLlama-7b-Instruct-hf",        // Meta code model
    ],
  };

  Object.entries(popularModels).forEach(([category, models]) => {
    console.log(`\n${category}:`);
    models.forEach(m => console.log(`  - ${m}`));
  });
}

hfInferenceAPIDemo().catch(console.error);
```

---

## 4. Local Inference with Transformers.js

```typescript
// src/huggingface/02-local-transformers.ts

/**
 * Transformers.js runs HuggingFace models IN PROCESS
 * No Ollama needed! No Python needed!
 * Models download automatically on first use.
 *
 * Great for:
 * - Embeddings (very fast)
 * - Classification
 * - NER (Named Entity Recognition)
 * - Sentiment analysis
 * - Smaller generative models
 */

// Dynamic import required for Transformers.js
async function localTransformersDemo() {
  const { pipeline, env } = await import("@xenova/transformers");

  // Set model cache directory
  env.cacheDir = "./models-cache";

  // ─── 1. Embeddings (Most Common Use Case) ─────────────────
  console.log("=== 1. Local Embeddings (no API key needed!) ===\n");
  console.log("Downloading model on first run (cached after)...");

  const embedder = await pipeline(
    "feature-extraction",
    "Xenova/all-MiniLM-L6-v2",  // 23MB model - downloads automatically!
    { quantized: true }           // Quantized = smaller, faster
  );

  const sentences = [
    "Machine learning is a subset of AI",
    "Neural networks are inspired by the brain",
    "Python is great for data science",
    "TypeScript adds types to JavaScript",
  ];

  const outputs = await Promise.all(
    sentences.map(s => embedder(s, { pooling: "mean", normalize: true }))
  );

  // Convert to arrays
  const embeddings = outputs.map(o => Array.from(o.data) as number[]);
  console.log("Embedding shape:", embeddings.length, "x", embeddings[0].length);

  // Compute similarities
  function dotProduct(a: number[], b: number[]): number {
    return a.reduce((sum, val, i) => sum + val * b[i], 0);
  }

  console.log("\nSimilarities with 'Machine learning is a subset of AI':");
  sentences.slice(1).forEach((s, i) => {
    const sim = dotProduct(embeddings[0], embeddings[i + 1]);
    const bar = "█".repeat(Math.round(sim * 20));
    console.log(`  ${bar} ${sim.toFixed(3)} - "${s}"`);
  });

  // ─── 2. Text Classification ───────────────────────────────
  console.log("\n=== 2. Sentiment Analysis (Local) ===\n");

  const classifier = await pipeline(
    "sentiment-analysis",
    "Xenova/distilbert-base-uncased-finetuned-sst-2-english"
  );

  const texts = [
    "I love using LangChain for building AI applications!",
    "This documentation is very confusing and unclear.",
    "The weather is okay today.",
    "LangGraph makes complex workflows surprisingly simple.",
  ];

  for (const text of texts) {
    const result = await classifier(text) as any[];
    const top = result[0];
    console.log(`"${text.substring(0, 50)}..."`);
    console.log(`  → ${top.label}: ${(top.score * 100).toFixed(1)}%\n`);
  }

  // ─── 3. Named Entity Recognition ─────────────────────────
  console.log("=== 3. Named Entity Recognition (Local) ===\n");

  const ner = await pipeline(
    "token-classification",
    "Xenova/bert-base-NER",
    { aggregation_strategy: "simple" }
  );

  const nerText = "Apple CEO Tim Cook announced new products in San Francisco on Monday.";
  const entities = await ner(nerText) as any[];

  console.log(`Text: "${nerText}"`);
  console.log("\nEntities found:");
  entities.forEach((entity: any) => {
    console.log(`  [${entity.entity_group}] "${entity.word}" (score: ${entity.score.toFixed(3)})`);
  });

  // ─── 4. Zero-Shot Classification ─────────────────────────
  console.log("\n=== 4. Zero-Shot Classification (Local) ===\n");

  const zeroShot = await pipeline(
    "zero-shot-classification",
    "Xenova/bart-large-mnli"
  );

  const sequence = "I need to fix this TypeScript compilation error in my React component";
  const candidateLabels = ["bug report", "feature request", "question", "documentation"];

  const classification = await zeroShot(sequence, candidateLabels) as any;

  console.log(`Text: "${sequence}"`);
  console.log("\nClassification scores:");
  classification.labels.forEach((label: string, i: number) => {
    const bar = "█".repeat(Math.round(classification.scores[i] * 20));
    console.log(`  ${bar} ${(classification.scores[i] * 100).toFixed(1)}% - ${label}`);
  });

  // ─── 5. Text Generation (Small Models) ───────────────────
  console.log("\n=== 5. Local Text Generation ===\n");
  console.log("Note: Small local models have limited quality.\n");
  console.log("For better local generation, use Ollama instead.\n");

  // This downloads a ~500MB model
  const generator = await pipeline(
    "text2text-generation",
    "Xenova/LaMini-Flan-T5-783M"
  );

  const genResult = await generator(
    "Summarize: LangChain is a framework for building LLM applications that provides tools for chains, agents, and memory.",
    { max_new_tokens: 100 }
  ) as any[];

  console.log("Generated:", genResult[0].generated_text);
}

localTransformersDemo().catch(console.error);
```

---

## 5. LangChain + Transformers.js Custom Embeddings

```typescript
// src/huggingface/03-custom-embeddings.ts
import * as dotenv from 'dotenv';
dotenv.config();

import { Embeddings } from "@langchain/core/embeddings";
import { MemoryVectorStore } from "langchain/vectorstores/memory";
import { Document } from "@langchain/core/documents";
import { createReactAgent } from "@langchain/langgraph/prebuilt";
import { MemorySaver } from "@langchain/langgraph";
import { ChatOllama } from "@langchain/ollama";
import { ChatOpenAI } from "@langchain/openai";
import { tool } from "@langchain/core/tools";
import { HumanMessage } from "@langchain/core/messages";
import { z } from "zod";

/**
 * Custom Embeddings class wrapping Transformers.js
 * This enables 100% free, local embeddings that work with
 * any LangChain vector store.
 */

class TransformersEmbeddings extends Embeddings {
  private model: string;
  private pipeline: any = null;

  constructor(model: string = "Xenova/all-MiniLM-L6-v2") {
    super({});
    this.model = model;
  }

  async init() {
    if (!this.pipeline) {
      const { pipeline, env } = await import("@xenova/transformers");
      env.cacheDir = "./models-cache";
      this.pipeline = await pipeline("feature-extraction", this.model, {
        quantized: true,
      });
    }
  }

  async embedDocuments(texts: string[]): Promise<number[][]> {
    await this.init();
    const results = await Promise.all(texts.map(t => this.embedQuery(t)));
    return results;
  }

  async embedQuery(text: string): Promise<number[]> {
    await this.init();
    const output = await this.pipeline(text, {
      pooling: "mean",
      normalize: true,
    });
    return Array.from(output.data) as number[];
  }
}

async function customEmbeddingsDemo() {
  console.log("🏠 100% Free & Local RAG with Custom Embeddings\n");

  // Use free local embeddings
  const embeddings = new TransformersEmbeddings();

  // Use local LLM (Ollama) or cloud
  const llm = process.env.USE_LOCAL === "true"
    ? new ChatOllama({ model: "llama3.2", baseUrl: "http://localhost:11434", temperature: 0 })
    : new ChatOpenAI({ model: "gpt-4o-mini", temperature: 0 });

  console.log("Initializing embeddings model...");

  const documents = [
    new Document({ pageContent: "Transformers.js brings Hugging Face models to JavaScript", metadata: { lib: "transformers" } }),
    new Document({ pageContent: "LangChain provides abstractions for building LLM applications", metadata: { lib: "langchain" } }),
    new Document({ pageContent: "Ollama runs large language models locally on your machine", metadata: { lib: "ollama" } }),
    new Document({ pageContent: "Weaviate is an open-source vector database with hybrid search", metadata: { lib: "weaviate" } }),
    new Document({ pageContent: "LangGraph enables stateful multi-agent graph workflows", metadata: { lib: "langgraph" } }),
  ];

  console.log("Building vector store with local embeddings...");
  const vectorStore = await MemoryVectorStore.fromDocuments(documents, embeddings);
  console.log("✅ Vector store ready (no API calls made!)\n");

  // Create a RAG tool for an agent
  const ragTool = tool(
    async ({ query }: { query: string }) => {
      const results = await vectorStore.similaritySearch(query, 2);
      return results.map(d => d.pageContent).join("\n");
    },
    {
      name: "search_knowledge_base",
      description: "Search the knowledge base for information about AI libraries",
      schema: z.object({
        query: z.string().describe("Search query"),
      }),
    }
  );

  const agent = createReactAgent({
    llm,
    tools: [ragTool],
    checkpointSaver: new MemorySaver(),
    stateModifier: "Answer questions using the knowledge base tool. Be concise.",
  });

  const questions = [
    "What does Transformers.js do?",
    "How does LangGraph relate to LangChain?",
    "What makes Weaviate special?",
  ];

  console.log("=== Q&A with Local Embeddings Agent ===\n");

  for (const q of questions) {
    console.log(`Q: ${q}`);
    const result = await agent.invoke(
      { messages: [new HumanMessage(q)] },
      { configurable: { thread_id: `hf-demo-${Date.now()}` } }
    );
    console.log(`A: ${result.messages[result.messages.length - 1].content}\n`);
  }
}

customEmbeddingsDemo().catch(console.error);
```

---

## 6. Hugging Face + LangGraph Workflow

```typescript
// src/huggingface/04-hf-langgraph.ts
import * as dotenv from 'dotenv';
dotenv.config();

import { Annotation, END, START, StateGraph } from "@langchain/langgraph";
import { HuggingFaceInferenceEmbeddings } from "@langchain/community/embeddings/huggingface_inference";
import { MemoryVectorStore } from "langchain/vectorstores/memory";
import { ChatOpenAI } from "@langchain/openai";
import { ChatOllama } from "@langchain/ollama";
import { Document } from "@langchain/core/documents";
import { z } from "zod";

/**
 * LangGraph workflow that uses:
 * - HuggingFace for free embeddings
 * - HuggingFace for classification/sentiment
 * - OpenAI or Ollama for generation
 *
 * This is a common production pattern:
 * Use cheap/free models for classification, routing
 * Use expensive models only for generation
 */

const TriageState = Annotation.Root({
  input: Annotation<string>({ reducer: (_, u) => u, default: () => "" }),
  sentiment: Annotation<string>({ reducer: (_, u) => u, default: () => "" }),
  category: Annotation<string>({ reducer: (_, u) => u, default: () => "" }),
  entities: Annotation<string[]>({ reducer: (_, u) => u, default: () => [] }),
  relevant_docs: Annotation<string[]>({ reducer: (_, u) => u, default: () => [] }),
  response: Annotation<string>({ reducer: (_, u) => u, default: () => "" }),
  priority: Annotation<string>({ reducer: (_, u) => u, default: () => "normal" }),
});

type TriageStateType = typeof TriageState.State;

async function hfLangGraphDemo() {
  // Free HF embeddings
  const embeddings = new HuggingFaceInferenceEmbeddings({
    apiKey: process.env.HUGGINGFACEHUB_API_TOKEN,
    model: "sentence-transformers/all-MiniLM-L6-v2",
  });

  // OR use local Transformers.js (completely free)
  // const embeddings = new TransformersEmbeddings();

  // Generation LLM
  const llm = new ChatOpenAI({ model: "gpt-4o-mini", temperature: 0.3 });

  // Build knowledge base
  const kbDocs = [
    new Document({ pageContent: "Refund policy: Refunds accepted within 30 days with receipt", metadata: { type: "policy" } }),
    new Document({ pageContent: "Shipping: Standard 5-7 days, Express 1-2 days for premium members", metadata: { type: "shipping" } }),
    new Document({ pageContent: "Technical support: Available 9-5 EST Mon-Fri via chat or email", metadata: { type: "support" } }),
  ];

  const vectorStore = await MemoryVectorStore.fromDocuments(kbDocs, embeddings);

  // ─── Nodes ────────────────────────────────────────────────

  async function analysisNode(state: TriageStateType): Promise<Partial<TriageStateType>> {
    console.log("\n🔍 Analysis (using HF local models)...");

    // Use local Transformers.js for classification
    try {
      const { pipeline, env } = await import("@xenova/transformers");
      env.cacheDir = "./models-cache";

      // Sentiment analysis (free, local)
      const sentimentPipeline = await pipeline(
        "sentiment-analysis",
        "Xenova/distilbert-base-uncased-finetuned-sst-2-english"
      );
      const sentimentResult = await sentimentPipeline(state.input) as any[];
      const sentiment = sentimentResult[0].label.toLowerCase();
      console.log(`  Sentiment: ${sentiment}`);

      // Zero-shot classification (free, local)
      const classifierPipeline = await pipeline(
        "zero-shot-classification",
        "Xenova/bart-large-mnli"
      );
      const classResult = await classifierPipeline(
        state.input,
        ["refund request", "technical issue", "shipping inquiry", "general question"]
      ) as any;

      const category = classResult.labels[0];
      console.log(`  Category: ${category}`);

      // Priority based on sentiment
      const priority = sentiment === "negative" ? "high" : "normal";

      return { sentiment, category, priority };
    } catch {
      // Fallback to LLM classification if local models fail
      const classLlm = llm.withStructuredOutput(
        z.object({
          sentiment: z.enum(["positive", "negative", "neutral"]),
          category: z.string(),
          priority: z.enum(["high", "normal", "low"]),
        })
      );

      const analysis = await classLlm.invoke(
        `Analyze this customer message:
        "${state.input}"

        Classify the sentiment, category, and priority.`
      );

      return analysis;
    }
  }

  async function retrievalNode(state: TriageStateType): Promise<Partial<TriageStateType>> {
    console.log("\n📚 Retrieval (HF embeddings)...");

    const results = await vectorStore.similaritySearch(
      `${state.category}: ${state.input}`,
      2
    );

    const docs = results.map(d => d.pageContent);
    console.log(`  Found ${docs.length} relevant docs`);

    return { relevant_docs: docs };
  }

  async function responseNode(state: TriageStateType): Promise<Partial<TriageStateType>> {
    console.log("\n💬 Generating response (generation LLM)...");

    const context = state.relevant_docs.join("\n");
    const priorityNote = state.priority === "high"
      ? "This is HIGH PRIORITY - be extra helpful and empathetic."
      : "";

    const response = await llm.invoke(
      `You are a customer service agent. ${priorityNote}

      Customer message: ${state.input}
      Sentiment: ${state.sentiment}
      Category: ${state.category}

      Relevant information:
      ${context}

      Write a helpful, professional response:`
    );

    return { response: response.content as string };
  }

  // ─── Build Graph ──────────────────────────────────────────

  const workflow = new StateGraph(TriageState)
    .addNode("analysis", analysisNode)
    .addNode("retrieval", retrievalNode)
    .addNode("response", responseNode)
    .addEdge(START, "analysis")
    .addEdge("analysis", "retrieval")
    .addEdge("retrieval", "response")
    .addEdge("response", END);

  const graph = workflow.compile();

  // ─── Test ─────────────────────────────────────────────────

  console.log("=".repeat(60));
  console.log("HF + LANGGRAPH CUSTOMER SERVICE TRIAGE");
  console.log("=".repeat(60));

  const customerMessages = [
    "I ordered 2 weeks ago and still haven't received my package!",
    "Could you explain how express shipping works?",
    "I need a refund for my recent purchase, the product was defective.",
  ];

  for (const message of customerMessages) {
    console.log(`\n${"─".repeat(50)}`);
    console.log(`Customer: "${message}"`);

    const result = await graph.invoke({ input: message });

    console.log(`Priority: ${result.priority.toUpperCase()}`);
    console.log(`Category: ${result.category}`);
    console.log(`Response: ${result.response.substring(0, 200)}...`);
  }
}

hfLangGraphDemo().catch(console.error);
```

---

## 7. Full Ecosystem Integration Map

```typescript
// src/huggingface/05-ecosystem-map.ts

/**
 * COMPLETE ECOSYSTEM INTEGRATION MAP
 * ─────────────────────────────────────────────────────────────────
 *
 * LLM PROVIDERS (ranked by use case):
 *
 * For PRODUCTION (cloud):
 *   OpenAI GPT-4o      → Best quality, function calling, vision
 *   Anthropic Claude   → Long context, nuanced reasoning, safety
 *   Google Gemini      → Multimodal, Google integrations
 *
 * For COST OPTIMIZATION (cloud):
 *   OpenAI GPT-4o-mini    → 10x cheaper than GPT-4, still great
 *   Anthropic Haiku        → Fast, cheap, good quality
 *   HuggingFace Inference  → Free tier available for many models
 *
 * For PRIVACY / LOCAL:
 *   Ollama              → Best DX, any model, easy setup
 *   Transformers.js     → In-process, no server needed
 *   LM Studio           → GUI for local models
 *
 * EMBEDDING MODELS (ranked by use case):
 *
 * For QUALITY:
 *   text-embedding-3-large (OpenAI)      → Best quality, 3072 dims
 *   BAAI/bge-m3 (HuggingFace)           → Best open-source
 *
 * For COST:
 *   text-embedding-3-small (OpenAI)      → Great quality, cheap
 *   sentence-transformers/all-MiniLM-L6-v2 → Free, fast, decent
 *
 * For LOCAL/FREE:
 *   nomic-embed-text (Ollama)             → Best local option
 *   all-MiniLM-L6-v2 (Transformers.js)   → In-process, 23MB
 *
 * VECTOR DATABASES:
 *
 * Dev/Testing:          MemoryVectorStore (no setup)
 * Postgres users:       pgvector (SQL + vectors)
 * Feature-rich:         Weaviate (hybrid, multi-tenant)
 * Managed cloud:        Pinecone (simplest API, scales)
 * Lightweight:          Chroma (great for local dev)
 *
 * DECISION GUIDE:
 * ─────────────────────────────────────────────────────────────────
 *
 * Q: Do I need 100% local/private?
 *   Yes → Ollama + nomic-embed-text + pgvector/Weaviate
 *   No  → OpenAI/Anthropic + text-embedding-3-small + pgvector
 *
 * Q: What's my primary vector DB need?
 *   SQL integration      → pgvector
 *   Hybrid search        → Weaviate
 *   Managed/simple       → Pinecone
 *   Multi-tenant SaaS    → Weaviate
 *   Prototype            → MemoryVectorStore
 *
 * Q: What kind of agents am I building?
 *   Simple, fast         → createReactAgent (Deep Agents)
 *   Complex routing      → LangGraph + Supervisor
 *   Multi-step planning  → LangGraph Plan-and-Execute
 *   Quality-critical     → LangGraph + Reflection
 *
 * Q: How do I route between cheap/expensive models?
 *   → Use HuggingFace/Transformers.js for classification
 *   → Route to GPT-4o only for complex generation
 *   → Use Ollama for dev, cloud for production
 */

export const ECOSYSTEM_GUIDE = {
  llms: {
    bestQuality: "gpt-4o",
    bestValue: "gpt-4o-mini",
    bestLocal: "ollama:llama3.2",
    bestFree: "huggingface:mistral-7b-instruct",
  },
  embeddings: {
    bestQuality: "text-embedding-3-large",
    bestValue: "text-embedding-3-small",
    bestLocal: "ollama:nomic-embed-text",
    bestFree: "transformers:all-MiniLM-L6-v2",
  },
  vectorDbs: {
    development: "MemoryVectorStore",
    postgresUsers: "pgvector",
    featureRich: "Weaviate",
    managed: "Pinecone",
  },
  agentFrameworks: {
    simple: "createReactAgent (Deep Agents)",
    complex: "LangGraph StateGraph",
    multiAgent: "LangGraph Supervisor",
  },
};
```

---

## 8. Key Takeaways

- **HuggingFace** has 500k+ free models for every NLP task
- **Inference API** gives cloud access with a free tier
- **Transformers.js** runs models IN PROCESS - no server, no API key
- **Use HF for classification tasks** (cheap/free) and cloud LLMs for generation
- **Custom Embeddings class** lets you plug any embedding model into LangChain
- **Smart routing**: Use small local models to route to appropriate expensive models
- **LangGraph integration** is seamless - HF models work anywhere LangChain does

---

## Next Steps
→ Proceed to `17-complete-stack-integration.md`
```

---

## File 19: `17-complete-stack-integration.md`

```markdown
# Module 17: Complete Stack Integration

## The Full Picture: Everything Connected

```
┌─────────────────────────────────────────────────────────────────────┐
│                    COMPLETE AI STACK                                 │
│                                                                      │
│  ┌──────────────────────────────────────────────────────────────┐   │
│  │                    YOUR APPLICATION                          │   │
│  │                                                              │   │
│  │   REST API / WebSocket / CLI                                 │   │
│  └──────────────────────────┬───────────────────────────────────┘   │
│                             │                                        │
│  ┌──────────────────────────▼───────────────────────────────────┐   │
│  │               LANGGRAPH ORCHESTRATION LAYER                  │   │
│  │                                                              │   │
│  │  ┌─────────────┐  ┌─────────────┐  ┌─────────────────────┐  │   │
│  │  │  Agentic    │  │  Multi-     │  │  Human-in-          │  │   │
│  │  │  Workflows  │  │  Agent      │  │  the-Loop           │  │   │
│  │  │  (Patterns) │  │  Systems    │  │  Checkpointing      │  │   │
│  │  └─────────────┘  └─────────────┘  └─────────────────────┘  │   │
│  └──────────────────────────┬───────────────────────────────────┘   │
│                             │                                        │
│  ┌──────────────────────────▼───────────────────────────────────┐   │
│  │                    LLM LAYER                                 │   │
│  │                                                              │   │
│  │  OpenAI/Anthropic ◄──Router──► Ollama ◄──► HuggingFace      │   │
│  │  (Cloud, quality)  (free HF)   (local)      (free, classify) │   │
│  └──────────────────────────┬───────────────────────────────────┘   │
│                             │                                        │
│  ┌──────────────────────────▼───────────────────────────────────┐   │
│  │                    DATA LAYER                                │   │
│  │                                                              │   │
│  │  ┌────────────┐  ┌────────────┐  ┌──────────┐  ┌────────┐  │   │
│  │  │  Weaviate  │  │  pgvector  │  │  Redis   │  │  S3    │  │   │
│  │  │ (hybrid    │  │ (SQL +     │  │ (cache,  │  │ (docs, │  │   │
│  │  │  search,   │  │  vectors,  │  │  session)│  │  files)│  │   │
│  │  │  multi-    │  │  memory)   │  │          │  │        │  │   │
│  │  │  tenant)   │  │            │  │          │  │        │  │   │
│  │  └────────────┘  └────────────┘  └──────────┘  └────────┘  │   │
│  └──────────────────────────┬───────────────────────────────────┘   │
│                             │                                        │
│  ┌──────────────────────────▼───────────────────────────────────┐   │
│  │                 OBSERVABILITY (LANGSMITH)                    │   │
│  │  Traces │ Evaluation │ Monitoring │ Feedback                 │   │
│  └──────────────────────────────────────────────────────────────┘   │
└─────────────────────────────────────────────────────────────────────┘
```

---

## Complete Multi-Tool Agent

```typescript
// src/integration/complete-agent.ts
import * as dotenv from 'dotenv';
dotenv.config();

import { Annotation, END, START, StateGraph } from "@langchain/langgraph";
import { PostgresSaver } from "@langchain/langgraph-checkpoint-postgres";
import { ChatOpenAI, OpenAIEmbeddings } from "@langchain/openai";
import { ChatOllama, OllamaEmbeddings } from "@langchain/ollama";
import { WeaviateStore } from "@langchain/weaviate";
import { TavilySearchResults } from "@langchain/community/tools/tavily_search";
import { ToolNode } from "@langchain/langgraph/prebuilt";
import { HumanMessage, AIMessage, BaseMessage } from "@langchain/core/messages";
import { tool } from "@langchain/core/tools";
import { Pool } from "pg";
import weaviate from "weaviate-client";
import { z } from "zod";
import { traceable } from "langsmith/traceable";

/**
 * Complete stack agent that uses:
 * - LangGraph for orchestration
 * - OpenAI or Ollama for LLM
 * - Weaviate for vector search
 * - Tavily for web search
 * - PostgreSQL for memory/checkpointing
 * - LangSmith for observability
 * - HuggingFace for free classification
 */

async function buildCompleteAgent() {
  // ─── Initialize all services ──────────────────────────────

  const pool = new Pool({ connectionString: process.env.DATABASE_URL });
  const weaviateClient = await weaviate.connectToLocal();

  const useLocal = process.env.USE_LOCAL === "true";

  const llm = useLocal
    ? new ChatOllama({ model: "llama3.2", baseUrl: "http://localhost:11434", temperature: 0 })
    : new ChatOpenAI({ model: "gpt-4o-mini", temperature: 0 });

  const embeddings = useLocal
    ? new OllamaEmbeddings({ model: "nomic-embed-text", baseUrl: "http://localhost:11434" })
    : new OpenAIEmbeddings({ model: "text-embedding-3-small" });

  // Setup vector store
  const vectorStore = await WeaviateStore.fromExistingIndex(embeddings, {
    client: weaviateClient,
    indexName: "KnowledgeBase",
    textKey: "text",
    metadataKeys: ["source"],
  }).catch(async () => {
    // Create if doesn't exist
    return WeaviateStore.fromDocuments([], embeddings, {
      client: weaviateClient,
      indexName: "KnowledgeBase",
      textKey: "text",
    });
  });

  // Setup PostgreSQL checkpointer
  const checkpointer = PostgresSaver.fromConnString(process.env.DATABASE_URL!);
  await checkpointer.setup();

  // ─── Build Tools ──────────────────────────────────────────

  const searchTool = new TavilySearchResults({ maxResults: 3, searchDepth: "advanced" });

  const kbSearchTool = tool(
    async ({ query }: { query: string }) => {
      const results = await vectorStore.similaritySearch(query, 3);
      if (!results.length) return "No results in knowledge base";
      return results.map(d => `[${d.metadata.source}]: ${d.pageContent}`).join('\n\n');
    },
    {
      name: "search_knowledge_base",
      description: "Search the internal knowledge base for stored information",
      schema: z.object({ query: z.string() }),
    }
  );

  const addToKbTool = tool(
    async ({ content, source }: { content: string; source: string }) => {
      const { Document } = await import("@langchain/core/documents");
      await vectorStore.addDocuments([
        new Document({ pageContent: content, metadata: { source } })
      ]);
      return `Saved to knowledge base: ${source}`;
    },
    {
      name: "save_to_knowledge_base",
      description: "Save important information to the knowledge base",
      schema: z.object({
        content: z.string(),
        source: z.string(),
      }),
    }
  );

  // ─── Build State and Graph ────────────────────────────────

  const AgentState = Annotation.Root({
    messages: Annotation<BaseMessage[]>({
      reducer: (curr, update) => [...curr, ...update],
      default: () => [],
    }),
  });

  const allTools = [searchTool, kbSearchTool, addToKbTool];
  const llmWithTools = llm.bindTools(allTools);

  const agentNode = traceable(
    async (state: typeof AgentState.State) => {
      const response = await llmWithTools.invoke(state.messages);
      return { messages: [response] };
    },
    { name: "agent_node" }
  );

  const toolNode = new ToolNode(allTools);

  function routeToTools(state: typeof AgentState.State) {
    const lastMsg = state.messages[state.messages.length - 1] as AIMessage;
    return lastMsg.tool_calls?.length ? "tools" : END;
  }

  const workflow = new StateGraph(AgentState)
    .addNode("agent", agentNode)
    .addNode("tools", toolNode)
    .addEdge(START, "agent")
    .addConditionalEdges("agent", routeToTools)
    .addEdge("tools", "agent");

  const graph = workflow.compile({ checkpointer });

  // ─── Return usable interface ──────────────────────────────

  return {
    async chat(message: string, userId: string, sessionId: string) {
      const config = {
        configurable: { thread_id: `${userId}:${sessionId}` },
      };

      const result = await graph.invoke(
        { messages: [new HumanMessage(message)] },
        config
      );

      return result.messages[result.messages.length - 1].content as string;
    },

    async addKnowledge(content: string, source: string) {
      const { Document } = await import("@langchain/core/documents");
      await vectorStore.addDocuments([
        new Document({ pageContent: content, metadata: { source } })
      ]);
      return `Added to knowledge base: ${source}`;
    },

    async close() {
      await pool.end();
      weaviateClient.close();
    },
  };
}

async function main() {
  console.log("🚀 Complete Stack Agent Starting...\n");

  const agent = await buildCompleteAgent();

  // Seed some knowledge
  await agent.addKnowledge(
    "Our API rate limit is 1000 requests per minute per user",
    "api-docs"
  );
  await agent.addKnowledge(
    "TypeScript strict mode is enabled by default in our projects",
    "dev-standards"
  );

  // Multi-turn conversation
  const userId = "user-001";
  const sessionId = "session-001";

  const messages = [
    "What is our API rate limit?",
    "Can you search for the latest LangChain version online?",
    "Save this to the knowledge base: Our deployment pipeline uses GitHub Actions with blue-green deployments",
  ];

  console.log("=".repeat(60));
  console.log("COMPLETE STACK AGENT DEMO");
  console.log("=".repeat(60));

  for (const msg of messages) {
    console.log(`\nUser: ${msg}`);
    const response = await agent.chat(msg, userId, sessionId);
    console.log(`Agent: ${response.substring(0, 200)}...`);
  }

  await agent.close();
}

main().catch(console.error);
```

---

## Complete Stack Decision Guide

```
START HERE: What are you building?
│
├── PROTOTYPE / LEARNING
│   LLM: OpenAI GPT-4o-mini
│   Embeddings: text-embedding-3-small
│   Vector DB: MemoryVectorStore
│   Agent: createReactAgent (Deep Agents)
│   Memory: MemorySaver
│   Observability: LangSmith basic
│
├── PRODUCTION WEB APP
│   LLM: OpenAI GPT-4o-mini (+ GPT-4o for complex)
│   Embeddings: text-embedding-3-small
│   Vector DB: pgvector (you already use Postgres)
│          OR: Weaviate (need hybrid search)
│   Agent: LangGraph StateGraph
│   Memory: PostgresSaver
│   Observability: LangSmith full
│   Search: Tavily
│
├── PRIVACY-FIRST / ON-PREMISE
│   LLM: Ollama (llama3.1:8b or mistral:7b)
│   Embeddings: Ollama nomic-embed-text
│          OR: Transformers.js (in-process)
│   Vector DB: pgvector or Weaviate (self-hosted)
│   Agent: LangGraph StateGraph
│   Memory: PostgresSaver (self-hosted)
│   Observability: LangSmith self-hosted
│
├── COST-OPTIMIZED
│   Classification/Routing: HuggingFace (free)
│          OR: Ollama (free)
│   Simple Generation: Ollama or HF
│   Complex Generation: OpenAI (only when needed)
│   Embeddings: Transformers.js (free, in-process)
│   Vector DB: pgvector (no extra service)
│
└── MULTI-TENANT SAAS
    LLM: OpenAI (cloud) or Ollama (local)
    Vector DB: Weaviate with multi-tenancy
    Memory: PostgresSaver with tenant isolation
    Agent: LangGraph with per-tenant thread IDs
    Observability: LangSmith with project per tenant
```

---

## Key Takeaways for the Full Stack

| Decision | Best Choice | Why |
|----------|-------------|-----|
| LLM Quality | OpenAI GPT-4o | Best reasoning, tool use |
| LLM Value | GPT-4o-mini | 10x cheaper, still excellent |
| LLM Local | Ollama llama3.2 | Best DX, free, private |
| LLM Free Classification | Transformers.js | No API, in-process |
| Embeddings Quality | text-embedding-3-small | Fast, cheap, great |
| Embeddings Local | nomic-embed-text (Ollama) | Best local option |
| Embeddings Free | all-MiniLM-L6-v2 (TF.js) | 23MB, good quality |
| Vector DB Dev | MemoryVectorStore | No setup needed |
| Vector DB Prod | pgvector or Weaviate | Depends on needs |
| Agent Simple | createReactAgent | Quick setup |
| Agent Complex | LangGraph StateGraph | Full control |
| Memory Dev | MemorySaver | No setup needed |
| Memory Prod | PostgresSaver | Persistent, scalable |
| Observability | LangSmith | Best in class |
| Web Search | Tavily | Built for LLMs |
```

---

## Quick Reference: All `npm install` Commands

```bash
# Core
npm install langchain @langchain/core @langchain/openai @langchain/anthropic

# LangGraph
npm install @langchain/langgraph @langchain/langgraph-checkpoint-sqlite
npm install @langchain/langgraph-checkpoint-postgres

# LangSmith
npm install langsmith

# Ollama
npm install @langchain/ollama

# Weaviate
npm install weaviate-client @langchain/weaviate

# Hugging Face
npm install @huggingface/inference @langchain/community
npm install @xenova/transformers  # Local inference

# Vector stores
npm install @langchain/community  # pgvector, Chroma, etc.
npm install pg                     # PostgreSQL

# Tools
npm install @tavily/core

# Utilities
npm install dotenv zod tsx typescript
```
I have existing `.claude` framework that was built for a specific technology stack, including Java, Spring Boot, Maven, PostgreSQL, etc.

But I am trying to port that same framework for another project that is using a different technology stack.
