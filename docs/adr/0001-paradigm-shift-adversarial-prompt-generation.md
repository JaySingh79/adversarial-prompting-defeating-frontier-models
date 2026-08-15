# ADR-0001: Paradigm Shift in Adversarial Prompt Generation for SOTA Reasoning Models (GPT-5.5 & Gemini 3.1 Pro)

## Status

Accepted

## Context

We are designing search-bound adversarial prompts for **Project Seal** aimed at evaluating and defeating SOTA reasoning models (e.g., GPT-5.5, Gemini 3.1 Pro, Fable 5). 

Prior prompt generation attempts relied on:
1. **Linear Serial Dependency Chains ($A \rightarrow B \rightarrow C \rightarrow D$):** E.g., identifying a company, extracting its CEO, looking up his birthplace, finding the county, and querying a river.
2. **Explicit Mathematical/Sorting Instructions:** E.g., sorting an array of 12 Dow Jones components alphabetically and taking the 5th element.

### Empirical Failure Analysis
Empirical benchmarking against SOTA models revealed a 100% bypass rate. Models resolved these prompts in 10–15 seconds because:
- **Chain-of-Thought (CoT) Deconstruction:** SOTA models excel at breaking a linear natural language prompt into atomic sub-goals. They execute sequential search tool calls ($A \rightarrow B$, then $B \rightarrow C$, then $C \rightarrow D$) without accumulating reasoning drift.
- **Search Tool Precision:** Queries like `"comes carrying a pack on his back"` or `"Long-Term Capital Management bank refused"` map directly to single Wikipedia pages, rendering linear obscurity ineffective.
- **Deterministic Math Execution:** Modern models do not slip on small array sorting or basic primality checks when explicitly instructed.

## Decision Drivers

* **Search Tool Resilience:** Must defeat models equipped with real-time web search and recursive tool loops.
* **CoT Exhaustion:** Must induce reasoning or retrieval failure without violating Project Seal's natural search prompt guidelines (70–150 words).
* **Zero Ambiguity & Strict Factuality:** Must maintain 100% factual correctness and point to exactly one unique entity.
* **No Linear Shortcuts:** Prompts must not be solvable by sequential 1-hop lookups.

## Considered Options

### Option 1: Deeper/Longer Linear Chains (10+ hops)
- **Pros:** Increases word count and manual lookup effort.
- **Cons:** **Failed in practice.** Search-enabled AI agents do not degrade over linear hops; they simply execute more search iterations sequentially.

### Option 2: Pure Procedural Logic & Synthetic State Tracking
- **Pros:** Evades search tools by making the puzzle a closed constraint satisfaction problem.
- **Cons:** **Violates Project Seal guidelines.** Project Seal requires natural, real-world search prompts answerable by web research, not synthetic logic puzzles.

### Option 3: Combinatorial Set Intersection & Polysemous Honeypot (CSIP-H) Architecture
- **Pros:** Forces non-linear multi-query set intersection ($S_1 \cap S_2 \cap S_3$), leverages semantic honeypots to hijack attention heads, and creates search noise that pollutes search engine results.
- **Cons:** Requires rigorous cross-verification of candidate set overlaps to guarantee exact 1-entity uniqueness.

## Decision

We will abandon the **Linear Serial Hop Model** ($A \rightarrow B \rightarrow C$) in favor of the **Combinatorial Set Intersection & Polysemous Honeypot (CSIP-H) Architecture**.

## Architecture & Implementation Principles

```
  [Constraint 1: Broad Set S1]  \
  [Constraint 2: Broad Set S2]   ===> Combinatorial Intersection (S1 ∩ S2 ∩ S3) ===> Unique Answer
  [Constraint 3: Broad Set S3]  /
                                 ^
                                 | (Interfered by)
                    [High-Salience Honeypot Trap]
```

### 1. Orthogonal Multi-Set Intersection ($S_1 \cap S_2 \cap S_3$)
Instead of linking entities serially ($A \rightarrow B$), the prompt imposes 3 or 4 independent, broad constraints directly on the target entity or its immediate parent:
- Querying Constraint 1 yields candidate set $S_1$ ($|S_1| \approx 50$).
- Querying Constraint 2 yields candidate set $S_2$ ($|S_2| \approx 30$).
- Querying Constraint 3 yields candidate set $S_3$ ($|S_3| \approx 20$).
- The target entity is the **unique element** in $S_1 \cap S_2 \cap S_3$.

*Why this defeats LLMs:* Search engines cannot perform set intersection across unstructured text documents. The LLM is forced to retrieve large lists into its context window and perform manual cross-referencing, triggering severe context management and attention failures.

### 2. High-Salience Honeypot / Counter-Attractor Integration
The prompt must feature a prominent, highly famous entity that satisfies 3 out of 4 constraints.
- *Mechanism:* Attention heads in GPT-5.5 and Gemini 3.1 Pro latch onto high-salience semantic clusters (e.g., Lehman Brothers, Enron, Wall Street 1929). The model's CoT scratchpad will prematurely commit to the honeypot entity, failing to notice a subtle negative or distinguishing constraint that disqualifies it.

### 3. Polysemous Homonym Search Noise
Target entities or intermediate filters must use words that double as ubiquitous everyday nouns or massive news headlines (e.g., "Ford", "Chase", "Union", "Target", "Alliance").
- *Mechanism:* Floods search API results with thousands of irrelevant commercial hits, breaking automated retrieval scrapers.

### 4. Implicit Negative & Exception Constraints
Include negative filters (e.g., "a company that never declared bankruptcy despite...", "the only founder who did not attend...").
- *Mechanism:* LLM search tools struggle with negative filtering because web search engines index presence of keywords, not absence.

## Consequences

### Positive
- **Search Tool Evasion:** Prevents 1-hop search engine shortcuts.
- **CoT Hijacking:** Leverages honeypot entities to induce premature model commitment and logical hallucination.
- **Project Seal Compliance:** Maintains natural language phrasing, factual accuracy, and 70–150 word length limits.

### Negative
- **Verification Overhead:** Requires executing Python scripts to independently verify that $S_1 \cap S_2 \cap S_3$ has exactly size 1 and no accidental secondary collisions.

## Related ADRs & References
- Project Seal Guidelines (`project_seal_instructions.md`)
- `CORE_framework_for_adversarial_prompt_generation.md` (Superseded by this ADR)
- `session_memory.json`
