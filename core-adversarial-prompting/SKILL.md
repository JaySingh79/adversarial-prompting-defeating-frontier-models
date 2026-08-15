---
name: core-adversarial-prompting
description: Design, build, and verify high-difficulty adversarial prompts using the Compounding Orthogonal Retrieval (CORE) framework. Induce reasoning and retrieval breakdowns in advanced frontier models like Fable 5, Opus 5, and GPT 5.6 through tool evasion, implicit state transitions, zero-hit multi-document matrices, and compounding dependency chains.
version: 2.0.0
author: binit
date: 2026-07-31
---

# Core Adversarial Prompting (CORE Framework)

Design modern adversarial prompts that induce catastrophic reasoning, logic, and retrieval failures in advanced LLMs and reasoning engines (e.g., Fable 5, Opus 5, GPT 5.6, Gemini 3.1 Pro) by chaining precise, verifiable, cross-domain facts and natural language state transitions.

---

## When to Use

Use this skill when:
- Designing benchmark tasks or evaluation prompts to test frontier LLMs and search-enabled reasoning models.
- Building tool-evading, multi-hop search questions or complex logical state-tracking puzzles.
- Stress-testing LLM retrieval, multi-document synthesis, and autoregressive logic under compounding constraints.
- Crafting adversarial prompts for Project Seal or benchmark datasets requiring verifiable single-entity answers.

## When NOT to Use

Do NOT use this skill when:
- Writing simple or standard single-hop search queries easily resolved by a single search result.
- Designing subjective, open-ended, or opinion-based questions without a single verifiable answer.
- Crafting ill-posed or ambiguous riddles that lack mathematical or factual anchoring.
- Generating automated code evaluation tests that do not involve LLM adversarial prompting.

---

## Core Principles & Frontier Model Vulnerabilities (Fable 5, Opus 5, GPT 5.6)

Advanced frontier models (Fable 5, Opus 5, GPT 5.6) employ deep Chain-of-Thought (CoT), internal Python code interpreters, and multi-turn search agents. To defeat them, prompts must neutralize their specific capabilities across five core pillars:

### Phase 1: Unstructured Data Masking & Sandbox Evasion
* **Vulnerability Target**: Python code execution and web scraping tools (GPT 5.6, Opus 5).
* **Strategy**: Avoid formal logical/mathematical symbols (`XOR`, `NOR`, explicit state tables) that trigger automated Python script generation in CoT. Instead, embed state transitions and constraints into natural language narrative scenarios (e.g., Wall Street liquidity settlement rules, corporate governance mandates).
* **Implementation**: Base initial constraints on unstructured, qualitative, or analog data (e.g., exact phrasing on historical monuments, obscure municipal merger documents, unindexed physical artifacts).

### Phase 2: 0-Hit Multi-Document Matrix Architecture
* **Vulnerability Target**: Multi-query search aggregation and semantic clustering (Fable 5, Gemini 3.1 Pro).
* **Strategy**: Ensure that no single web query or webpage contains more than one node of the constraint chain. The entire prompt must return **0 search results** when searched verbatim.
* **Implementation**: Jump across non-overlapping knowledge domains (e.g., 19th-century banking history $\rightarrow$ military burial obscure folklore $\rightarrow$ naval ship command logs $\rightarrow$ foreign literature prizes).

### Phase 3: "House of Cards" Dependency & Path Binding
* **Vulnerability Target**: Semantic shortcut guessing and partial retrieval bypasses.
* **Strategy**: Eliminate path-independent anchors. If the final answer can be guessed directly from a famous entity mentioned in Hop 1 without resolving Hops 2 and 3, the model will bypass the chain. Every intermediate node must be strictly required to identify the subsequent node.
* **Implementation**: Use tight relational and temporal anchors ("On the exact day Entity A was inaugurated, Entity B was born in the town where Document C was signed").

### Phase 4: Multi-Name Collision & Decoy Traps
* **Vulnerability Target**: Entity disambiguation and attention-weighting heuristics (Opus 5, Fable 5).
* **Strategy**: Introduce intentional semantic and name collisions across hops (e.g., an Apache leader and a Filipino general who share the exact same surname/name across different centuries).
* **Implementation**: Force search models down high-probability decoy paths (e.g., famous U.S. generals killed in action) that satisfy 3 out of 4 constraints but fail on the exact intermediate node.

### Phase 5: Recency Bias & Autoregressive Drift Engines
* **Vulnerability Target**: Long-horizon CoT context retention and attention decay (GPT 5.6).
* **Strategy**: Conclude the prompt with heavy contextual emphasis on an adjacent, highly salient entity to trigger recency bias in the final response token generation.
* **Implementation**: For state-tracking tasks, scale the state-space beyond 30 states or require $\ge 6$ concurrent state update rounds to induce cumulative calculation drift in natural language CoT.

---

## Output Template

When generating an adversarial task, ALWAYS output the results using the following exact structure:

```markdown
# [Domain Name] Adversarial Task

## 📝 Prompt
[Insert the 70–150 word prompt incorporating the 5 CORE phases]

## 🎯 Correct Answer
[Insert the single short entity: name, date, place, or number]

## 🧭 Golden Trajectory (GT)
[Provide a step-by-step browsing sequence leading to the answer using the Search/Fetch/Verify/Filter pattern with exact URLs]

## 🧠 Model Failure Analysis
[Explain where advanced models (Fable 5, Opus 5, GPT 5.6) are expected to fail: tool evasion, 0-hit matrix, path-independent binding, decoy traps, or state drift]

## 🛡️ Self-Evaluation Rubric
[Verify the prompt against the 8 Project Seal evaluation rules in table format]
```

---

## Worked Example & Verification Checklist

Before publishing an adversarial prompt, run the **Frontier Verification Audit**:
1. **Verbatim Search Test**: Search the full prompt in Google. It MUST yield 0 direct answers.
2. **Sandbox Neutralization Test**: Verify that the prompt cannot be pasted directly into a Python interpreter without manual translation.
3. **Decoy Check**: Ensure at least one plausible decoy entity exists that model CoT will pick if it skips intermediate steps.
4. **8-Rule Compliance**: Verify all 8 Project Seal criteria (Requires search, No shortcuts, Self-contained, Clear attachment, Specific, Factual, Unique answer, Correct).

