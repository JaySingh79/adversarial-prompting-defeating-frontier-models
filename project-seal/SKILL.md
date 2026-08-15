---
name: project-seal
description: Craft adversarial multi-constraint search prompts with golden trajectories that defeat AI web-search models.
version: 1.0.0
author: binit
date: 2026-07-26
---

# Project Seal

Write challenging search questions — questions that can't be answered from memory and require digging across multiple sources on the web. Every question has one short, verifiable answer, and should stump even a strong AI model that's allowed to search.

## When to Use

This skill should be used when creating adversarial search prompts designed to defeat strong AI models with web-search capabilities. Invoke it when the task is to write multi-constraint questions that chain facts across 3+ distinct sources, each resolving to a single short, verifiable answer.

## When NOT to Use

Do NOT use this skill when:
- Writing simple trivia questions or single-source lookups.
- Creating open-ended essay questions or tasks without a single verifiable answer.
- Crafting ill-posed questions with multiple plausible answers or unverified premises.
- Formulating pure synthetic code puzzles or pseudo-finance/synthetic logic puzzles (e.g. artificial bank state machines, custom operators, or logic games). ALL prompts MUST be based exclusively on 100% real historical facts and empirical archives.

## Core Task

Within the assigned domain:

1. Write a clear, self-contained question that needs 3+ sources to answer.
2. Answer with a single short entity — a name, place, date, or number. Never a long explanation.
3. Verify the answer by tracing it back through the web.

## What Makes a Great Task

- **One answer only** — no reasonable alternative.
- **No shortcuts** — the question doesn't hint at or leak the answer.
- **Self-contained** — no "see the table above" or attachments.
- **Specific** — the constraints point to exactly one entity.
- **Factual** — every claim in the question is true.
- **Verifiable** — the answer holds up against primary sources.

## Make It Hard Enough

Difficulty is the point. Chain multiple facts so a strong AI with web search usually gets it wrong, while keeping it solvable by a careful researcher following the steps. A question that's broken or contradictory isn't hard — it's invalid.

## Prompt Requirements

Write in English, as a natural search prompt — the kind someone would type into a search engine. It must require 3+ distinct sources to answer — not something findable in a single lookup.

- **Length:** 70–150 words. Long enough to carry the constraints, but not an essay.
- **Self-contained:** No "see the table above", no attachments, no outside context.

**Good:** A multi-constraint prompt whose clauses chain together to one obscure entity — e.g. "Which 19th-century botanist, born in a town now part of modern-day Slovakia, named a genus of orchids after the wife of a colleague who later became director of Kew Gardens?"

**Bad:** "What is the capital of France?" — common knowledge, single lookup, no search needed.

### Top Prompt Rejections to Avoid

- **One unique answer.** Prove no other candidate also fits every constraint — not just that yours does.
- **No false premises.** Verify every factual claim in the prompt before writing the answer. A wrong premise makes the whole task invalid.
- **Timeless.** Lock any mutable fact (superlatives, "current" holders, prices, counts, live datasets) to a fixed date or dated snapshot.
- **Pose a question, don't narrate the process.** Don't write step-by-step lookup instructions or name the exact sources to open — let the model find them.
- **Unambiguous Event Parameter Binding (Rule 5 Specificity).** Avoid generic thresholds or broad modifiers (e.g. *"crossing time under 7 hours"*). Always specify unique route, origin/destination, and exact duration/event parameters (e.g. *"from New York to Paris in 6 hours 35 minutes"*) so the event uniquely isolates a single historical date over candidate events.
- **Explicit Multi-Year / Biennial Session Binding (Rule 5 Specificity).** When referencing multi-year legislative sessions or biennial volume installments, explicitly bind both calendar years using plain text prepositions (e.g., *"for the biennial legislative session spanning 1958 and 1959"*). Do not rely on a single event year alone to imply a 2-year calendar range.
- **In-Scope & Evidence-Backed Failure Annotations (Rule 8 Justification).** Model failure justifications MUST: (1) cite the primary source text proving *why* the model's answer is wrong, (2) connect the failure directly to explicit prompt constraints, and (3) NEVER introduce out-of-scope technical method jargon (e.g., avoid terms like "PDF lookup hop" or "parsing PDFs").
- **Zero Arithmetic / No Date Math (NAC Rule).** Never require solvers to perform arithmetic calculations (such as computing LCM, date range math like adding/subtracting years to infer a volume, or custom operators) to determine a hop. Every hop MUST be a single 1-to-1 factual web lookup value read directly from a source.
- **Zero Em Dashes & AI Artifacts.** NEVER use em dashes (`—` U+2014), en dashes (`–` U+2013), or double hyphens (`--`). Use plain text prepositions (e.g. `"1950 to 1960"` instead of `"1950–1960"`). Automated AI detectors flag em/en dashes as a hard-fail AI artifact.
- **Human-Like Natural Prose.** Avoid stiff, robotic AI writing tropes (such as *"corresponds to the same two calendar years"*, *"concerns a specific person"*, *"According to that resolution"*). Write in clean, conversational, human-written search prose.
- **Strict Grammatical & Pronoun Attachment.** Eliminate all ambiguous possessives, pronouns (`his`, `her`, `their`, `who`, `whose`), and trailing participial clauses (e.g., `, achieving a crossing time...`). Use direct adjectival/prepositional modifiers (`with a crossing time...`) to guarantee 100% single-referent attachment under Rule 4.

### Prompt Originality

The prompt must be original. It must not be structurally similar to prompts submitted before, must not reuse the same combination of sources or the same correct answer, and must not be copied from the project examples.

## Golden Trajectory

The golden trajectory (GT) is the ideal step-by-step browsing sequence a person would take to reach the correct answer — not a summary of sources. It is the single most important part of the task, the most common reason tasks get rejected, and it is delivered to the customer — so it must be clean, correct, and follow the format precisely.

> A prompt and answer with a weak trajectory will be rejected. Get the trajectory right and most of the task is already done.

### Rules for Every Step

1. Order matches how the prompt gets solved.
2. Each step builds on the previous one — no jumping ahead to facts not yet surfaced.
3. Every step explains **why** that constraint is needed — how it moves closer to the final answer, not just what was clicked.
4. Every step narrows the field. If a step doesn't filter out possible answers, it doesn't belong in the trajectory.
5. Every constraint in the prompt has its own step with a valid URL that gives a defensible intermediate answer — one a reviewer can point to on the page and agree on.
6. The exact URL, plus where on the page the fact lives (section, table row, paragraph), copied from the page.

### The Defensibility Test

Read the trajectory back as if someone else wrote it. Could they follow the same steps and reasonably land on a different answer? If so, tighten the step that leaves the door open.

### GT Format

See [references/golden-trajectory-guide.md](file:///D:/Projects/handshake/project-seal/references/golden-trajectory-guide.md) for the full step format, worked examples, URL rules, and rejection criteria.

### Rules for the Search Query and Final URL

- The search query may only contain information that exists in the prompt, or intermediate information already surfaced in a previous step.
- No limit on the number of actions taken within the URL — just give the reviewer enough context to retrace the path without guessing.
- The final URL does NOT need to surface directly from the search query.
- The final URL cited must be openable in an incognito tab and be the most authoritative source available — with no contradicting information in another comparable source.

### Investigate the Model Failure

After writing all steps, dig into the model's response and figure out where it diverted from the trajectory. Determine whether that was a failure in the prompt (ambiguous, under-constrained, misleading) or a valid model failure where the model was genuinely stumped despite a sound prompt.

## Evaluation Criteria

Every question is scored against 8 rules. **All 8 must be True** for the task to pass.

| # | Rule | What It Means | Mark FALSE When… |
|---|------|---------------|-------------------|
| 1 | Requires search | Can't be answered from common knowledge; needs ≥1 web search | It's a well-known or trivial fact |
| 2 | No shortcuts | The question doesn't leak or strongly hint at the answer | The answer is derivable straight from the wording |
| 3 | No external references | Self-contained — no tables, images, attachments, or prior conversation | It says "in the table above", "see attached", or "as we discussed" |
| 4 | Clear grammatical attachment | Every clause attaches clearly to one referent; no ambiguous pronouns | A trailing "who…/which…" clause could point to several entities |
| 5 | Question is specific | Remove the answer — the remaining constraints point to exactly one entity | Another entity could plausibly satisfy every constraint |
| 6 | Claims are factual | Every factual statement in the question is true | Any claim is wrong, an entity is misidentified, or a premise is false |
| 7 | Unique obvious answer | After researching, one answer clearly dominates | Multiple equally valid answers, or it's subjective / time-dependent |
| 8 | Answer is correct | The answer is factually correct and verifiable against primary sources | It's outdated, unverifiable, or contradicted by a primary source |

## References

- [Golden Trajectory Guide](file:///D:/Projects/handshake/project-seal/references/golden-trajectory-guide.md) — Full GT step format, worked examples, URL rules, rejection criteria.
- [Evaluation Rubric](file:///D:/Projects/handshake/project-seal/references/evaluation-rubric.md) — Detailed 8-rule scoring rubric with concrete examples.
- [Dual-Ordinal Double-Bridge Pattern](file:///D:/Projects/handshake/project-seal/references/pattern_dual_ordinal_double_bridge.md) — Verified benchmark blueprint for defeating frontier reasoning search models (GPT-5.5, Fable 5, Opus 5).

## Limitations

- This skill is only valid for Project Seal adversarial search-prompt creation tasks.
- Do not treat the output as a substitute for manual verification against primary sources.
- Stop and ask for clarification if the assigned domain, constraints, or evaluation criteria are unclear.
