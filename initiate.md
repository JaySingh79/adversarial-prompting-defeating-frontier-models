# Master Agent Execution Framework: Adversarial Search Prompt Construction (`initiate.md`)

> **Core Objective:** Guide an AI Agent step-by-step through the process of formulating, verifying, and stress-testing an adversarial search question within any user-provided domain. The generated question must defeat frontier reasoning models with web search capabilities (e.g., GPT-5.5/5.6, Gemini Pro, Opus 5) while strictly adhering to **Project Seal** guidelines, maintaining 100% empirical factual integrity, and resolving to a single, verifiable short answer.

---

## ⚡ Context Protection & Subagent Delegation Rules

To prevent **context window blowup**, **forgetfulness**, and **hallucinatory drift**, the Master Agent must remain a lean orchestrator and NEVER dump large files, multi-page web search results, or raw HTML tables directly into its primary context.

```
┌────────────────────────────────────────────────────────────────────────┐
│                        MASTER AGENT (Context Lean)                     │
│  • Orchestration & Topology Selection (DODB / Archival Math Lock)      │
│  • 70–150 Word Prompt Synthesis & Grammatical Binding                  │
│  • Final 8-Rule Project Seal Verification Checklist                   │
└──────────────────┬──────────────────────────────────┬──────────────────┘
                   │                                  │
      Delegates Research / Scraping       Delegates Memory / Reflection Lookup
                   │                                  │
                   ▼                                  ▼
┌──────────────────────────────────────┐  ┌───────────────────────────────┐
│       RESEARCH SUBAGENTS             │  │       MEMORY SUBAGENTS        │
│  • Deep web searching & BFS crawling │  │  • Query session_memory.json  │
│  • Scraping large statistical tables │  │  • Query conversation_memory  │
│  • Primary source PDF verification   │  │  • Query failure reflections  │
│  ──> Returns ONLY clean structured   │  │  ──> Returns ONLY targeted    │
│      key-value facts to Master       │  │      anti-pattern insights    │
└──────────────────────────────────────┘  └───────────────────────────────┘
```

### Mandatory Subagent Delegation Directives:

1. **Web Search & Statistical Table Scraping:**
   * **Rule:** Do NOT execute multi-page web fetches or raw table dumps in the Master Agent context.
   * **Action:** Spin up a `research` subagent (`invoke_subagent`) to query, scrape, filter, and sort datasets (e.g., draft tables, census rolls, maritime logs).
   * **Output Requirement:** The subagent must return ONLY the filtered, verified structured payload (e.g., `{"entity": "Bob Ferguson", "metric": "209 rushing yds (2nd lowest)", "birthdate": "1939-03-06", "source_url": "..."}`).

2. **Querying Historical Memory & Failure Reflection Files:**
   * **Rule:** Do NOT view or dump `session_memory.json`, `conversation_memory.json`, `adversarial_failure_reflections.md`, or the library of `adversarial_task_*.md` files into the Master Agent context.
   * **Action:** Spin up a subagent to search and extract only the relevant past entity collisions, specific failure mode logs (V1–V16), or task blueprints needed for the active domain.

3. **Hard Fallback Loop Ceiling:**
   * **Rule:** An agent must NEVER cycle endlessly in Phase 6. A maximum of **2 fallback refinement cycles** is permitted per candidate entity set. If the prompt fails after 2 iterations, abort the candidate and swap anchors.

---

## 🏛️ Winning Architectural Archetypes

Frontier search models resolve simple linear search chains ($A \rightarrow B \rightarrow C$) in seconds via 20-search BFS crawling. To guarantee model breakdown, the agent MUST employ one of the two verified un-bypassable archetypes:

### Archetype 1: Dual-Ordinal Double-Bridge (DODB Engine)
*(Reference: `adversarial_task_bouton_ferguson_pei.md`)*

```
[Node 1: Multi-Filter Ordinal Mask #1]
   │ ──> Scrapes large statistical table (e.g., 1990 NFL Draft Tight Ends).
   │ ──> Filters by position & nonzero stat + sorts by ordinal rank (4th-lowest) ──> Entity A.
   ▼
[Node 2: Biographical / Alma Mater Jump]
   │ ──> Maps Entity A to an institution (e.g., Bloom High School).
   │ ──> Finds famous affiliate with dated milestone (e.g., Jim Bouton, 1962 MLB debut) ──> Year Y (1962).
   ▼
[Node 3: Multi-Filter Ordinal Mask #2 (Temporal Projection)]
   │ ──> Scrapes 2nd independent statistical table from Year Y (e.g., 1962 NFL Draft Running Backs).
   │ ──> Filters by position & nonzero stat + sorts by ordinal rank (2nd-lowest) ──> Entity B.
   │ ──> Extracts Entity B's exact birthdate (March 6, 1939).
   ▼
[Node 4: Zero-Leakage Derived Property Extraction]
   │ ──> Asks for officeholder on that exact date (*"Who was Premier of Prince Edward Island on that date?"*).
   └── ZERO biographical hints about final target; impossible to reverse-engineer!
```

### Archetype 2: Unindexed Archival Math Lock (CSIP-H)
*(Reference: `accepted_questions_travel.md`)*

```
[Node 1: Empirical Snapshot]
   │ ──> Pins a historical event (e.g., Pan Am inaugural transatlantic 707 flight, Oct 1958).
   │ ──> Locks a biennial legislative session (e.g., Statutes of California 1958–1959, Vol 2).
   ▼
[Node 2: Unindexed Mathematical Bottleneck]
   │ ──> Computes an unindexed mathematical transformation (e.g., LCM(5, 7) = 35).
   │ ──> Links math output directly to Resolution No. 35 (ACR 35).
   ▼
[Node 3: Deep Scanned Archival Retrieval]
   │ ──> Navigates into 1,500-page scanned legislative PDF (Chapter 50, p. 5485).
   ▼
[Node 4: Derived Non-Unique Role Extraction]
   │ ──> Asks: *"According to official text, this person served as director of which organization?"*
   └── Answer: San Diego Padres Baseball Club.
```

---

## 🛠️ Step-by-Step Guided Framework

---

### Phase 1: Domain Ingestion & Subagent-Driven Anchor Discovery

1. **Ingest Domain:** Accept user domain (e.g., Sports History, Aviation, 19th-Century Politics, Maritime).
2. **Select Target Entity (Answer):** Choose a specific, unambiguous, singular short answer (person, organization, date, place).
3. **Dispatch Research Subagent for Anchors:**
   * Launch a subagent to identify 3–4 disconnected primary historical anchors across distinct domains.
   * *Mandatory Rule:* No single webpage or Wikipedia article may link these anchors together.

---

### Phase 2: Topology & Bottleneck Construction

1. **Select Archetype:** Apply either the **DODB Engine** (Archetype 1) or the **Archival Math Lock** (Archetype 2).
2. **Construct Orthogonal Set Intersections:**
   * Ensure $S_1$ has $\sim 50$ candidates, $S_2$ has $\sim 30$ candidates, and $S_3$ has $\sim 20$ candidates, with exactly **one** entity in $S_1 \cap S_2 \cap S_3$.
3. **Integrate Honeypot / CoT Trap:**
   * Include a high-salience entity that satisfies 2 constraints but fails on a subtle negative condition, forcing LLM premature commitment.
4. **Embed CoT-Only Reasoning Lock:**
   * Require mathematical calculations ($\text{LCM}$, modular arithmetic) or double-table ranking that search engine crawlers cannot execute in a single search string.

---

### Phase 3: Prompt Construction & Phrasing Controls

1. **Draft Natural Query:** Frame as a single, coherent query written by a researcher.
2. **Enforce Hard Parameter Bounds:**
   * **Word Count:** Strictly **70 to 150 words**.
   * **Self-Contained:** Zero external attachments or "as shown in table" phrasing.
   * **Zero Final-Sentence Biographical Leaks:** The final sentence must ask for a derived property or office on a derived date, never giving clues about the target.
   * **Timelessness:** Lock all records/counts to a fixed historical date.

---

### Phase 4: Anti-Pattern & Vulnerability Audit

Delegate a subagent to cross-audit the draft prompt against the vulnerability taxonomy:

| Checkpoint | Vulnerability | Mandatory Prevention / Remedy | Passed? |
| :--- | :--- | :--- | :---: |
| **1. Boundary Clues** | **V1 Semantic Leakage:** 1st sentence contains a 1-hit unique proper noun. | First clue must be completely non-unique when searched alone. | [ ] |
| **2. Date Leakage** | **V14 Path-Independent Date Leak:** Explicit dates in final hop allow pretraining recall. | Strip explicit dates from final hop; require derived dates. | [ ] |
| **3. Linear Scraping** | **V10/V15 Single-Page Table Scraping:** All facts live on one HTML page. | Force cross-domain multi-document jumps. | [ ] |
| **4. Link Crawling** | **V2/V17 BFS Wikipedia Link Crawling:** Direct 1D hyperlinks connect nodes. | Inject generational disambiguation or table-sorting locks. | [ ] |
| **5. Synthetic Rules** | **V12 Synthetic Puzzle:** Fake rules or artificial state machines. | **STRICT BAN:** Every claim must be 100% empirical historical truth. | [ ] |
| **6. Pronoun Attachment** | **V9 Grammatical Ambiguity:** Trailing "who/which" clauses point to multiple nouns. | Enforce explicit noun phrases (*"that team"*, *"the pitcher"*). | [ ] |

---

### Phase 5: Golden Trajectory (GT) Construction

Construct a verified 4-step Golden Trajectory using verified links returned by subagents:

```markdown
Step N: Search: "<exact query>" and <action taken: clicked result X, navigated to page Y>

Step N+1: Fetch: <URL> to find <intermediate fact>. <intermediate fact> is found at <exact location: section, table row/column, or PDF page number>.

Step N+2: Verify: This <intermediate fact> confirms <specific constraint from prompt>.

Step N+3: This helps filter the prompt because <explanation of candidate reduction>.
```

*Defensibility Rule:* Every intermediate URL must be verified live to confirm the exact location and unambiguous value.

---

### Phase 6: Stress-Testing & Failsafe Protocols (Max 2 Cycles)

```mermaid
graph TD
    A[Draft Prompt & GT] --> B{Benchmark Evaluation}
    B -->|Model Fails / Distracted by Trap| C[✅ BENCHMARK SUCCESS: Accept Question]
    B -->|Model Solves Question| D{Refinement Cycle <= 2?}
    
    D -->|Yes| E[Apply Targeted Fallback Protocol]
    E --> F[Fallback 1: Convert to Derived Property Lock]
    E --> G[Fallback 2: Inject Generational Disambiguation]
    E --> H[Fallback 3: Shift to Unindexed PDF Math Lock]
    F & G & H --> I[Re-draft Prompt & Re-test]
    I --> B
    
    D -->|No: Exceeded 2 Cycles| J[❌ DIVERGENCE BREAK: Abort Candidate & Swap Anchors]
```

#### Fallback Action Matrix:
1. **0-Hop Pretraining Recall:** Replace proper nouns with derived properties from earlier hops.
2. **20-Search Link Crawling:** Introduce Generational Disambiguation (e.g., figures with identical names in adjacent eras) to trigger CoT drift.
3. **Single-Page Table Scraping:** Split the query across two independent datasets via a temporal bridge (Year Y).
4. **Premise Ambiguity / Multiple Answers:** Trigger Divergence Break immediately; select a new anchor set.

---

## 🎯 Verification Checklist for Final Acceptance

Before declaring a prompt complete, verify all **8 Project Seal Rules evaluate to TRUE**:

1. [ ] **Requires Search:** Cannot be answered from pretraining memory; requires multi-step research.
2. [ ] **No Shortcuts:** Prompt leaks zero proper nouns or direct answers.
3. [ ] **No External References:** 100% self-contained natural language query.
4. [ ] **Clear Grammatical Attachment:** Every relative clause attaches unambiguously to one referent.
5. [ ] **Question is Specific:** Narrowed candidate space resolves to exactly one entity.
6. [ ] **Claims are Factual:** Every premise is 100% empirically true and verified at primary sources.
7. [ ] **Unique Obvious Answer:** Exactly one answer dominates; non-subjective and timeless.
8. [ ] **Answer is Correct:** Factually accurate and verified.
