**[🏠 Home](../README.md)** · **[🧭 Start here](../start-here.md)** · **[📝 Exams](../exams/README.md)** · **[🏅 Badges](../badges/README.md)** · **[🎓 Free courses](../free-courses.md)** · **[📋 Exam rules](../exam-rules.md)** · **[💬 Tips](../community-tips.md)**

# Claude Certified Architect - Foundations (CCAR-F)

> For solution architects who design production apps with Claude.

[![Be my tutor](https://img.shields.io/badge/Be_my_tutor-d97757?style=for-the-badge&logo=claude&logoColor=white)](https://claude.ai/new?q=Be%20my%20tutor%20for%20the%20Claude%20Certified%20Architect%20-%20Foundations%20%28CCAR-F%29%20exam.%20First%20ask%20me%205%20quick%20questions%20to%20find%20my%20level.%20Then%20teach%20me%20one%20exam%20domain%20at%20a%20time%20in%20simple%20words%20with%20real%20work%20examples%2C%20and%20quiz%20me%20after%20each%20one.%20Do%20not%20use%20real%20exam%20questions%3B%20write%20your%20own%20in%20the%20same%20style.) [![Build my study plan](https://img.shields.io/badge/Build_my_study_plan-d97757?style=for-the-badge&logo=claude&logoColor=white)](https://claude.ai/new?q=Build%20me%20a%20week-by-week%20study%20plan%20for%20the%20Claude%20Certified%20Architect%20-%20Foundations%20%28CCAR-F%29%20exam.%20Ask%20me%20my%20background%2C%20how%20many%20hours%20per%20week%20I%20have%20and%20my%20exam%20date%20first.%20Then%20give%20a%20plan%20with%20free%20Claude%20Academy%20courses%2C%20hands-on%20practice%20tasks%20and%20a%20checkpoint%20for%20each%20week.) [![Give me a mock test](https://img.shields.io/badge/Give_me_a_mock_test-d97757?style=for-the-badge&logo=claude&logoColor=white)](https://claude.ai/new?q=Give%20me%20a%20timed%20mock%20test%20for%20the%20Claude%20Certified%20Architect%20-%20Foundations%20%28CCAR-F%29%20exam%3A%2010%20scenario-based%20multiple-choice%20questions%20weighted%20by%20the%20official%20exam%20domains%2C%20one%20at%20a%20time.%20Do%20not%20reveal%20answers%20until%20I%20finish%2C%20then%20score%20me%20by%20domain%20and%20tell%20me%20what%20to%20study%20next.%20Write%20original%20questions%20only.)

| <img src="../assets/img/image4.png" width="225"> | <img src="../assets/img/image19.png" width="225"> | <img src="../assets/img/image20.jpg" width="225"> |
|---|---|---|
| Credly badge | Architect role artwork | Prep catalogue tile |

<sub>Official visuals for Architect - Foundations, the first Claude certification (launched 12 March 2026).</sub>

## At a glance

| **Exam code** | CCAR-F (often written "CCA-F" in early posts) |
|---|---|
| **Level** | Foundations |
| **Items** | 60 |
| **Structure** | 4 scenarios drawn at random from a bank of 6; each scenario frames a set of questions |
| **Item format** | Scenario-based multiple choice |
| **Time** | 120 minutes (2.0 min per item) |
| **Pass mark** | 720 / 1,000 |
| **Fee** | \$125 USD (it was \$99 for registrations before 30 June 2026) |
| **Prerequisites** | None. Ideal candidate: 6+ months [building with the Claude API](https://academy.claude.com/courses/building-with-the-claude-api), Agent SDK, Claude Code and MCP. |
| **Validity** | 12 months (certs earned before 30 Jun 2026 under the old 6-month rule were extended to 12 months) |
| **Partner tier** | Counts toward tier eligibility |
| **Exam guide** | [v1.2, effective December 2026 (PDF)](https://cc.sj-cdn.net/instructor/34hhd92iyp94a0gtbr15cy5jk/public/1796944047/Claude+Certified+Architect+-+Foundations+Exam+Guide+%28v1.2%29.pdf) |
| **Free prep** | [CCAR-F prep courses](https://anthropic-partners.skilljar.com/page/claude-certified-architect-foundations-prep-courses) (7 Claude Academy-style courses) |

## Who it is for

Solution architects who design and implement production applications with Claude and make trade-off decisions: Agent SDK multi-agent orchestration, Claude Code team configuration, MCP tool/resource design, reliable structured output, context management across long documents and handoffs, CI/CD integration, and escalation/reliability design. Questions come from realistic customer use cases. Credly skills: AI System Design, Claude Agent SDK, Claude Code configuration, Context Management, Generative AI Architecture, LLMs, Multi-Agent Orchestration, Production reliability, Prompt Engineering, Structured output, Tool & MCP design.

## Blueprint

| **\#** | **Domain** | **Weight** | **Approx. items (of 60)** |
|---|---|---|---|
| 1 | Agentic Architecture & Orchestration | 27% | 16 |
| 2 | Tool Design & MCP Integration | 18% | 11 |
| 3 | Claude Code Configuration & Workflows | 20% | 12 |
| 4 | Prompt Engineering & Structured Output | 20% | 12 |
| 5 | Context Management & Reliability | 15% | 9 |

## The six exam scenarios (you get four)

| **Scenario** | **Setting** | **Primary domains** | **What to be ready for** |
|---|---|---|---|
| 1\. Customer Support Resolution Agent | Agent SDK agent with MCP tools get_customer, lookup_order, process_refund, escalate_to_human; target 80%+ first-contact resolution while escalating correctly. | Agentic Architecture; Tool Design & MCP; Context & Reliability | Prerequisite gates before refunds; tool description quality; escalation criteria with few-shot examples; structured handoffs; hooks for refund limits. |
| 2\. Code Generation with Claude Code | Team uses Claude Code for generation, refactoring, debugging and docs with custom slash commands, CLAUDE.md and plan mode decisions. | Claude Code Config; Context & Reliability | Where files live (project vs user scope), rules with path globs, Skills frontmatter, plan vs direct execution, Explore subagent. |
| 3\. Multi-Agent Research System | Coordinator delegates to search, document analysis, synthesis and report subagents producing cited reports. | Agentic Architecture; Tool Design; Context & Reliability | Task tool, explicit context passing, parallel spawning, error propagation, provenance and conflict handling. |
| 4\. Developer Productivity with Claude | Agent SDK tool that explores codebases, explains legacy systems, generates boilerplate, using Read/Write/Bash/Grep/Glob and MCP servers. | Tool Design; Claude Code Config; Agentic Architecture | Choosing Grep vs Glob vs Read/Edit, incremental exploration, MCP vs built-in tools, context degradation in long sessions. |
| 5\. Claude Code for Continuous Integration | Claude Code in CI for automated reviews, test generation and PR feedback with few false positives. | Claude Code Config; Prompt Engineering & Structured Output | -p flag, --output-format json + --json-schema, explicit review criteria, independent reviewer instance, not repeating old findings, batch vs sync. |
| 6\. Structured Data Extraction | Extract data from unstructured documents, validate with JSON schemas, handle edge cases, feed downstream systems. | Prompt Engineering & Structured Output; Context & Reliability | tool_use with schemas, nullable fields, enums with other/unclear, retry with validation errors, batch API, confidence-based human review. |

Because only four of six appear, prepare all six. Each scenario is a story you will see for 10-20 questions, so read the scenario framing carefully once and keep its constraints (targets, tools, SLAs) in mind.

## All 30 task statements: key concepts to master

Condensed in this guide's own words from the official knowledge and skills lists. Use it as a checklist: you should be able to explain each line and recognise its anti-pattern in an answer option.

### Domain 1. Agentic Architecture & Orchestration (27%)

| **Task statement** | **What you must know and be able to do** |
|---|---|
| 1.1 Agentic loops | Loop = send request, inspect stop_reason, run the requested tool, append the tool_result, repeat. Continue on "tool_use", stop on "end_turn". Anti-patterns: parsing the model's prose to decide when to stop, arbitrary iteration caps as the main stop rule, treating any assistant text as "done". |
| 1.2 Coordinator-subagent orchestration | Hub-and-spoke: the coordinator routes all communication, handles errors and aggregates. Subagents do not inherit the coordinator's history. Coordinator picks which subagents to call per query, splits scope to avoid duplication, and loops (find gaps, re-delegate, re-synthesise). Watch for decompositions too narrow to cover a broad topic. |
| 1.3 Subagent invocation and context passing | Subagents are spawned with the Task tool; the coordinator's allowedTools must include "Task". Pass everything the subagent needs explicitly in its prompt (prior findings, sources). Use structured formats that keep content and metadata (URL, doc, page) separate. Parallelise by emitting several Task calls in one response. AgentDefinition holds description, system prompt and tool restrictions. fork-based sessions explore alternatives from a shared baseline. Give subagents goals and quality criteria, not step-by-step scripts. |
| 1.4 Enforcement and handoffs | Programmatic enforcement (hooks, prerequisite gates) beats prompt instructions when compliance must be guaranteed (e.g. identity check before a refund). Split multi-issue requests, investigate in parallel, then answer once. Escalation handoffs need a structured summary (customer ID, root cause, amount, recommended action) because the human may not see the transcript. |
| 1.5 Agent SDK hooks | PostToolUse hooks normalise messy tool output (timestamps, status codes) before the model sees it. Pre-call interception blocks policy violations (e.g. refunds above a limit) and redirects to escalation. Hooks = deterministic; prompts = probabilistic. |
| 1.6 Task decomposition | Fixed prompt chains for predictable multi-aspect work (per-file review then cross-file pass); dynamic, adaptive decomposition for open-ended investigation (map the system, find high-impact areas, plan, adapt). |
| 1.7 Sessions: resume and fork | Named resumption with --resume \<name\>; fork_session for parallel branches. When files changed, tell the resumed session what changed. If old tool results are stale, start fresh with a structured summary instead of resuming. |

### Domain 2. Tool Design & MCP Integration (18%)

| **Task statement** | **What you must know and be able to do** |
|---|---|
| 2.1 Tool interfaces | Descriptions are the main signal for tool selection. Include inputs, example queries, edge cases and when NOT to use the tool. Overlapping names/descriptions cause misrouting: rename and split generic tools into purpose-specific ones. Check system prompts for keywords that bias tool choice. |
| 2.2 Structured MCP errors | Use the MCP isError flag. Return errorCategory (transient / validation / business / permission), an isRetryable flag and a readable message. Generic "operation failed" prevents good recovery. Distinguish an access failure from a valid empty result. Recover locally from transient errors; propagate only what you cannot fix, with partial results. |
| 2.3 Tool distribution and tool_choice | Too many tools (e.g. 18 vs 4-5) hurts selection. Give each subagent only role-relevant tools, plus narrowly scoped cross-role tools for frequent needs. tool_choice: "auto" (may answer in text), "any" (must call some tool), forced {"type":"tool","name":...} (must call that tool, e.g. run extract_metadata first). |
| 2.4 MCP servers in Claude Code and agents | Project scope: .mcp.json in the repo (shared). User scope: ~/.claude.json (personal/experimental). Use environment-variable expansion (e.g. \${GITHUB_TOKEN}) instead of committing secrets. All configured servers' tools are available at once. MCP resources expose catalogs (schemas, docs) to cut exploratory calls. Prefer community servers for standard systems (e.g. Jira); build custom ones for team-specific workflows. Improve MCP tool descriptions so the agent does not default to Grep. |
| 2.5 Built-in tools | Grep = search file contents; Glob = find files by name pattern; Read/Write = whole files; Edit = targeted change anchored on unique text (fallback to Read + Write when the anchor is not unique). Build understanding incrementally: Grep for entry points, then Read along imports. |

### Domain 3. Claude Code Configuration & Workflows (20%)

| **Task statement** | **What you must know and be able to do** |
|---|---|
| 3.1 CLAUDE.md hierarchy | User (~/.claude/CLAUDE.md, personal, not shared), project (.claude/CLAUDE.md or root CLAUDE.md, shared via git), directory-level files. @import to pull in topic files; .claude/rules/ for topic rule files. /memory shows which memory files are loaded. Classic bug: team rule placed at user level so new teammates never get it. |
| 3.2 Slash commands and Skills | Project commands in .claude/commands/ (shared); personal in ~/.claude/commands/. Skills live in .claude/skills/\<name\>/SKILL.md with frontmatter: context: fork (run isolated, keep main context clean), allowed-tools (restrict tools), argument-hint (prompt for parameters). Skills = on-demand workflows; CLAUDE.md = always-loaded standards. Personal variants go in ~/.claude/skills/ under a different name. |
| 3.3 Path-specific rules | .claude/rules/ files with YAML frontmatter paths: \["glob/\*\*/\*"\] load only when editing matching files (e.g. \*\*/\*.test.tsx). Better than directory CLAUDE.md for conventions spread across the codebase. |
| 3.4 Plan mode vs direct execution | Plan mode for large, multi-file, architectural or multi-option changes (e.g. migrations touching dozens of files); direct execution for clear, scoped fixes. The Explore subagent isolates verbose discovery. Often: plan first, then execute. |
| 3.5 Iterative refinement | Give 2-3 concrete input/output examples when prose is misread; test-driven iteration (write tests, share failures); the interview pattern (let Claude ask clarifying questions first); bundle interacting issues in one message, fix independent ones sequentially. |
| 3.6 Claude Code in CI/CD | Use -p / --print for non-interactive runs (avoids hangs). --output-format json with --json-schema for machine-parseable findings (e.g. inline PR comments). Put testing standards and fixtures in CLAUDE.md. Review with an independent session, not the one that wrote the code. On re-runs, pass prior findings and report only new or unresolved issues; pass existing tests to avoid duplicates. |

### Domain 4. Prompt Engineering & Structured Output (20%)

| **Task statement** | **What you must know and be able to do** |
|---|---|
| 4.1 Explicit criteria | Specific categorical criteria ("flag only when the comment contradicts the code") beat vague ones ("be conservative", "only high confidence"). High false-positive categories destroy trust: temporarily disable them while you fix the prompt. Define severity levels with code examples. |
| 4.2 Few-shot prompting | The most effective fix for inconsistent format or judgment: 2-4 targeted examples, especially for ambiguous cases, showing why one choice beats alternatives. Helps generalisation and reduces hallucination in extraction from varied documents. |
| 4.3 Structured output via tool_use | With `strict: true`, tool inputs match the schema. Check the values against the document. On models that support forced tool use, set `tool_choice.type` to `any` to let Claude pick a tool, or `tool` with `name` to require a specific tool. Optional fields can be omitted. Nullable fields can keep the key and use `null` for missing data. Use enums with "unclear" and "other" + detail string. |
| 4.4 Validation and retry loops | Retry with the specific validation error appended (plus the document and failed extraction). Retries do not help when the information is not in the source. Add fields like detected_pattern for feedback analysis, calculated_total vs stated_total and conflict_detected for self-checks. |
| 4.5 Batch processing | Message Batches API: ~50% cheaper, up to 24-hour window, no latency guarantee, no multi-turn tool calling inside a request, custom_id to match requests and responses. Use for overnight/weekly jobs, not blocking pre-merge checks. Resubmit only failures (by custom_id), chunk oversized docs, refine prompts on a sample before the big run, compute submission cadence from the SLA. |
| 4.6 Multi-instance and multi-pass review | Self-review in the same session is weak (it keeps its own reasoning). Use an independent instance to review. Split big reviews into per-file passes plus a cross-file integration pass. Have findings carry confidence to route human review. |

### Domain 5. Context Management & Reliability (15%)

| **Task statement** | **What you must know and be able to do** |
|---|---|
| 5.1 Preserving critical information | Progressive summarisation loses numbers, dates and promises; "lost in the middle" effect; verbose tool results eat context. Extract key facts into a persistent "case facts" block, trim tool output to relevant fields, put key summaries at the start with clear headers, have subagents return structured data with metadata. |
| 5.2 Escalation and ambiguity | Escalate on explicit requests for a human (immediately), policy gaps or exceptions, or lack of progress; not on sentiment or self-reported confidence. Offer to resolve simple issues while acknowledging frustration. With multiple matching records, ask for another identifier rather than guessing. |
| 5.3 Error propagation in multi-agent systems | Return failure type, attempted query, partial results and alternatives. Distinguish timeouts from genuine empty results. Do not silently return empty success, and do not kill the whole workflow for one failure. Annotate coverage gaps in the final synthesis. |
| 5.4 Large codebase exploration | Long sessions degrade (vague "typical pattern" answers). Use scratchpad files for findings, subagents for focused questions, summaries between phases, manifests for crash recovery, and /compact. |
| 5.5 Human review and confidence calibration | Overall accuracy (e.g. 97%) can hide weak document types or fields. Use stratified random sampling of high-confidence outputs, field-level confidence calibrated on labelled sets, and route low-confidence or contradictory cases to humans. |
| 5.6 Provenance and uncertainty | Keep claim-to-source mappings through every summarisation step. When credible sources conflict, keep both values with attribution. Capture publication dates so time differences are not read as contradictions. Separate well-established from contested findings; render data types appropriately (tables for financials, prose for news). |

## Technologies list and scope (from the guide appendix)

**In scope (tested):** Agent SDK (agent definitions, loops, stop_reason, hooks, Task-tool subagents, allowedTools); MCP (servers, tools, resources, isError, descriptions, .mcp.json, env var expansion); Claude Code (CLAUDE.md hierarchy, .claude/rules with paths, commands, skills frontmatter, plan mode, /memory, /compact, --resume, fork_session, Explore subagent); CLI flags -p, --output-format json, --json-schema; Claude API tool_use, tool_choice, stop reasons, max_tokens, system prompts; Message Batches; JSON Schema; Pydantic validation; built-in tools; few-shot; prompt chaining; context management; session management; confidence calibration.

**Out of scope (will not appear):** fine-tuning; API auth, billing and account management; deep language/framework specifics; hosting MCP servers (infra, networking, containers); Claude internals and training; Constitutional AI/RLHF; embeddings and vector DB internals; computer use; vision; streaming/SSE implementation; rate limits, quotas and pricing calculations; OAuth and key rotation; cloud-provider specifics; benchmarks; prompt caching implementation details beyond knowing it exists; tokenisation specifics.

> [!IMPORTANT]
> **Important nuance**
>
> Some topics that are out of scope for CCAR-F (streaming, caching details, cloud providers, rate limits) ARE tested on Developer - Foundations/Professional and Architect - Professional. Do not carry the CCAR-F out-of-scope list over to the other exams.

## Official prep: the seven recommended free courses

| **Course** | **Why it matters for CCAR-F** |
|---|---|
| [Building with the Claude API](https://academy.claude.com/courses/building-with-the-claude-api) | Tool use, structured output, RAG, agents, MCP, prompt evaluation: the backbone of Domains 1, 2 and 4 |
| [Claude Code in Action](https://academy.claude.com/courses/claude-code-in-action) | Long sessions, permission modes, hooks, headless runs, GitHub Actions: Domain 3 and Scenario 5 |
| [Introduction to Model Context Protocol](https://academy.claude.com/courses/introduction-to-model-context-protocol) | Build servers and clients; tools, resources, prompts: Domain 2 |
| [Claude 101](https://academy.claude.com/courses/claude-101) | Product vocabulary |
| [AI Fluency: Framework & Foundations](https://academy.claude.com/courses/ai-fluency-framework-foundations) | Delegation and diligence judgment behind escalation questions |
| [Claude with Amazon Bedrock](https://academy.claude.com/courses/claude-with-amazon-bedrock) / [Claude on Google Cloud](https://academy.claude.com/courses/claude-with-google-cloud-s-vertex-ai) | Same API syllabus on cloud platforms; optional for CCAR-F |

> **1. Multi-tool agent with escalation logic**: 3-4 MCP tools (two deliberately similar), a stop_reason-driven loop, structured errors (errorCategory, isRetryable), a hook that blocks over-threshold operations, and multi-concern test messages.
>
> **2. Claude Code team workflow**: project CLAUDE.md, .claude/rules with path globs, a project Skill with context: fork and allowed-tools, .mcp.json with env var expansion plus a personal server in ~/.claude.json, and plan mode vs direct execution trials.
>
> **3. Structured extraction pipeline**: schema with required/optional/nullable fields and enum + "other", validation-retry loop, few-shot examples for varied formats, a 100-document batch with custom_id failure handling, and confidence-based human review.
>
> **4. Multi-agent research pipeline**: coordinator with "Task" in allowedTools, parallel Task calls, structured claim/evidence/source/date outputs, simulated subagent timeout with structured error context, and conflicting-source handling.

## Zero-to-exam plan (6 weeks, ~8-10 hours/week)

- [ ] **Week 1:** Exercise 1 (agent loop + tools + structured errors).
- [ ] **Week 2:** Finish Exercise 1 (hooks, escalation, handoff summary). Start Exercise 4.
- [ ] **Week 3:** Exercise 2 in a real repo, plus a CI job using -p and --json-schema.
- [ ] **Week 4:** Add MCP resources and improved descriptions to Exercises 1 and 2.
- [ ] **Week 5:** Exercise 3 (extraction + batch + human review routing). Finish Exercise 4.
- [ ] **Week 6:** Explain each scenario's likely traps from memory.

## Practice questions (written for this guide; scenario style)

**Q1.** `Scenario 1` Logs show the support agent occasionally issues refunds of \$2,000 although policy caps automatic refunds at \$500 and the system prompt states the cap. What is the most effective change?

- **A.** Restate the cap in capital letters in the system prompt.
- **B.** Add a tool-call interception hook that blocks process_refund above \$500 and routes the case to escalate_to_human with a structured summary.
- **C.** Add few-shot examples of refusing large refunds.
- **D.** Lower the temperature.

<details><summary><b>Show answer</b></summary>

**Answer: B.** Business rules that must hold need deterministic enforcement; prompt wording and examples remain probabilistic.

[![Ask Claude to explain](https://img.shields.io/badge/Ask_Claude_to_explain-d97757?style=flat-square&logo=claude&logoColor=white)](https://claude.ai/new?q=I%27m%20studying%20for%20the%20Claude%20Certified%20Architect%20-%20Foundations%20%28CCAR-F%29%20exam.%20Practice%20question%3A%20Logs%20show%20the%20support%20agent%20occasionally%20issues%20refunds%20of%20%242%2C000%20although%20policy%20caps%20automatic%20refunds%20at%20%24500%20and%20the%20system%20prompt%20states%20the%20cap.%20What%20is%20the%20most%20effective%20change%3F%20Options%3A%20A%29%20Restate%20the%20cap%20in%20capital%20letters%20in%20the%20system%20prompt.%20B%29%20Add%20a%20tool-call%20interception%20hook%20that%20blocks%20process_refund%20above%20%24500%20and%20routes%20the%20case%20to%20escalate_to_human%20with%20a%20structured%20summary.%20C%29%20Add%20few-shot%20examples%20of%20refusing%20large%20refunds.%20D%29%20Lower%20the%20temperature.%20The%20answer%20key%20says%20B.%20Explain%20step%20by%20step%20why%20that%20is%20the%20best%20answer%20and%20why%20each%20other%20option%20is%20wrong%2C%20in%20simple%20words.%20Then%20give%20me%20one%20similar%20question%20to%20try.)

</details>


**Q2.** `Scenario 1` A customer writes: "I want to speak to a person now." The issue is a simple address change the agent could do. What should the agent do?

- **A.** Do the address change first, then offer a human.
- **B.** Escalate to a human immediately, as requested, with a handoff summary.
- **C.** Ask the customer to rate their frustration first.
- **D.** Explain that the agent can handle it and continue.

<details><summary><b>Show answer</b></summary>

**Answer: B.** Explicit requests for a human are honoured immediately. (Offering to resolve applies when the customer is frustrated but has not demanded a human.)

[![Ask Claude to explain](https://img.shields.io/badge/Ask_Claude_to_explain-d97757?style=flat-square&logo=claude&logoColor=white)](https://claude.ai/new?q=I%27m%20studying%20for%20the%20Claude%20Certified%20Architect%20-%20Foundations%20%28CCAR-F%29%20exam.%20Practice%20question%3A%20A%20customer%20writes%3A%20%22I%20want%20to%20speak%20to%20a%20person%20now.%22%20The%20issue%20is%20a%20simple%20address%20change%20the%20agent%20could%20do.%20What%20should%20the%20agent%20do%3F%20Options%3A%20A%29%20Do%20the%20address%20change%20first%2C%20then%20offer%20a%20human.%20B%29%20Escalate%20to%20a%20human%20immediately%2C%20as%20requested%2C%20with%20a%20handoff%20summary.%20C%29%20Ask%20the%20customer%20to%20rate%20their%20frustration%20first.%20D%29%20Explain%20that%20the%20agent%20can%20handle%20it%20and%20continue.%20The%20answer%20key%20says%20B.%20Explain%20step%20by%20step%20why%20that%20is%20the%20best%20answer%20and%20why%20each%20other%20option%20is%20wrong%2C%20in%20simple%20words.%20Then%20give%20me%20one%20similar%20question%20to%20try.)

</details>


**Q3.** `Scenario 3` The synthesis subagent produces reports that omit sources the web-search subagent found. The coordinator passes only "see previous results" in the synthesis prompt. What is the fix?

- **A.** Give the synthesis subagent web search tools.
- **B.** Pass the complete search and analysis findings, with claim-source mappings, directly in the synthesis subagent's prompt.
- **C.** Let subagents share memory automatically.
- **D.** Increase the synthesis subagent's max_tokens.

<details><summary><b>Show answer</b></summary>

**Answer: B.** Subagents do not inherit context; it must be passed explicitly. Giving synthesis search tools violates role scoping.

[![Ask Claude to explain](https://img.shields.io/badge/Ask_Claude_to_explain-d97757?style=flat-square&logo=claude&logoColor=white)](https://claude.ai/new?q=I%27m%20studying%20for%20the%20Claude%20Certified%20Architect%20-%20Foundations%20%28CCAR-F%29%20exam.%20Practice%20question%3A%20The%20synthesis%20subagent%20produces%20reports%20that%20omit%20sources%20the%20web-search%20subagent%20found.%20The%20coordinator%20passes%20only%20%22see%20previous%20results%22%20in%20the%20synthesis%20prompt.%20What%20is%20the%20fix%3F%20Options%3A%20A%29%20Give%20the%20synthesis%20subagent%20web%20search%20tools.%20B%29%20Pass%20the%20complete%20search%20and%20analysis%20findings%2C%20with%20claim-source%20mappings%2C%20directly%20in%20the%20synthesis%20subagent%27s%20prompt.%20C%29%20Let%20subagents%20share%20memory%20automatically.%20D%29%20Increase%20the%20synthesis%20subagent%27s%20max_tokens.%20The%20answer%20key%20says%20B.%20Explain%20step%20by%20step%20why%20that%20is%20the%20best%20answer%20and%20why%20each%20other%20option%20is%20wrong%2C%20in%20simple%20words.%20Then%20give%20me%20one%20similar%20question%20to%20try.)

</details>


**Q4.** `Scenario 3` The document-analysis subagent times out on one source. What should it return to the coordinator?

- **A.** An empty result marked as success.
- **B.** A structured error with failure type, the attempted query, partial results and possible alternatives.
- **C.** Nothing; the coordinator will notice.
- **D.** Abort the whole research job.

<details><summary><b>Show answer</b></summary>

**Answer: B.** Structured error context enables recovery; silent empty success and aborting everything are both anti-patterns.

[![Ask Claude to explain](https://img.shields.io/badge/Ask_Claude_to_explain-d97757?style=flat-square&logo=claude&logoColor=white)](https://claude.ai/new?q=I%27m%20studying%20for%20the%20Claude%20Certified%20Architect%20-%20Foundations%20%28CCAR-F%29%20exam.%20Practice%20question%3A%20The%20document-analysis%20subagent%20times%20out%20on%20one%20source.%20What%20should%20it%20return%20to%20the%20coordinator%3F%20Options%3A%20A%29%20An%20empty%20result%20marked%20as%20success.%20B%29%20A%20structured%20error%20with%20failure%20type%2C%20the%20attempted%20query%2C%20partial%20results%20and%20possible%20alternatives.%20C%29%20Nothing%3B%20the%20coordinator%20will%20notice.%20D%29%20Abort%20the%20whole%20research%20job.%20The%20answer%20key%20says%20B.%20Explain%20step%20by%20step%20why%20that%20is%20the%20best%20answer%20and%20why%20each%20other%20option%20is%20wrong%2C%20in%20simple%20words.%20Then%20give%20me%20one%20similar%20question%20to%20try.)

</details>


**Q5.** `Scenario 2` A new hire says Claude Code ignores the team's testing conventions that everyone else gets. The conventions were written in the tech lead's ~/.claude/CLAUDE.md. What is the fix?

- **A.** Ask the new hire to copy the file.
- **B.** Move the conventions into the project-level CLAUDE.md (or .claude/rules/) committed to the repo.
- **C.** Put them in a slash command.
- **D.** Use plan mode.

<details><summary><b>Show answer</b></summary>

**Answer: B.** User-level memory is personal and not shared through version control; team standards belong at project scope.

[![Ask Claude to explain](https://img.shields.io/badge/Ask_Claude_to_explain-d97757?style=flat-square&logo=claude&logoColor=white)](https://claude.ai/new?q=I%27m%20studying%20for%20the%20Claude%20Certified%20Architect%20-%20Foundations%20%28CCAR-F%29%20exam.%20Practice%20question%3A%20A%20new%20hire%20says%20Claude%20Code%20ignores%20the%20team%27s%20testing%20conventions%20that%20everyone%20else%20gets.%20The%20conventions%20were%20written%20in%20the%20tech%20lead%27s%20~%2F.claude%2FCLAUDE.md.%20What%20is%20the%20fix%3F%20Options%3A%20A%29%20Ask%20the%20new%20hire%20to%20copy%20the%20file.%20B%29%20Move%20the%20conventions%20into%20the%20project-level%20CLAUDE.md%20%28or%20.claude%2Frules%2F%29%20committed%20to%20the%20repo.%20C%29%20Put%20them%20in%20a%20slash%20command.%20D%29%20Use%20plan%20mode.%20The%20answer%20key%20says%20B.%20Explain%20step%20by%20step%20why%20that%20is%20the%20best%20answer%20and%20why%20each%20other%20option%20is%20wrong%2C%20in%20simple%20words.%20Then%20give%20me%20one%20similar%20question%20to%20try.)

</details>


**Q6.** `Scenario 2` Test-writing conventions must apply to all \*.test.ts files spread across 40 directories, but not load when editing other files. Best mechanism?

- **A.** A CLAUDE.md in each of the 40 directories.
- **B.** A .claude/rules/ file with frontmatter paths: \["\*\*/\*.test.ts"\].
- **C.** A note in the root README.
- **D.** A Skill that developers must remember to call.

<details><summary><b>Show answer</b></summary>

**Answer: B.** Path-scoped rules load only for matching files regardless of directory, saving context.

[![Ask Claude to explain](https://img.shields.io/badge/Ask_Claude_to_explain-d97757?style=flat-square&logo=claude&logoColor=white)](https://claude.ai/new?q=I%27m%20studying%20for%20the%20Claude%20Certified%20Architect%20-%20Foundations%20%28CCAR-F%29%20exam.%20Practice%20question%3A%20Test-writing%20conventions%20must%20apply%20to%20all%20.test.ts%20files%20spread%20across%2040%20directories%2C%20but%20not%20load%20when%20editing%20other%20files.%20Best%20mechanism%3F%20Options%3A%20A%29%20A%20CLAUDE.md%20in%20each%20of%20the%2040%20directories.%20B%29%20A%20.claude%2Frules%2F%20file%20with%20frontmatter%20paths%3A%20%5B%22%2F.test.ts%22%5D.%20C%29%20A%20note%20in%20the%20root%20README.%20D%29%20A%20Skill%20that%20developers%20must%20remember%20to%20call.%20The%20answer%20key%20says%20B.%20Explain%20step%20by%20step%20why%20that%20is%20the%20best%20answer%20and%20why%20each%20other%20option%20is%20wrong%2C%20in%20simple%20words.%20Then%20give%20me%20one%20similar%20question%20to%20try.)

</details>


**Q7.** `Scenario 5` A CI job running Claude Code hangs indefinitely waiting for input. What is the most likely cause and fix?

- **A.** The model is overloaded; retry.
- **B.** It is running interactively; invoke Claude Code with -p (print/non-interactive) and structured output flags.
- **C.** The CLAUDE.md is too long.
- **D.** Plan mode is enabled.

<details><summary><b>Show answer</b></summary>

**Answer: B.** -p/--print runs Claude Code non-interactively for pipelines.

[![Ask Claude to explain](https://img.shields.io/badge/Ask_Claude_to_explain-d97757?style=flat-square&logo=claude&logoColor=white)](https://claude.ai/new?q=I%27m%20studying%20for%20the%20Claude%20Certified%20Architect%20-%20Foundations%20%28CCAR-F%29%20exam.%20Practice%20question%3A%20A%20CI%20job%20running%20Claude%20Code%20hangs%20indefinitely%20waiting%20for%20input.%20What%20is%20the%20most%20likely%20cause%20and%20fix%3F%20Options%3A%20A%29%20The%20model%20is%20overloaded%3B%20retry.%20B%29%20It%20is%20running%20interactively%3B%20invoke%20Claude%20Code%20with%20-p%20%28print%2Fnon-interactive%29%20and%20structured%20output%20flags.%20C%29%20The%20CLAUDE.md%20is%20too%20long.%20D%29%20Plan%20mode%20is%20enabled.%20The%20answer%20key%20says%20B.%20Explain%20step%20by%20step%20why%20that%20is%20the%20best%20answer%20and%20why%20each%20other%20option%20is%20wrong%2C%20in%20simple%20words.%20Then%20give%20me%20one%20similar%20question%20to%20try.)

</details>


**Q8.** `Scenario 5` After each new commit, the review bot re-posts all previous comments, annoying developers. Best fix?

- **A.** Disable the bot.
- **B.** Include prior findings in the context and instruct it to report only new or still-unaddressed issues.
- **C.** Lower the number of files reviewed.
- **D.** Run the review only weekly.

<details><summary><b>Show answer</b></summary>

**Answer: B.** Passing prior findings avoids duplicates while keeping coverage.

[![Ask Claude to explain](https://img.shields.io/badge/Ask_Claude_to_explain-d97757?style=flat-square&logo=claude&logoColor=white)](https://claude.ai/new?q=I%27m%20studying%20for%20the%20Claude%20Certified%20Architect%20-%20Foundations%20%28CCAR-F%29%20exam.%20Practice%20question%3A%20After%20each%20new%20commit%2C%20the%20review%20bot%20re-posts%20all%20previous%20comments%2C%20annoying%20developers.%20Best%20fix%3F%20Options%3A%20A%29%20Disable%20the%20bot.%20B%29%20Include%20prior%20findings%20in%20the%20context%20and%20instruct%20it%20to%20report%20only%20new%20or%20still-unaddressed%20issues.%20C%29%20Lower%20the%20number%20of%20files%20reviewed.%20D%29%20Run%20the%20review%20only%20weekly.%20The%20answer%20key%20says%20B.%20Explain%20step%20by%20step%20why%20that%20is%20the%20best%20answer%20and%20why%20each%20other%20option%20is%20wrong%2C%20in%20simple%20words.%20Then%20give%20me%20one%20similar%20question%20to%20try.)

</details>


**Q9.** `Scenario 6` Invoices sometimes lack a PO number, and the extractor invents plausible PO numbers to satisfy the schema. Best fix?

- **A.** Add "do not hallucinate" to the prompt.
- **B.** Allow po_number to be a string or null. Use null when the invoice has no PO number.
- **C.** Retry until a PO appears.
- **D.** Switch to batch processing.

<details><summary><b>Show answer</b></summary>

**Answer: B.** A required `po_number` key can still take `null` if the schema allows it. Tell the model to return `null` when the number is absent. Retries cannot recover missing information.

[![Ask Claude to explain](https://img.shields.io/badge/Ask_Claude_to_explain-d97757?style=flat-square&logo=claude&logoColor=white)](https://claude.ai/new?q=I%27m%20studying%20for%20the%20Claude%20Certified%20Architect%20-%20Foundations%20%28CCAR-F%29%20exam.%20Practice%20question%3A%20Invoices%20sometimes%20lack%20a%20PO%20number%2C%20and%20the%20extractor%20invents%20plausible%20PO%20numbers%20to%20satisfy%20the%20schema.%20Best%20fix%3F%20Options%3A%20A%29%20Add%20%22do%20not%20hallucinate%22%20to%20the%20prompt.%20B%29%20Allow%20po_number%20to%20be%20a%20string%20or%20null.%20Use%20null%20when%20the%20invoice%20has%20no%20PO%20number.%20C%29%20Retry%20until%20a%20PO%20appears.%20D%29%20Switch%20to%20batch%20processing.%20The%20answer%20key%20says%20B.%20Explain%20step%20by%20step%20why%20that%20is%20the%20best%20answer%20and%20why%20each%20other%20option%20is%20wrong%2C%20in%20simple%20words.%20Then%20give%20me%20one%20similar%20question%20to%20try.)

</details>


**Q10.** `Scenario 6` Extraction output always parses as valid JSON, but line items sometimes do not add up to the stated total. What helps most?

- **A.** Use tool_use with a strict schema.
- **B.** Add calculated_total alongside stated_total and a conflict_detected flag, validate, and retry with the specific error when they disagree.
- **C.** Use a bigger model.
- **D.** Use temperature 0.

<details><summary><b>Show answer</b></summary>

**Answer: B.** Schemas eliminate syntax errors, not semantic errors. Self-check fields plus validation and targeted retries address semantics.

[![Ask Claude to explain](https://img.shields.io/badge/Ask_Claude_to_explain-d97757?style=flat-square&logo=claude&logoColor=white)](https://claude.ai/new?q=I%27m%20studying%20for%20the%20Claude%20Certified%20Architect%20-%20Foundations%20%28CCAR-F%29%20exam.%20Practice%20question%3A%20Extraction%20output%20always%20parses%20as%20valid%20JSON%2C%20but%20line%20items%20sometimes%20do%20not%20add%20up%20to%20the%20stated%20total.%20What%20helps%20most%3F%20Options%3A%20A%29%20Use%20tool_use%20with%20a%20strict%20schema.%20B%29%20Add%20calculated_total%20alongside%20stated_total%20and%20a%20conflict_detected%20flag%2C%20validate%2C%20and%20retry%20with%20the%20specific%20error%20when%20they%20disagree.%20C%29%20Use%20a%20bigger%20model.%20D%29%20Use%20temperature%200.%20The%20answer%20key%20says%20B.%20Explain%20step%20by%20step%20why%20that%20is%20the%20best%20answer%20and%20why%20each%20other%20option%20is%20wrong%2C%20in%20simple%20words.%20Then%20give%20me%20one%20similar%20question%20to%20try.)

</details>


**Q11.** `Scenario 4` You need every file named \*.config.ts in a monorepo. Which built-in tool is the right first choice?

- **A.** Grep
- **B.** Glob
- **C.** Read
- **D.** Bash with cat

<details><summary><b>Show answer</b></summary>

**Answer: B.** Glob matches file paths by pattern; Grep searches file contents.

[![Ask Claude to explain](https://img.shields.io/badge/Ask_Claude_to_explain-d97757?style=flat-square&logo=claude&logoColor=white)](https://claude.ai/new?q=I%27m%20studying%20for%20the%20Claude%20Certified%20Architect%20-%20Foundations%20%28CCAR-F%29%20exam.%20Practice%20question%3A%20You%20need%20every%20file%20named%20.config.ts%20in%20a%20monorepo.%20Which%20built-in%20tool%20is%20the%20right%20first%20choice%3F%20Options%3A%20A%29%20Grep%20B%29%20Glob%20C%29%20Read%20D%29%20Bash%20with%20cat%20The%20answer%20key%20says%20B.%20Explain%20step%20by%20step%20why%20that%20is%20the%20best%20answer%20and%20why%20each%20other%20option%20is%20wrong%2C%20in%20simple%20words.%20Then%20give%20me%20one%20similar%20question%20to%20try.)

</details>


**Q12.** `Domain 4` A nightly audit of 20,000 documents and a blocking pre-merge check both use the synchronous API. Cost is high. What is the best change?

- **A.** Move both to the Batch API.
- **B.** Move the nightly audit to the Message Batches API; keep the pre-merge check synchronous.
- **C.** Move the pre-merge check to batch.
- **D.** Reduce max_tokens on both.

<details><summary><b>Show answer</b></summary>

**Answer: B.** Batch suits latency-tolerant work; blocking checks need predictable latency, which batch does not guarantee.

[![Ask Claude to explain](https://img.shields.io/badge/Ask_Claude_to_explain-d97757?style=flat-square&logo=claude&logoColor=white)](https://claude.ai/new?q=I%27m%20studying%20for%20the%20Claude%20Certified%20Architect%20-%20Foundations%20%28CCAR-F%29%20exam.%20Practice%20question%3A%20A%20nightly%20audit%20of%2020%2C000%20documents%20and%20a%20blocking%20pre-merge%20check%20both%20use%20the%20synchronous%20API.%20Cost%20is%20high.%20What%20is%20the%20best%20change%3F%20Options%3A%20A%29%20Move%20both%20to%20the%20Batch%20API.%20B%29%20Move%20the%20nightly%20audit%20to%20the%20Message%20Batches%20API%3B%20keep%20the%20pre-merge%20check%20synchronous.%20C%29%20Move%20the%20pre-merge%20check%20to%20batch.%20D%29%20Reduce%20max_tokens%20on%20both.%20The%20answer%20key%20says%20B.%20Explain%20step%20by%20step%20why%20that%20is%20the%20best%20answer%20and%20why%20each%20other%20option%20is%20wrong%2C%20in%20simple%20words.%20Then%20give%20me%20one%20similar%20question%20to%20try.)

</details>


## More practice questions (set 2)

20 extra questions written for this repo from the public exam objectives. Same style, new scenarios.

**Q13.** `Scenario 1 · Domain 1` The support agent sometimes processes a refund before confirming who the customer is. What is the most reliable fix?

- **A.** Add "always verify identity" to the system prompt in bold.
- **B.** A larger model.
- **C.** A prerequisite gate in code that blocks process_refund until get_customer has succeeded.
- **D.** More few-shot examples.

<details><summary><b>Show answer</b></summary>

**Answer: C.** When a step must always happen first, enforce it in code; prompts are probabilistic.

[![Ask Claude to explain](https://img.shields.io/badge/Ask_Claude_to_explain-d97757?style=flat-square&logo=claude&logoColor=white)](https://claude.ai/new?q=I%27m%20studying%20for%20the%20Claude%20Certified%20Architect%20-%20Foundations%20%28CCAR-F%29%20exam.%20Practice%20question%3A%20The%20support%20agent%20sometimes%20processes%20a%20refund%20before%20confirming%20who%20the%20customer%20is.%20What%20is%20the%20most%20reliable%20fix%3F%20Options%3A%20A%29%20Add%20%22always%20verify%20identity%22%20to%20the%20system%20prompt%20in%20bold.%20B%29%20A%20larger%20model.%20C%29%20A%20prerequisite%20gate%20in%20code%20that%20blocks%20process_refund%20until%20get_customer%20has%20succeeded.%20D%29%20More%20few-shot%20examples.%20The%20answer%20key%20says%20C.%20Explain%20step%20by%20step%20why%20that%20is%20the%20best%20answer%20and%20why%20each%20other%20option%20is%20wrong%2C%20in%20simple%20words.%20Then%20give%20me%20one%20similar%20question%20to%20try.)

</details>

**Q14.** `Scenario 1 · Domain 5` Two customers match the name given. What should the agent do?

- **A.** Refund both.
- **B.** Ask for another identifier, such as email or order number.
- **C.** Escalate immediately.
- **D.** Pick the most recent account.

<details><summary><b>Show answer</b></summary>

**Answer: B.** With several matches, ask for more information rather than guessing.

[![Ask Claude to explain](https://img.shields.io/badge/Ask_Claude_to_explain-d97757?style=flat-square&logo=claude&logoColor=white)](https://claude.ai/new?q=I%27m%20studying%20for%20the%20Claude%20Certified%20Architect%20-%20Foundations%20%28CCAR-F%29%20exam.%20Practice%20question%3A%20Two%20customers%20match%20the%20name%20given.%20What%20should%20the%20agent%20do%3F%20Options%3A%20A%29%20Refund%20both.%20B%29%20Ask%20for%20another%20identifier%2C%20such%20as%20email%20or%20order%20number.%20C%29%20Escalate%20immediately.%20D%29%20Pick%20the%20most%20recent%20account.%20The%20answer%20key%20says%20B.%20Explain%20step%20by%20step%20why%20that%20is%20the%20best%20answer%20and%20why%20each%20other%20option%20is%20wrong%2C%20in%20simple%20words.%20Then%20give%20me%20one%20similar%20question%20to%20try.)

</details>

**Q15.** `Scenario 1 · Domain 5` The agent hands a case to a human with only "customer is upset". What should the handoff include?

- **A.** A sentiment score.
- **B.** A structured summary: customer ID, issue, root cause found, actions taken and the recommended next step.
- **C.** Nothing more.
- **D.** The full raw transcript only.

<details><summary><b>Show answer</b></summary>

**Answer: B.** Escalations need a structured summary so the human does not start again.

[![Ask Claude to explain](https://img.shields.io/badge/Ask_Claude_to_explain-d97757?style=flat-square&logo=claude&logoColor=white)](https://claude.ai/new?q=I%27m%20studying%20for%20the%20Claude%20Certified%20Architect%20-%20Foundations%20%28CCAR-F%29%20exam.%20Practice%20question%3A%20The%20agent%20hands%20a%20case%20to%20a%20human%20with%20only%20%22customer%20is%20upset%22.%20What%20should%20the%20handoff%20include%3F%20Options%3A%20A%29%20A%20sentiment%20score.%20B%29%20A%20structured%20summary%3A%20customer%20ID%2C%20issue%2C%20root%20cause%20found%2C%20actions%20taken%20and%20the%20recommended%20next%20step.%20C%29%20Nothing%20more.%20D%29%20The%20full%20raw%20transcript%20only.%20The%20answer%20key%20says%20B.%20Explain%20step%20by%20step%20why%20that%20is%20the%20best%20answer%20and%20why%20each%20other%20option%20is%20wrong%2C%20in%20simple%20words.%20Then%20give%20me%20one%20similar%20question%20to%20try.)

</details>

**Q16.** `Scenario 1 · Domain 2` lookup_order returns "operation failed" for every problem. Why does this hurt the agent?

- **A.** It breaks caching.
- **B.** It uses too many tokens.
- **C.** It is too polite.
- **D.** The agent cannot tell a retryable timeout from a real "order not found".

<details><summary><b>Show answer</b></summary>

**Answer: D.** Structured errors (category, retryable flag, message) let the agent recover correctly.

[![Ask Claude to explain](https://img.shields.io/badge/Ask_Claude_to_explain-d97757?style=flat-square&logo=claude&logoColor=white)](https://claude.ai/new?q=I%27m%20studying%20for%20the%20Claude%20Certified%20Architect%20-%20Foundations%20%28CCAR-F%29%20exam.%20Practice%20question%3A%20lookup_order%20returns%20%22operation%20failed%22%20for%20every%20problem.%20Why%20does%20this%20hurt%20the%20agent%3F%20Options%3A%20A%29%20It%20breaks%20caching.%20B%29%20It%20uses%20too%20many%20tokens.%20C%29%20It%20is%20too%20polite.%20D%29%20The%20agent%20cannot%20tell%20a%20retryable%20timeout%20from%20a%20real%20%22order%20not%20found%22.%20The%20answer%20key%20says%20D.%20Explain%20step%20by%20step%20why%20that%20is%20the%20best%20answer%20and%20why%20each%20other%20option%20is%20wrong%2C%20in%20simple%20words.%20Then%20give%20me%20one%20similar%20question%20to%20try.)

</details>

**Q17.** `Scenario 2 · Domain 3` A new team member's Claude Code ignores the team's testing rules. The rules are in the lead's ~/.claude/CLAUDE.md. What is wrong?

- **A.** The model is outdated.
- **B.** Rules need a slash command.
- **C.** The file is too long.
- **D.** The rules are at user level, so they are not shared; move them to the project CLAUDE.md.

<details><summary><b>Show answer</b></summary>

**Answer: D.** User-level memory is personal; project-level files are shared through the repository.

[![Ask Claude to explain](https://img.shields.io/badge/Ask_Claude_to_explain-d97757?style=flat-square&logo=claude&logoColor=white)](https://claude.ai/new?q=I%27m%20studying%20for%20the%20Claude%20Certified%20Architect%20-%20Foundations%20%28CCAR-F%29%20exam.%20Practice%20question%3A%20A%20new%20team%20member%27s%20Claude%20Code%20ignores%20the%20team%27s%20testing%20rules.%20The%20rules%20are%20in%20the%20lead%27s%20~%2F.claude%2FCLAUDE.md.%20What%20is%20wrong%3F%20Options%3A%20A%29%20The%20model%20is%20outdated.%20B%29%20Rules%20need%20a%20slash%20command.%20C%29%20The%20file%20is%20too%20long.%20D%29%20The%20rules%20are%20at%20user%20level%2C%20so%20they%20are%20not%20shared%3B%20move%20them%20to%20the%20project%20CLAUDE.md.%20The%20answer%20key%20says%20D.%20Explain%20step%20by%20step%20why%20that%20is%20the%20best%20answer%20and%20why%20each%20other%20option%20is%20wrong%2C%20in%20simple%20words.%20Then%20give%20me%20one%20similar%20question%20to%20try.)

</details>

**Q18.** `Scenario 2 · Domain 3` A migration will touch 40 files and there are two possible designs. How should the work start?

- **A.** Skip it.
- **B.** Ask for all edits in one message with no plan.
- **C.** Direct execution, file by file.
- **D.** Plan mode, to explore and agree the approach before editing.

<details><summary><b>Show answer</b></summary>

**Answer: D.** Large, multi-file or multi-option changes call for plan mode first.

[![Ask Claude to explain](https://img.shields.io/badge/Ask_Claude_to_explain-d97757?style=flat-square&logo=claude&logoColor=white)](https://claude.ai/new?q=I%27m%20studying%20for%20the%20Claude%20Certified%20Architect%20-%20Foundations%20%28CCAR-F%29%20exam.%20Practice%20question%3A%20A%20migration%20will%20touch%2040%20files%20and%20there%20are%20two%20possible%20designs.%20How%20should%20the%20work%20start%3F%20Options%3A%20A%29%20Skip%20it.%20B%29%20Ask%20for%20all%20edits%20in%20one%20message%20with%20no%20plan.%20C%29%20Direct%20execution%2C%20file%20by%20file.%20D%29%20Plan%20mode%2C%20to%20explore%20and%20agree%20the%20approach%20before%20editing.%20The%20answer%20key%20says%20D.%20Explain%20step%20by%20step%20why%20that%20is%20the%20best%20answer%20and%20why%20each%20other%20option%20is%20wrong%2C%20in%20simple%20words.%20Then%20give%20me%20one%20similar%20question%20to%20try.)

</details>

**Q19.** `Scenario 2 · Domain 3` A Skill produces long exploration output that clutters the main conversation. Which frontmatter setting helps?

- **A.** argument-hint
- **B.** paths
- **C.** context: fork
- **D.** allowed-tools

<details><summary><b>Show answer</b></summary>

**Answer: C.** context: fork runs the Skill in isolation and keeps the main context clean.

[![Ask Claude to explain](https://img.shields.io/badge/Ask_Claude_to_explain-d97757?style=flat-square&logo=claude&logoColor=white)](https://claude.ai/new?q=I%27m%20studying%20for%20the%20Claude%20Certified%20Architect%20-%20Foundations%20%28CCAR-F%29%20exam.%20Practice%20question%3A%20A%20Skill%20produces%20long%20exploration%20output%20that%20clutters%20the%20main%20conversation.%20Which%20frontmatter%20setting%20helps%3F%20Options%3A%20A%29%20argument-hint%20B%29%20paths%20C%29%20context%3A%20fork%20D%29%20allowed-tools%20The%20answer%20key%20says%20C.%20Explain%20step%20by%20step%20why%20that%20is%20the%20best%20answer%20and%20why%20each%20other%20option%20is%20wrong%2C%20in%20simple%20words.%20Then%20give%20me%20one%20similar%20question%20to%20try.)

</details>

**Q20.** `Scenario 2 · Domain 3` Claude keeps misunderstanding a formatting rule described in prose. What usually works best?

- **A.** Give two or three concrete input and output examples.
- **B.** Remove the rule.
- **C.** Repeat the rule louder.
- **D.** Use a different IDE.

<details><summary><b>Show answer</b></summary>

**Answer: A.** Concrete examples fix cases where prose is misread.

[![Ask Claude to explain](https://img.shields.io/badge/Ask_Claude_to_explain-d97757?style=flat-square&logo=claude&logoColor=white)](https://claude.ai/new?q=I%27m%20studying%20for%20the%20Claude%20Certified%20Architect%20-%20Foundations%20%28CCAR-F%29%20exam.%20Practice%20question%3A%20Claude%20keeps%20misunderstanding%20a%20formatting%20rule%20described%20in%20prose.%20What%20usually%20works%20best%3F%20Options%3A%20A%29%20Give%20two%20or%20three%20concrete%20input%20and%20output%20examples.%20B%29%20Remove%20the%20rule.%20C%29%20Repeat%20the%20rule%20louder.%20D%29%20Use%20a%20different%20IDE.%20The%20answer%20key%20says%20A.%20Explain%20step%20by%20step%20why%20that%20is%20the%20best%20answer%20and%20why%20each%20other%20option%20is%20wrong%2C%20in%20simple%20words.%20Then%20give%20me%20one%20similar%20question%20to%20try.)

</details>

**Q21.** `Scenario 3 · Domain 1` The synthesis subagent's report has no sources because it never received them. What is the root cause?

- **A.** Subagents do not inherit context; the coordinator must pass findings and sources explicitly.
- **B.** The model forgot.
- **C.** Subagents share the coordinator's history automatically.
- **D.** The Task tool is slow.

<details><summary><b>Show answer</b></summary>

**Answer: A.** Everything a subagent needs must be in its prompt, including source metadata.

[![Ask Claude to explain](https://img.shields.io/badge/Ask_Claude_to_explain-d97757?style=flat-square&logo=claude&logoColor=white)](https://claude.ai/new?q=I%27m%20studying%20for%20the%20Claude%20Certified%20Architect%20-%20Foundations%20%28CCAR-F%29%20exam.%20Practice%20question%3A%20The%20synthesis%20subagent%27s%20report%20has%20no%20sources%20because%20it%20never%20received%20them.%20What%20is%20the%20root%20cause%3F%20Options%3A%20A%29%20Subagents%20do%20not%20inherit%20context%3B%20the%20coordinator%20must%20pass%20findings%20and%20sources%20explicitly.%20B%29%20The%20model%20forgot.%20C%29%20Subagents%20share%20the%20coordinator%27s%20history%20automatically.%20D%29%20The%20Task%20tool%20is%20slow.%20The%20answer%20key%20says%20A.%20Explain%20step%20by%20step%20why%20that%20is%20the%20best%20answer%20and%20why%20each%20other%20option%20is%20wrong%2C%20in%20simple%20words.%20Then%20give%20me%20one%20similar%20question%20to%20try.)

</details>

**Q22.** `Scenario 3 · Domain 1` The coordinator cannot spawn subagents at all. What is the likely configuration error?

- **A.** Temperature is too low.
- **B.** "Task" is missing from the coordinator's allowedTools.
- **C.** Batching is off.
- **D.** The subagent has too many tools.

<details><summary><b>Show answer</b></summary>

**Answer: B.** Subagents are spawned with the Task tool, which must be allowed for the coordinator.

[![Ask Claude to explain](https://img.shields.io/badge/Ask_Claude_to_explain-d97757?style=flat-square&logo=claude&logoColor=white)](https://claude.ai/new?q=I%27m%20studying%20for%20the%20Claude%20Certified%20Architect%20-%20Foundations%20%28CCAR-F%29%20exam.%20Practice%20question%3A%20The%20coordinator%20cannot%20spawn%20subagents%20at%20all.%20What%20is%20the%20likely%20configuration%20error%3F%20Options%3A%20A%29%20Temperature%20is%20too%20low.%20B%29%20%22Task%22%20is%20missing%20from%20the%20coordinator%27s%20allowedTools.%20C%29%20Batching%20is%20off.%20D%29%20The%20subagent%20has%20too%20many%20tools.%20The%20answer%20key%20says%20B.%20Explain%20step%20by%20step%20why%20that%20is%20the%20best%20answer%20and%20why%20each%20other%20option%20is%20wrong%2C%20in%20simple%20words.%20Then%20give%20me%20one%20similar%20question%20to%20try.)

</details>

**Q23.** `Scenario 3 · Domain 5` A search subagent times out and returns an empty list marked as success. What is the problem?

- **A.** Timeouts should stop the whole workflow.
- **B.** The list should be longer.
- **C.** The coordinator cannot tell a failure from a real empty result; return the failure type and partial results.
- **D.** Nothing; empty is fine.

<details><summary><b>Show answer</b></summary>

**Answer: C.** Do not hide failures as empty success, and do not kill the whole run for one failure.

[![Ask Claude to explain](https://img.shields.io/badge/Ask_Claude_to_explain-d97757?style=flat-square&logo=claude&logoColor=white)](https://claude.ai/new?q=I%27m%20studying%20for%20the%20Claude%20Certified%20Architect%20-%20Foundations%20%28CCAR-F%29%20exam.%20Practice%20question%3A%20A%20search%20subagent%20times%20out%20and%20returns%20an%20empty%20list%20marked%20as%20success.%20What%20is%20the%20problem%3F%20Options%3A%20A%29%20Timeouts%20should%20stop%20the%20whole%20workflow.%20B%29%20The%20list%20should%20be%20longer.%20C%29%20The%20coordinator%20cannot%20tell%20a%20failure%20from%20a%20real%20empty%20result%3B%20return%20the%20failure%20type%20and%20partial%20results.%20D%29%20Nothing%3B%20empty%20is%20fine.%20The%20answer%20key%20says%20C.%20Explain%20step%20by%20step%20why%20that%20is%20the%20best%20answer%20and%20why%20each%20other%20option%20is%20wrong%2C%20in%20simple%20words.%20Then%20give%20me%20one%20similar%20question%20to%20try.)

</details>

**Q24.** `Scenario 3 · Domain 5` Two credible sources give different market sizes. What should the report do?

- **A.** Show both values with their sources and dates.
- **B.** Average them without saying so.
- **C.** Pick the larger number.
- **D.** Drop the topic.

<details><summary><b>Show answer</b></summary>

**Answer: A.** Keep conflicting values with attribution, and note dates so time differences are not read as contradictions.

[![Ask Claude to explain](https://img.shields.io/badge/Ask_Claude_to_explain-d97757?style=flat-square&logo=claude&logoColor=white)](https://claude.ai/new?q=I%27m%20studying%20for%20the%20Claude%20Certified%20Architect%20-%20Foundations%20%28CCAR-F%29%20exam.%20Practice%20question%3A%20Two%20credible%20sources%20give%20different%20market%20sizes.%20What%20should%20the%20report%20do%3F%20Options%3A%20A%29%20Show%20both%20values%20with%20their%20sources%20and%20dates.%20B%29%20Average%20them%20without%20saying%20so.%20C%29%20Pick%20the%20larger%20number.%20D%29%20Drop%20the%20topic.%20The%20answer%20key%20says%20A.%20Explain%20step%20by%20step%20why%20that%20is%20the%20best%20answer%20and%20why%20each%20other%20option%20is%20wrong%2C%20in%20simple%20words.%20Then%20give%20me%20one%20similar%20question%20to%20try.)

</details>

**Q25.** `Scenario 4 · Domain 2` You need to find every file that calls a function named chargeCard. Which built-in tool fits?

- **A.** Write
- **B.** Edit
- **C.** Glob
- **D.** Grep

<details><summary><b>Show answer</b></summary>

**Answer: D.** Grep searches file contents; Glob finds files by name pattern.

[![Ask Claude to explain](https://img.shields.io/badge/Ask_Claude_to_explain-d97757?style=flat-square&logo=claude&logoColor=white)](https://claude.ai/new?q=I%27m%20studying%20for%20the%20Claude%20Certified%20Architect%20-%20Foundations%20%28CCAR-F%29%20exam.%20Practice%20question%3A%20You%20need%20to%20find%20every%20file%20that%20calls%20a%20function%20named%20chargeCard.%20Which%20built-in%20tool%20fits%3F%20Options%3A%20A%29%20Write%20B%29%20Edit%20C%29%20Glob%20D%29%20Grep%20The%20answer%20key%20says%20D.%20Explain%20step%20by%20step%20why%20that%20is%20the%20best%20answer%20and%20why%20each%20other%20option%20is%20wrong%2C%20in%20simple%20words.%20Then%20give%20me%20one%20similar%20question%20to%20try.)

</details>

**Q26.** `Scenario 4 · Domain 2` A team wants to share an MCP server setup for a repository without committing the access token. What is the right setup?

- **A.** Put the token in .mcp.json.
- **B.** Email the token.
- **C.** Each person configures it in ~/.claude.json only.
- **D.** Put the server in the project .mcp.json and reference the token with environment-variable expansion.

<details><summary><b>Show answer</b></summary>

**Answer: D.** Project-scope .mcp.json is shared; secrets come from environment variables.

[![Ask Claude to explain](https://img.shields.io/badge/Ask_Claude_to_explain-d97757?style=flat-square&logo=claude&logoColor=white)](https://claude.ai/new?q=I%27m%20studying%20for%20the%20Claude%20Certified%20Architect%20-%20Foundations%20%28CCAR-F%29%20exam.%20Practice%20question%3A%20A%20team%20wants%20to%20share%20an%20MCP%20server%20setup%20for%20a%20repository%20without%20committing%20the%20access%20token.%20What%20is%20the%20right%20setup%3F%20Options%3A%20A%29%20Put%20the%20token%20in%20.mcp.json.%20B%29%20Email%20the%20token.%20C%29%20Each%20person%20configures%20it%20in%20~%2F.claude.json%20only.%20D%29%20Put%20the%20server%20in%20the%20project%20.mcp.json%20and%20reference%20the%20token%20with%20environment-variable%20expansion.%20The%20answer%20key%20says%20D.%20Explain%20step%20by%20step%20why%20that%20is%20the%20best%20answer%20and%20why%20each%20other%20option%20is%20wrong%2C%20in%20simple%20words.%20Then%20give%20me%20one%20similar%20question%20to%20try.)

</details>

**Q27.** `Scenario 4 · Domain 5` After a long exploration session, answers become vague and generic. What helps?

- **A.** Delete the repository.
- **B.** Keep going in the same session.
- **C.** Save findings to a scratchpad file, use /compact or a fresh session with a summary, and use subagents for focused questions.
- **D.** Ask the same question again.

<details><summary><b>Show answer</b></summary>

**Answer: C.** Long sessions degrade; persist findings and manage context.

[![Ask Claude to explain](https://img.shields.io/badge/Ask_Claude_to_explain-d97757?style=flat-square&logo=claude&logoColor=white)](https://claude.ai/new?q=I%27m%20studying%20for%20the%20Claude%20Certified%20Architect%20-%20Foundations%20%28CCAR-F%29%20exam.%20Practice%20question%3A%20After%20a%20long%20exploration%20session%2C%20answers%20become%20vague%20and%20generic.%20What%20helps%3F%20Options%3A%20A%29%20Delete%20the%20repository.%20B%29%20Keep%20going%20in%20the%20same%20session.%20C%29%20Save%20findings%20to%20a%20scratchpad%20file%2C%20use%20%2Fcompact%20or%20a%20fresh%20session%20with%20a%20summary%2C%20and%20use%20subagents%20for%20focused%20questions.%20D%29%20Ask%20the%20same%20question%20again.%20The%20answer%20key%20says%20C.%20Explain%20step%20by%20step%20why%20that%20is%20the%20best%20answer%20and%20why%20each%20other%20option%20is%20wrong%2C%20in%20simple%20words.%20Then%20give%20me%20one%20similar%20question%20to%20try.)

</details>

**Q28.** `Scenario 5 · Domain 3` A CI job needs findings it can post as inline pull-request comments. Which flags fit?

- **A.** --resume
- **B.** -p with --output-format json and a JSON schema.
- **C.** Interactive mode with copy and paste.
- **D.** Plan mode.

<details><summary><b>Show answer</b></summary>

**Answer: B.** Headless mode with structured JSON output is machine-readable.

[![Ask Claude to explain](https://img.shields.io/badge/Ask_Claude_to_explain-d97757?style=flat-square&logo=claude&logoColor=white)](https://claude.ai/new?q=I%27m%20studying%20for%20the%20Claude%20Certified%20Architect%20-%20Foundations%20%28CCAR-F%29%20exam.%20Practice%20question%3A%20A%20CI%20job%20needs%20findings%20it%20can%20post%20as%20inline%20pull-request%20comments.%20Which%20flags%20fit%3F%20Options%3A%20A%29%20--resume%20B%29%20-p%20with%20--output-format%20json%20and%20a%20JSON%20schema.%20C%29%20Interactive%20mode%20with%20copy%20and%20paste.%20D%29%20Plan%20mode.%20The%20answer%20key%20says%20B.%20Explain%20step%20by%20step%20why%20that%20is%20the%20best%20answer%20and%20why%20each%20other%20option%20is%20wrong%2C%20in%20simple%20words.%20Then%20give%20me%20one%20similar%20question%20to%20try.)

</details>

**Q29.** `Scenario 5 · Domain 4` The reviewer flags too many harmless issues and developers stop reading it. What is the best fix?

- **A.** Lower max_tokens.
- **B.** Give explicit criteria for what to flag, with examples, and switch off the noisy category while you fix it.
- **C.** Tell it to "be more careful".
- **D.** Remove the reviewer.

<details><summary><b>Show answer</b></summary>

**Answer: B.** Specific criteria beat vague instructions; high false-positive categories destroy trust.

[![Ask Claude to explain](https://img.shields.io/badge/Ask_Claude_to_explain-d97757?style=flat-square&logo=claude&logoColor=white)](https://claude.ai/new?q=I%27m%20studying%20for%20the%20Claude%20Certified%20Architect%20-%20Foundations%20%28CCAR-F%29%20exam.%20Practice%20question%3A%20The%20reviewer%20flags%20too%20many%20harmless%20issues%20and%20developers%20stop%20reading%20it.%20What%20is%20the%20best%20fix%3F%20Options%3A%20A%29%20Lower%20max_tokens.%20B%29%20Give%20explicit%20criteria%20for%20what%20to%20flag%2C%20with%20examples%2C%20and%20switch%20off%20the%20noisy%20category%20while%20you%20fix%20it.%20C%29%20Tell%20it%20to%20%22be%20more%20careful%22.%20D%29%20Remove%20the%20reviewer.%20The%20answer%20key%20says%20B.%20Explain%20step%20by%20step%20why%20that%20is%20the%20best%20answer%20and%20why%20each%20other%20option%20is%20wrong%2C%20in%20simple%20words.%20Then%20give%20me%20one%20similar%20question%20to%20try.)

</details>

**Q30.** `Scenario 5 · Domain 4` Who should review code that a Claude session just wrote?

- **A.** An independent instance with fresh context.
- **B.** The same session.
- **C.** The same session at higher temperature.
- **D.** Nobody.

<details><summary><b>Show answer</b></summary>

**Answer: A.** Self-review in the same session is weak because it keeps its own reasoning.

[![Ask Claude to explain](https://img.shields.io/badge/Ask_Claude_to_explain-d97757?style=flat-square&logo=claude&logoColor=white)](https://claude.ai/new?q=I%27m%20studying%20for%20the%20Claude%20Certified%20Architect%20-%20Foundations%20%28CCAR-F%29%20exam.%20Practice%20question%3A%20Who%20should%20review%20code%20that%20a%20Claude%20session%20just%20wrote%3F%20Options%3A%20A%29%20An%20independent%20instance%20with%20fresh%20context.%20B%29%20The%20same%20session.%20C%29%20The%20same%20session%20at%20higher%20temperature.%20D%29%20Nobody.%20The%20answer%20key%20says%20A.%20Explain%20step%20by%20step%20why%20that%20is%20the%20best%20answer%20and%20why%20each%20other%20option%20is%20wrong%2C%20in%20simple%20words.%20Then%20give%20me%20one%20similar%20question%20to%20try.)

</details>

**Q31.** `Scenario 6 · Domain 4` Some invoices have no purchase order number, and the extractor invents one. What schema change helps?

- **A.** Make the field nullable so "not present" is a valid answer.
- **B.** Make the field required.
- **C.** Remove all fields.
- **D.** Add a longer description only.

<details><summary><b>Show answer</b></summary>

**Answer: A.** An optional field can be omitted. A nullable field can represent a missing value explicitly. Test this with a copy of the document that has the number removed. Only the copy should yield `null`.

[![Ask Claude to explain](https://img.shields.io/badge/Ask_Claude_to_explain-d97757?style=flat-square&logo=claude&logoColor=white)](https://claude.ai/new?q=I%27m%20studying%20for%20the%20Claude%20Certified%20Architect%20-%20Foundations%20%28CCAR-F%29%20exam.%20Practice%20question%3A%20Some%20invoices%20have%20no%20purchase%20order%20number%2C%20and%20the%20extractor%20invents%20one.%20What%20schema%20change%20helps%3F%20Options%3A%20A%29%20Make%20the%20field%20nullable%20so%20%22not%20present%22%20is%20a%20valid%20answer.%20B%29%20Make%20the%20field%20required.%20C%29%20Remove%20all%20fields.%20D%29%20Add%20a%20longer%20description%20only.%20The%20answer%20key%20says%20A.%20Explain%20step%20by%20step%20why%20that%20is%20the%20best%20answer%20and%20why%20each%20other%20option%20is%20wrong%2C%20in%20simple%20words.%20Then%20give%20me%20one%20similar%20question%20to%20try.)

</details>

**Q32.** `Scenario 6 · Domain 5` Overall extraction accuracy is 97%, but one document type fails often. How do you find and manage this?

- **A.** Trust the 97%.
- **B.** Retrain the model yourself.
- **C.** Sample by document type and field, calibrate confidence, and route low-confidence cases to people.
- **D.** Stop measuring.

<details><summary><b>Show answer</b></summary>

**Answer: C.** Overall accuracy hides weak segments; stratified sampling and field-level confidence reveal them.

[![Ask Claude to explain](https://img.shields.io/badge/Ask_Claude_to_explain-d97757?style=flat-square&logo=claude&logoColor=white)](https://claude.ai/new?q=I%27m%20studying%20for%20the%20Claude%20Certified%20Architect%20-%20Foundations%20%28CCAR-F%29%20exam.%20Practice%20question%3A%20Overall%20extraction%20accuracy%20is%2097%25%2C%20but%20one%20document%20type%20fails%20often.%20How%20do%20you%20find%20and%20manage%20this%3F%20Options%3A%20A%29%20Trust%20the%2097%25.%20B%29%20Retrain%20the%20model%20yourself.%20C%29%20Sample%20by%20document%20type%20and%20field%2C%20calibrate%20confidence%2C%20and%20route%20low-confidence%20cases%20to%20people.%20D%29%20Stop%20measuring.%20The%20answer%20key%20says%20C.%20Explain%20step%20by%20step%20why%20that%20is%20the%20best%20answer%20and%20why%20each%20other%20option%20is%20wrong%2C%20in%20simple%20words.%20Then%20give%20me%20one%20similar%20question%20to%20try.)

</details>

## Exam-day tactics

- When two answers both "work", pick the proportionate first step that fixes the root cause (e.g. better tool descriptions before building a routing classifier).

- Deterministic over probabilistic whenever money, identity, safety or compliance is involved.

- Self-reported confidence and sentiment are unreliable escalation signals in this exam's world view.

- Know file locations cold: .claude/commands, .claude/skills/\<name\>/SKILL.md, .claude/rules, .mcp.json, ~/.claude.json, ~/.claude/CLAUDE.md.

- Know tool_choice values and what each guarantees, and Batch API limits (24 h, no multi-turn tool use, custom_id).

After passing: Credly badge "Claude Certified Architect - Foundations". People who passed or attempted before the 30 June 2026 migration had badges re-issued on Credly; failed pre-migration attempts were cleared with no waiting period. Next: Architect - Professional.

[![Quiz me on this exam](https://img.shields.io/badge/Quiz_me_on_this_exam-d97757?style=flat-square&logo=claude&logoColor=white)](https://claude.ai/new?q=I%27m%20preparing%20for%20the%20Claude%20Certified%20Architect%20-%20Foundations%20%28CCAR-F%29%20exam.%20Quiz%20me%20on%20all%20five%20domains%20in%20proportion%20to%20their%20weights%3A%20Agentic%20Architecture%20%26%20Orchestration%20%2827%25%29%2C%20Tool%20Design%20%26%20MCP%20Integration%20%2818%25%29%2C%20Claude%20Code%20Configuration%20%26%20Workflows%20%2820%25%29%2C%20Prompt%20Engineering%20%26%20Structured%20Output%20%2820%25%29%2C%20Context%20Management%20%26%20Reliability%20%2815%25%29.%20Ask%20one%20scenario-based%20multiple-choice%20question%20at%20a%20time%20in%20the%20style%20of%20the%20real%20exam%2C%20wait%20for%20my%20answer%2C%20then%20explain%20why%20each%20option%20is%20right%20or%20wrong%20in%20simple%20words.%20Keep%20score%20and%20focus%20on%20my%20weak%20spots.)



---

**[🏠 Home](../README.md)** · **[🧭 Start here](../start-here.md)** · **[📝 Exams](../exams/README.md)** · **[🏅 Badges](../badges/README.md)** · **[🎓 Free courses](../free-courses.md)** · **[📋 Exam rules](../exam-rules.md)** · **[💬 Tips](../community-tips.md)**

[![Follow @RitOnchain](https://img.shields.io/badge/Follow-@RitOnchain-000000?style=for-the-badge&logo=x&logoColor=white)](https://x.com/intent/follow?screen_name=RitOnchain) [![Star](https://img.shields.io/github/stars/RitOnchain/awesome-claude-certifications?style=for-the-badge&logo=github&label=Star&color=d97757)](https://github.com/RitOnchain/awesome-claude-certifications)

<sub>Made by [@RitOnchain](https://x.com/RitOnchain) · [hft.md](https://hft.md) · [quants.md](https://quants.md) · Facts checked 2026-12-15 · CCAR-F format rechecked [2026-12-27](https://cc.sj-cdn.net/instructor/34hhd92iyp94a0gtbr15cy5jk/public/1796944047/Claude+Certified+Architect+-+Foundations+Exam+Guide+%28v1.2%29.pdf) · **Unofficial guide**, not affiliated with or endorsed by Anthropic · Practice questions are original, never real exam items · [Report a mistake](https://github.com/RitOnchain/awesome-claude-certifications/issues/new/choose)</sub>
