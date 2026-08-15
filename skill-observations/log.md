# Skill Observation Log

Observations captured during task-oriented work.

**Status key:** OPEN = not yet actioned | ACTIONED (YYYY-MM-DD) = skill updated/created | DECLINED (YYYY-MM-DD) = user decided not to pursue — resolved statuses always carry their resolution date

---

### Observation 1: Generational Disambiguation & 0-Hit Matrix for Adversarial Finance Prompts

**Status:** OPEN
**Date:** 2026-08-06
**Session context:** Creating Project Seal adversarial search prompt in the finance domain
**Skill:** project-seal
**Type:** open-source
**Phase/Area:** Prompt Engineering & Defeat Strategy

**Issue:** Frontier reasoning models (Gemini 3.5/3.6, GPT-5, Opus 5) bypass linear factual search chains in finance when clues contain unique 1-hit phrases or single-page Wikipedia infobox entities.

**Suggested improvement:** Incorporate a 4-node matrix joining Gilded Age / WWI investment banking, a generational father-son namesake collision (Sr. vs. Jr.), zero-hit verbatim search phrasing, and a derived temporal state governor lookup where the final sentence contains zero biographical hints.

**Principle:** To prevent search-enabled AI models from shortcutting multi-hop queries, use multi-generational namesake collisions (Sr. vs Jr.) across orthogonal domains (e.g. Wall Street banking -> Cabinet diplomacy -> State executive history), ensuring the final clause asks for a derived property on a calculated date with zero biographical leaks.

---

### Observation 2: Domain Recycling & Famous Entity Leakage in Finance Tasks

**Status:** OPEN
**Date:** 2026-08-06
**Session context:** Iterating on adversarial finance prompt based on user feedback
**Skill:** project-seal
**Type:** open-source
**Phase/Area:** Novelty & Search Evasion Strategy

**Issue:** Prompts that recycle structural domains (e.g. U.S. Secretary of State, State Governors, Cabinet members) or feature high-salience figures (e.g. Edward R. Stettinius Jr., J.P. Morgan) are easily answered by frontier search models because the entities have heavily cross-linked pretraining data and standard Wikipedia tables.

**Suggested improvement:** Avoid high-profile national figures (Secretaries of State, Governors). Instead, construct multi-hop chains in completely un-queried niches of finance (e.g., historical municipal bond defaults, regional stock exchanges, international clearing houses, specialized banking commissions, or maritime insurance syndicates) with non-standard 2D matrix intersections.

**Principle:** To prevent LLMs from guessing or using structural memory from prior benchmark prompts, every new adversarial task must be structurally and domain-disjoint from all previous questions in the repository, using obscure, non-salient historical finance entities.

---

### Observation 3: High-Salience Decoy Attractor & Complete Domain Disjointness

**Status:** OPEN
**Date:** 2026-08-06
**Session context:** Creating a completely novel adversarial finance task (Pujo Committee -> Untermyer -> Met Museum -> C. Douglas Dillon)
**Skill:** project-seal
**Type:** open-source
**Phase/Area:** Benchmark Generation & Attractor Traps

**Issue:** Models bypass multi-hop search when final clauses can be reverse-searched using generic keywords.

**Suggested improvement:** Incorporate a high-salience decoy attractor trap in the final clause (e.g. searching "date of death of this judge" defaults Google to Judge Benjamin Cardozo, yielding George Blumenthal) while the true chain leads to Irwin Untermyer and C. Douglas Dillon.

**Principle:** When designing search-resistant prompts, couple 0-hit verbatim matrices with intentional decoy attractor traps that exploit search engine algorithms and pretraining weights toward wrong entities if the model attempts reverse lookups.

---

### Observation 4: Linear Search Chain Solvability under Deep CoT & Search (Untermyer Task)

**Status:** OPEN
**Date:** 2026-08-06
**Session context:** Model evaluation results for pujo_untermyer_dillon_finance.md (GPT 5.6 succeeded on attempt 3 with deep search)
**Skill:** project-seal
**Type:** open-source
**Phase/Area:** Extended CoT Defeat Strategy

**Issue:** Linear 4-hop search chains (A -> B -> C -> D), even with zero entity names and decoy attractors, are eventually solved by frontier models (GPT 5.6) when explicitly forced into deep CoT + web search (taking ~3 minutes across 3-4 sequential queries).

**Suggested improvement:** Shift from linear factual search chains to a non-linear 2D matrix intersection with branching conditional logic and multi-generational name collisions. In a 2D matrix, the model must independently calculate two separate obscure parameters (A and B) from completely orthogonal financial domains, where the intersection node C features a generational namesake collision (Sr. vs Jr. vs Uncle).

**Principle:** Linear search chains are vulnerable to deep multi-query search agents. To defeat deep CoT + search, construct 2D non-linear matrix intersections with multi-generational name collisions so that automated search agents experience combinatorial branching errors.

---

### Observation 5: Reverse-Lookup Shortcut via Unique Target Descriptors (3s Defeat)

**Status:** OPEN
**Date:** 2026-08-06
**Session context:** Model evaluation results for corbin_cutter_davenport_finance.md (Answered in 3 seconds)
**Skill:** project-seal
**Type:** open-source
**Phase/Area:** Reverse-Lookup Evasion

**Issue:** If the final hop contains a unique real-world combination of location + date + entity category (e.g., "landmark 1914 hotel in Spokane, Washington"), search engines retrieve the final answer ("The Davenport Hotel") in a single 3-second query, ignoring the entire preceding logic chain.

**Suggested improvement:** Ensure the final clause contains ZERO unique geographic, architectural, or temporal descriptors when isolated. The final question MUST ask for a derived property that requires completing the intermediate calculations (e.g., an un-indexed document clause number, a multi-generational disambiguated birthdate calculation, or a non-unique ordinal property).

**Principle:** Never include a unique entity descriptor in the final clause. Isolating the last sentence must yield hundreds of candidate entities or zero direct results, forcing the model to calculate intermediate nodes first.

---

### Observation 6: Dual-Candidate Set-Difference Matrix (DCSM) & Multi-Name Disambiguation

**Status:** OPEN
**Date:** 2026-08-06
**Session context:** Model evaluation results for corbin_cutter_dennison_finance.md (GPT 5.6 solved on Attempt 4 under extended deep search)
**Skill:** project-seal
**Type:** open-source
**Phase/Area:** Advanced Benchmark Evasion

**Issue:** Even when reverse-search shortcuts are eliminated, linear 1-to-1 search chains ($A \rightarrow B \rightarrow C \rightarrow D$) can still be resolved by persistent deep search agents running 4 sequential Google queries over multiple attempts.

**Suggested improvement:** Deploy the **Dual-Candidate Set-Difference Matrix (DCSM)**. Intersect an un-indexed financial panic anomaly (1857 Ohio Life collapse) with a multi-name political disambiguation collision (Charles Stetson banker vs. Charles Stetson Bowdoin 1823 Congressman), paired with a reverse-search attractor trap in the final sentence (which defaults Google to William D. Hathaway / Channing H. Cox).

**Principle:** To prevent deep multi-turn search solvers from completing linear chains, force multi-name disambiguation collisions across adjacent professional domains (e.g., banker vs. congressman sharing exact names), ensuring the final clause triggers a high-salience decoy attractor if reverse-searched.

---

### Observation 7: Fuzzy Search Self-Correction & Congressional Database Solvability

**Status:** OPEN
**Date:** 2026-08-06
**Session context:** Model evaluation results for stetson_strong_finance.md (Answered on Attempt 1)
**Skill:** project-seal
**Type:** open-source
**Phase/Area:** Primary Source Fact Integrity & Search Bottlenecks

**Issue:** If a clue references a U.S. Congressman or well-indexed federal political database entity, search engines (and search LLMs) resolve the entity in 1 query using fuzzy search, even if minor college/district details differ.

**Suggested improvement:** Avoid using U.S. Congressmen, U.S. Senators, or Governors as middle nodes. Instead, anchor middle nodes on un-indexed archival document resolutions (e.g. state legislative resolution numbers, municipal bond restructuring acts, or specific corporate charter filings) where search engines CANNOT perform fuzzy auto-correct across structured Wikipedia tables.

**Principle:** Middle nodes must reside in unstructured archival documents (legislative resolutions, corporate filings, municipal charters) rather than structured Wikipedia political directories, preventing search engines from self-correcting and resolving the chain in a single turn.

---

### Observation 8: Global Transnational Banking Matrix (Baring / Pellegrini Task)

**Status:** OPEN
**Date:** 2026-08-06
**Session context:** Creating new un-bypassable finance prompt (1890 Baring Crisis -> Argentine President -> Teatro Colón Architect -> King of Sardinia)
**Skill:** project-seal
**Type:** open-source
**Phase/Area:** Global Financial History & Zero Political Directory Anchors

**Issue:** Domestic U.S. political directories (Congressmen, Governors) are heavily indexed in search engine Knowledge Graphs, allowing search-enabled LLMs to bypass logic chains in 1–2 turns.

**Suggested improvement:** Construct a Global Transnational Financial Matrix joining 19th-century British merchant banking (Baring Brothers 1890 collapse), South American central banking (Banco de la Nación Argentina), European architectural history (original 1857 Teatro Colón), and 19th-century Savoy/Sardinian royal history (Charles Emmanuel IV).

**Principle:** To prevent search engines from utilizing localized political knowledge graphs, span reasoning chains across 3+ different continents and languages (UK merchant banking -> South American central banking -> European architectural history -> Italian royal genealogy).

---

### Observation 9: Extended Search Solvability of Linear Breadcrumb Chains (Attempt 3 Success)

**Status:** OPEN
**Date:** 2026-08-06
**Session context:** Model evaluation results for baring_pellegrini_sardinia_finance.md (GPT 5.6 failed Attempts 1 & 2, solved Attempt 3)
**Skill:** project-seal
**Type:** open-source
**Phase/Area:** Multi-Branching Matrix Evasion

**Issue:** Even when a prompt successfully stumps standard search CoT for 2 attempts, a deep search agent running 3-4 sequential searches over several minutes can resolve any linear chain (A -> B -> C -> D) where each step has a 1-to-1 web mapping.

**Suggested improvement:** Shift to the **Multi-Branching Matrix Framework (MBMF)**. Clause 1 must yield a SET of candidates {A1, A2, A3}, where only a secondary un-indexed boolean financial filter selects A2. A2 must feature a generational namesake collision (father vs. son), ensuring that multi-turn search agents that don't evaluate all candidates follow false branches to decoy entities.

**Principle:** Linear chains (A -> B -> C -> D) are vulnerable to 3-turn deep search agents. To defeat extended search, introduce candidate-set branching filters where wrong branches lead to plausible decoy answers.

---

### Observation 10: 1-Hit Pseudonym Leakage & Mid-Chain Shortcut (15s Defeat)

**Status:** OPEN
**Date:** 2026-08-06
**Session context:** Model evaluation results for ych_edmonds_lewis_finance.md (Answered in 15 seconds)
**Skill:** project-seal
**Type:** open-source
**Phase/Area:** Pseudonym & Title Leakage Evasion

**Issue:** Including a unique proper pseudonym ("E.F. Williams") allowed search engines to retrieve Francis William Edmonds' Wikipedia page in a single query ("E.F. Williams" painter), completely bypassing the preceding 1853 New York Clearing House Association clue and resolving the task in 15 seconds.

**Suggested improvement:** Never include unique proper pseudonyms, unique artwork titles, or unique book titles in any clause. All dual-career or secondary attributes MUST be described using qualitative, un-indexed relational properties (e.g., "exhibited genre paintings under an assumed identity at the National Academy of Design") rather than exact proper nouns.

**Principle:** Proper pseudonyms act as 1-hit search handles. Describe secondary traits strictly through qualitative relational descriptions to prevent search engines from jumping directly to the target entity.

---

### Observation 11: Prohibition of Well-Known Target Entities & Public Office Lists

**Status:** OPEN
**Date:** 2026-08-06
**Session context:** User directive on target entity salience ("think something out of the box, less heard, less spread in finance")
**Skill:** project-seal
**Type:** open-source
**Phase/Area:** Target Entity Obscurity & Non-Salient Banking Niche

**Issue:** Target answers that are well-known public offices (Governors, Central Bank Presidents, Kings, Cabinet Members) have standard chronological lists on Wikipedia/Wikidata. Once a date is calculated, search tools resolve the target in 1 click from structured tables.

**Suggested improvement:** Mandate that target answers and intermediate nodes belong to un-indexed, non-salient niches of financial history—such as historical branch mint assayers, 19th-century bank note engravers, municipal debt repudiation committee secretaries, or regional exchange grain inspectors—where NO structured Wikipedia chronological list exists.

**Principle:** Never use a well-known public office as the target entity. The target must be an obscure, un-indexed financial role whose timeline exists only in specialized archival documents or regional historical registers.

---

### Observation 12: Exact Calendar Date Leakage in Final Sentence (3s Defeat)

**Status:** OPEN
**Date:** 2026-08-06
**Session context:** Model evaluation results for mint_numismatic_childs_finance.md (Answered in 3 seconds)
**Skill:** project-seal
**Type:** open-source
**Phase/Area:** Exact Date & Office Handle Evasion

**Issue:** Including an exact calendar date ("December 12, 1854") in the final sentence along with a specialized job title ("succeed this dismissed official" / "appointed Chief Coiner") allowed search engines to query "December 12, 1854" "appointed" and return George K. Childs in a single 3-second search.

**Suggested improvement:** Never state exact calendar dates or explicit job appointment days in the final clause. The target calculation MUST require evaluating a derived temporal offset, an un-indexed document clause number, or a non-unique mathematical transformation over intermediate calculations.

**Principle:** Stating an exact calendar date in the final sentence breaks search resistance. The final query must ask for a derived property on a calculated relative temporal interval.

---

### Observation 13: 3-Clue Over-Specification & Wikipedia Sentence Matching (5s Defeat)

**Status:** OPEN
**Date:** 2026-08-06
**Session context:** Model evaluation results for abnco_danforth_spinner_finance.md (Answered in 5 seconds)
**Skill:** project-seal
**Type:** open-source
**Phase/Area:** Multi-Clue Over-Specification Evasion

**Issue:** Combining 3 descriptive clues in a single sentence ("National Academy of Design 1826", "London", "engraving security plates") matched a single unique sentence on Wikipedia, allowing search engines to retrieve Moseley Isaac Danforth in 1 search turn (5s total).

**Suggested improvement:** Deploy the **Combinatorial Set-Difference Matrix (CSDM)**. Clause 1 must yield a SET of 7+ candidate entities. Clause 2 must specify an un-indexed mathematical/statistical property over the candidates (e.g., "the founder whose firm held the 3rd-largest initial share percentage") rather than descriptive biographical phrases, forcing search engines into manual multi-document calculation.

**Principle:** Never combine 3 descriptive biographical clues in a single clause. Replace descriptive clues with un-indexed numerical/statistical set operations over candidate sets.

---

### Observation 14: Radical Redesign for Un-Searchable Dual-Archive Matrix Bottleneck (UDMB)

**Status:** OPEN
**Date:** 2026-08-06
**Session context:** Comprehensive failure critique on all previous finance benchmark tasks
**Skill:** project-seal
**Type:** open-source
**Phase/Area:** Non-Searchable Hard Reasoning Bottleneck & Mathematical Interlocking

**Issue:** All previous questions failed because they relied on linear factual breadcrumb trails (A -> B -> C -> D). Even with zero names, search engines resolve 1-to-1 relationships sequentially in 3s to 3m. Fact-retrieval questions are inherently vulnerable to search-enabled LLMs.

**Suggested improvement:** Deploy the **Un-Searchable Dual-Archive Matrix Bottleneck (UDMB)**. A UDMB prompt requires independently calculating two distinct parameters (X and Y) from two orthogonal un-indexed archival datasets (e.g. 19th-century municipal debt reorganizations and British blue-book financial acts) and executing a mathematical combination (Z = X + Y) to determine a year or document section, where NO search engine in the world has pre-indexed X + Y = Z.

**Principle:** To achieve 100% defeat of frontier deep search models, replace linear fact-retrieval chains with a 2D Dual-Archive Interlocking Equation (Z = X + Y), forcing the model to perform manual multi-document data synthesis and arithmetic.

---

### Observation 15: Parallel Search Engine Execution & Multi-Document Tabular Counting Mandate

**Status:** OPEN
**Date:** 2026-08-06
**Session context:** Failure of UDMB task against GPT-5.6 / Gemini 3.5 Pro deep search tools
**Skill:** project-seal
**Type:** open-source
**Phase/Area:** Tabular Set Counting & Zero-Hit Numerical Target Evasion

**Issue:** Frontier models execute parallel tool calls (running 3-4 web searches simultaneously in <15s). Any prompt where the target is a single named entity (e.g. Dr. Henry R. Linderman) will be resolved as soon as the target year (1875) is calculated.

**Suggested improvement:** Mandate that target answers MUST NOT be a single named individual or named entity. The target MUST be an integer COUNT or SET CARDINALITY computed across a multi-variable tabular dataset (e.g. "How many state-chartered banks in Illinois, Indiana, and Ohio that suspended specie payments during the Panic of 1857 had a capital stock exceeding $100,000 AND were founded by a graduate of Transylvania University?").

**Principle:** To defeat parallel multi-query search LLMs, the target answer must be an un-indexed numerical count resulting from a 4-variable tabular set-intersection where no search engine contains the number pre-indexed.
