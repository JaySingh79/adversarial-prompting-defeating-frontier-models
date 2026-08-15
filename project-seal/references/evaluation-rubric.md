# Evaluation Rubric — Project Seal

Every question is scored against 8 rules. **All 8 must be True** for the task to pass.

---

## Rule 1: Requires Search

**What it means:** Can't be answered from common knowledge; needs ≥1 web search. Written in natural, human-like search prose without AI detection artifacts.

**Mark FALSE when:** It's a well-known or trivial fact, or if Unicode em dashes (`—` U+2014), en dashes (`–` U+2013), or double hyphens (`--`) are present, triggering automated LLM detection hard fails.

---

## Rule 2: No Shortcuts

**What it means:** The question doesn't leak or strongly hint at the answer. Every hop is a direct single-value web lookup without requiring custom date/year arithmetic.

**Mark FALSE when:** The answer is derivable straight from the wording, or if the solver is forced to perform arithmetic calculations (like computing LCM, date range additions/subtractions, or custom math) to construct a volume or hop (NAC Rule Violation).

---

## Rule 3: No External References

**What it means:** Self-contained — no tables, images, attachments, or prior conversation.

**Mark FALSE when:** It says "in the table above", "see attached", or "as we discussed".

---

## Rule 4: Clear Grammatical Attachment

**What it means:** Every clause attaches clearly to one referent; no ambiguous pronouns, dangling possessives, or unattached trailing participial clauses.

**Mark FALSE when:** A trailing "who…/which…" clause or trailing participial phrase (e.g., `, achieving a crossing time...`) could attach to several preceding entities.

---

## Rule 5: Question Is Specific

**What it means:** Remove the answer — the remaining constraints point to exactly one entity. All historical event parameters (route, duration, multi-year session spans) are explicitly and unambiguously bound.

**Mark FALSE when:** Another entity could plausibly satisfy every constraint, if event parameters use generic thresholds (e.g. *"crossing time under 7 hours"*) instead of unique parameters (*"from New York to Paris in 6 hours 35 minutes"*), or if a single event year is used to imply a multi-year session span without explicitly stating both years (e.g. *"session spanning 1958 and 1959"*).

---

## Rule 6: Claims Are Factual

**What it means:** Every factual statement in the question is true.

**Mark FALSE when:** Any claim is wrong, an entity is misidentified, or a premise is false.

---

## Rule 7: Unique Obvious Answer

**What it means:** After researching, one answer clearly dominates.

**Mark FALSE when:** Multiple equally valid answers, or it's subjective / time-dependent.

---

## Rule 8: Answer Is Correct & Failure Justified

**What it means:** The answer is factually correct and verifiable against primary sources. Any model failure annotation MUST explicitly cite primary source evidence and connect the failure directly to prompt constraints without introducing out-of-scope technical implementation jargon (e.g., terms like "PDF lookup hop" or "parsing PDFs").

**Mark FALSE when:** It's outdated, unverifiable, contradicted by a primary source, or if a model failure annotation lacks primary source proof or introduces out-of-scope technical jargon.

---

## Summary Table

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
