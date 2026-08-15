# Verified Benchmark Pattern: Dual-Ordinal Double-Bridge (DODB) Engine

This pattern document isolates the exact architectural blueprint of **`adversarial_task_bouton_ferguson_pei.md`**, which successfully defeated frontier reasoning search models (**GPT-5.5, Fable 5, Opus 5**).

---

## 📊 Architectural Pipeline

```
[Node 1: Multi-Filter Ordinal Mask #1]
   │ ──> Scrapes a large statistical table (e.g. 1990 NFL Draft TEs).
   │ ──> Filters by position & non-zero career stat.
   │ ──> Sorts by ordinal rank (e.g. 4th-lowest career receiving yards) ──> Isolates Entity A (Derrick Walker).
   ▼
[Node 2: Biographical / Alma Mater Jump]
   │ ──> Maps Entity A to an institution (e.g. Bloom High School).
   │ ──> Identifies a famous alumnus with a dated historical event (e.g. Jim Bouton, 1962 MLB debut).
   │ ──> Extracts Target Year Y (1962).
   ▼
[Node 3: Multi-Filter Ordinal Mask #2 (Temporal Projection)]
   │ ──> Scrapes a second independent statistical table from Year Y (e.g. 1962 NFL Draft RBs).
   │ ──> Filters by position & non-zero career stat.
   │ ──> Sorts by ordinal rank (e.g. 2nd-lowest career rushing yards) ──> Isolates Entity B (Bob Ferguson).
   │ ──> Extracts Entity B's exact birthdate (March 6, 1939).
   ▼
[Node 4: Zero-Leakage Derived Property Extraction]
   │ ──> Asks for a political leader, premier, or governor in office on that derived date (March 6, 1939).
   └── ZERO BIOGRAPHICAL LEAKS in the final sentence! Impossible to reverse-engineer!
```

---

## 🔑 Why This Pattern Defeats SOTA Models (GPT-5.5 / Fable 5 / Opus 5)

1. **Elimination of Path-Independent Reverse-Engineering:**
   The final sentence contains **zero biographical facts** about the target entity (Thane A. Campbell). Prompts that end with *"Who was born in [City]...?"* allow LLMs to output the target directly from pretraining memory. Prompts ending with *"Who was Premier of [Province] on that date?"* force the model to execute every single intermediate step.
2. **Double Table-Scraping Bottleneck:**
   Multi-agent search tools cannot resolve Node 1 or Node 3 via simple semantic queries. They MUST pull full statistical draft tables, filter out zero-stat players, and compute standard competition rankings in context.
3. **Double Temporal Bridge:**
   The output of Node 1 (high school alma mater) leads to a dated historical event (1962 MLB debut), which projects into Node 3 (1962 Draft table). This multi-stage temporal binding prevents parallel query execution shortcuts.
4. **100% Real Empirical Fact Integrity:**
   Zero synthetic operators or artificial rules. Every node is an empirical historical fact verified against primary archives.

---

## 🛠️ Step-by-Step Blueprint to Construct New Tasks Using This Pattern

### Step 1: Node 1 Construction (First Ordinal Statistical Mask)
* Select a structured historical dataset (e.g., 1990 NFL Draft, 1980 Olympic Athletics, 1975 Oscar Nominees).
* Apply 2 qualitative filters (e.g., Position = Tight End, Career Yards > 0).
* Apply 1 ordinal rank filter (e.g., 4th-lowest career receiving yards) $\rightarrow$ Isolates **Entity A**.

### Step 2: Node 2 Construction (Biographical/Institutional Jump)
* Identify a physical institution associated with Entity A (e.g., High School, College, Birthplace City).
* Find a famous historical figure (e.g., MLB Pitcher, Nobel Laureate, Cabinet Minister) affiliated with that institution.
* Identify a specific dated historical event for that figure (e.g., MLB Debut Year = 1962) $\rightarrow$ Extracts **Year Y**.

### Step 3: Node 3 Construction (Second Ordinal Statistical Mask)
* Open a second independent dataset from **Year Y** (e.g., 1962 NFL Draft).
* Apply 2 qualitative filters (e.g., Position = Running Back, Career Rushing Yards > 0).
* Apply 1 ordinal rank filter (e.g., 2nd-lowest career rushing yards) $\rightarrow$ Isolates **Entity B**.
* Extract Entity B's exact birthdate (e.g., March 6, 1939) $\rightarrow$ Extracts **Date D**.

### Step 4: Node 4 Construction (Zero-Leakage Target Extraction)
* Frame the final question to ask for a historical leader or officeholder on **Date D** (e.g., *"Who was Premier of Prince Edward Island on that date?"*).
* **CRITICAL CHECK:** Ensure the final sentence contains ZERO proper nouns, places, or biographical hints about the target entity.

---

## 📋 Pre-Flight Verification Checklist

- [x] **Word Count:** 70–150 words.
- [x] **Zero 1-Hit Search Keys:** No single clause allows bypassing preceding steps.
- [x] **Zero Final Sentence Leaks:** The final question does not name or describe the target entity.
- [x] **Strict Grammatical Attachment:** All relative clauses and possessives use explicit noun phrases.
- [x] **Primary Source Verification:** All statistical rankings and URLs verified against primary databases (Pro-Football-Reference, Baseball-Reference, Parliamentary Hansard).
