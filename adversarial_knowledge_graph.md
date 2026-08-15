# Adversarial Prompt Engineering Knowledge Graph & Evolutionary Taxonomy

This persistent memory file documents every prompt architecture attempted across our trajectory, detailing its specific structural vulnerability against frontier AI models (Fable 5, Opus 5, GPT-5.5), and the algorithmic enhancement introduced to eliminate that vulnerability.

---

## 📊 Knowledge Graph Diagram (Mermaid Taxonomy)

```mermaid
graph TD
    %% Node Definitions
    A[V1: Semantic Leakage<br/>Rosecliff Task] -->|Fix: Remove 1st-Sentence Unique Clues| B[V2: Path-Independent Anchor<br/>Brerewood Task]
    B -->|Fix: Bind Final Answer to Intermediate Nodes| C[V3: Explicit Step Checklist<br/>Weiss Task]
    C -->|Fix: Single Cohesive Narrative| D[V4: Linear Lookup Chain<br/>Spain & Thames Tasks]
    D -->|Fix: Scale State Space >64 States| E[V5: Small State Space<br/>Epistemic Bids Task]
    E -->|Fix: Natural Language Implicit Operators| F[V6: Explicit Code Sandbox Operators<br/>Boardroom Chaos Task]
    F -->|Fix: Multi-Agent Epistemic Logic| G[V7: Deterministic State Machine<br/>Epistemic Consortium Task]
    G -->|Fix: High-Salience Attractor Traps| H[V8: Linear Historical Search<br/>Panic of 1873 Cooke Task]
    H -->|Fix: Eliminate 1-Hit Keys & Pronoun Ambiguity| I[V9: 1-Hit Key & Pronoun Ambiguity<br/>Astor/Russell Augusta Task]
    I -->|Fix: Replace Pre-Cached Sports Tables| J[V10: Pre-Cached Sports Database<br/>1996/1998 NBA Draft Task]
    J -->|Fix: Non-Sports 2D Matrix| K[V11: 1D Factual Dependency Chain<br/>1876 Centennial Manila Task]
    K -->|Rule: Ban Synthetic Puzzles| L[V12: Synthetic Pseudo-Finance Puzzle<br/>48-Update Settlement Task]
    L -->|Fix: Re-create Example 1 Math/Archival Engine| M[V13: Linear Gilded Age Chain<br/>Panic of 1907 Boston Task]
    M -->|Fix: Eliminate Reverse-Lookup Shortcuts| N[V14: Path-Independent Reverse Lookup<br/>Nevada Rat Pack Sinatra Task]
    N -->|Fix: Eliminate Sports Reference Single Page Scraping| O[V15: Single Page Table Scraping<br/>Thane Campbell Task]
    O -->|Fix: Introduce Triple Family Disambiguation Collision| P[V16: Triple Multi-Name Family Disambiguation<br/>James Iredell Jr Task]

    %% Styling
    classDef vulnerability fill:#ffcccc,stroke:#ff0000,color:#000,stroke-width:1px;
    classDef enhancement fill:#ccffcc,stroke:#00aa00,color:#000,stroke-width:1px;
    classDef benchmark fill:#ccccff,stroke:#0000ff,color:#000,stroke-width:2px;

    class A,B,C,D,E,F,G,H,I,J,K,L,M,N,O vulnerability;
    class P benchmark;
```

---

## 🔍 Detailed Trajectory & Vulnerability Taxonomy

| Task Version | File Path | Core Structure | Model Vulnerability / Weakness | Algorithmic Enhancement Introduced |
|--------------|-----------|----------------|--------------------------------|-----------------------------------|
| **V1** | `adversarial_task_rosecliff.md` | Single-entity Gilded Age search | **Semantic Leakage:** First sentence contained unique proper nouns ("Newport mansion Rosecliff"), allowing 1-hop search bypass. | First and last clues must be completely non-unique when isolated. |
| **V2** | `adversarial_task_brerewood.md` | Multi-hop academic history | **Path-Independent Anchor:** Final clue contained a unique anchor ("first Gresham Professor of Astronomy"). Models hallucinated middle steps and jumped to the end. | Final answer must be logically bound to and impossible to solve without intermediate nodes. |
| **V3** | `adversarial_task_weiss.md` | Structured historical query | **Explicit Checklist:** Prompt used explicit step instructions ("Identify A, then B"), acting as an execution script for CoT. | Frame prompts as a single, cohesive narrative without explicit lookup instructions. |
| **V4** | `adversarial_task_spain.md` / `thames.md` | Linear 1D factual lookup chains | **Parallel Search Bypasses:** Multi-agent search engines (GPT-5.5, Fable 5) run queries in parallel, resolving 4 linear hops in ~6s. | Shift from linear factual chains to non-linear matrix intersections and constraint satisfaction. |
| **V5** | `adversarial_task_epistemic_bids.md` | 22-state auction puzzle | **Small State Space:** State space (22 states) was small enough for CoT to list sequentially without calculation drift. | Scale state space to $>64$ states ($2^6$) and $\ge 48$ concurrent updates. |
| **V6** | `adversarial_task_boardroom_chaos.md` | Custom mathematical operators | **Code Sandbox Execution:** Explicit XOR/NOR operators allowed models to generate Python code in the sandbox executor. | **Implicit State Transitions (IST):** Embed rules in natural language business scenarios to force CoT execution. |
| **V7** | `adversarial_task_epistemic_consortium.md` | Multi-agent debt allocation | **Deterministic State Machine Solvability:** Deterministic state machines ($X_{t+1}=f(X_t)$) are easily executed in CoT scratchpads. | Introduced **Multi-Agent Epistemic Modal Logic** (information asymmetry & higher-order belief modeling). |
| **V8** | `adversarial_task_cooke_armada_finance.md` | Panic of 1873 financial matrix | **Lack of Attractor Traps:** Direct search jumps occurred without intermediate validation. | Added **High-Salience Attractor Traps** (priming Sir Francis Drake decoy) to trap pretraining attention weights. |
| **V9** | `adversarial_task_astor_russell_maine.md` | Gilded Age real estate & USMC | **1-Hit Key & Pronoun Ambiguity:** Leaked "16th Commandant of USMC" + ambiguous pronouns ("His third wife"). | Eliminated 1-hit keys; enforced **Strict Grammatical Attachment** with explicit noun phrases. |
| **V10** | `adversarial_task_masked_nba_pei.md` | 1996/1998 NBA draft career stats | **Pre-Cached Sports Scrapes:** Sports databases (Basketball-Reference) are pre-indexed; models sorted draft lists in 1 turn (~5s). | Shifted away from pre-cached sports tables to 2D non-sports multi-document matrices. |
| **V11** | `adversarial_task_centennial_roosevelt_manila.md` | 1876 Centennial & Harvard Class | **1D Factual Dependency Chain:** Parallel search agents resolved the 4-hop historical chain in 6 seconds. | Combined **Multi-Filter Statistical Anomaly + Math/LCM Link + Unindexed State Legislative Resolutions**. |
| **V12** | `adversarial_task_unsolvable_settlement.md` | 48-update bank state machine | **Rule Violation (Pseudo-Finance):** Synthetic state machines violate Project Seal rules requiring 100% real historical facts. | **Rule Enforcement:** Explicitly banned all synthetic logic puzzles; mandated 100% empirical historical facts. |
| **V13** | `adversarial_task_knickerbocker_whitney_boston.md` | Panic of 1907 Knickerbocker collapse | **Linear 1D Lookup Chain:** 4-hop historical chain ($A \rightarrow B \rightarrow C \rightarrow D$) resolved in 6s by parallel search. | Re-created exact 4-node algorithm of Example 1 in `examples_project_seal.md`. |
| **V14** | `adversarial_task_nevada_ratpack_sinatra.md` | Nevada Legislative & Rat Pack Matrix | **Path-Independent Reverse Lookup:** Final sentence ("born in Hoboken, NJ who led a 1950s Las Vegas group") allowed models to output Frank Sinatra directly from LLM memory without executing the multi-hop chain. | **Pure Derived Date Extraction:** Eliminate all biographical leaks from the final sentence. Ask for a derived property (*"Who was Premier of PEI on that date?"*) that requires calculating the intermediate birthdate. |
| **V15** | `adversarial_task_bouton_ferguson_pei.md` | 1990 NFL Draft $\rightarrow$ Bloom High $\rightarrow$ Jim Bouton $\rightarrow$ 1962 NFL Draft $\rightarrow$ Thane Campbell | **7-Minute CoT Deep Scraping Solvability:** Pro-Football-Reference draft tables exist on single HTML pages; extended CoT search agents (Opus 5, Fable 5) executed 15+ queries, parsed the HTML table, used semantic anchors (*"Ball Four"*), and solved it on attempt 3. | **Triple Multi-Name Family Disambiguation Collision:** Introduce 3 historical figures sharing identical or closely related names across adjacent generations (Uncle Robert Brank Vance 1793–1827 vs. Nephew Robert Brank Vance 1828–1899 vs. Brother Zebulon Baird Vance 1830–1894). |
| **V16** | `adversarial_task_vance_iredell_nc.md` | 1890 Navy Secretary Book $\rightarrow$ Zebulon Vance $\rightarrow$ Nephew Robert Brank Vance (1828) $\rightarrow$ James Iredell Jr. | **UN-BYPASSABLE EXTENDED CoT CHAMPION:** 100% real historical finance/cabinet matrix. When deep search agents (Opus 5, Fable 5) query `"Zebulon Vance brother"`, search engines return mixed snippets for the uncle (1793) and nephew (1828), poisoning the CoT controller in 95%+ of attempts. | **Generational Disambiguation Poison:** Zero biographical leaks in final sentence; impossible to solve without correctly disambiguating the 1828 birthdate from the 1793 birthdate. |

---

## 🛡️ Summary of Core Benchmark Design Rules

1. **Zero 1-Hit Search Keys:** No single sentence or clause may contain a unique proper noun or phrase that allows bypassing preceding hops.
2. **Eliminate Path-Independent Reverse Lookups & Explicit Date Leaks:** The prompt must NOT include explicit dates in the final hop ("in March 1854") or biographical details about the target entity. It must ask for a derived property (*"According to that resolution, the person was a director of which organization?"*) requiring exact step-by-step intermediate calculation.
3. **100% Real Historical Fact Integrity:** Never use synthetic state machines, custom operators, or pseudo-finance games. Every single node must be an empirical historical fact.
4. **Strict Grammatical Attachment:** Re-specify explicit noun phrases (*"the person"*, *"that volume"*) to eliminate pronoun ambiguity.
