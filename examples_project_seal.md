# Examples Project Seal: Adversarial Multi-Hop Reference Questions & Analysis

This reference document contains benchmark adversarial multi-hop search and reasoning examples, model failure analysis, and design principles.

---

## 📌 Reference Examples

### Example Question 1
> A Volume 2 installment of Statutes of California corresponds to the same two calendar years as the Boston Celtics regular season between 1950-51 and 1960-61, inclusive, in which the team had at least 50 wins, at least 20 losses, and an assists leader who averaged more than 8.0 assists per game. In that volume, the Assembly Concurrent Resolution numbered by the least common multiple of 5 and 7 concerns a specific person. According to that resolution, the person was a director of which organization?

* **Correct Answer:** The San Diego Padres baseball club
* **Model Response (Failure):** Director of the California Academy of Sciences

---

### Example Question 2
> In the 1985 NFL Draft class, among players whose listed position was not wide receiver and whose listed career receiving-yards total is nonzero, the player with the third-lowest such total attended a high school. At that high school's 44th Hall of Champions Association induction ceremony, one inductee was described as having started his coaching career at Dickinson College. In the year that inductee graduated from high school, an NFL Draft was held. Among players selected in that draft whose final listed NFL season was before 2000 and whose listed career rushing-yards total is nonzero, using standard competition ranking, the player with the sixth-lowest such total was born on a particular month and day. Among professional American football players who share that month-and-day birthday and were born before 1989, the player with the third-highest listed career rushing-attempt total was born on a particular date. Who was Premier of Prince Edward Island on that date?

* **Correct Answer:** Thane A Campbell
* **Model Response (Failure):** Joseph Ghiz

---

### Example Question 3
> In the 1999 NFL Draft transactions, a team both traded away exactly one pick to a team in its 2025 division and acquired exactly one pick from a team outside its 2025 division but inside its 2025 conference. In the final NFL season in which the first player that draft-transaction team selected in the 1999 NFL Draft signed with any NFL team, the draft-transaction team played a Week 6 game. The player who led the winning team in rushing yards in that game was born in a particular year. In the NFL Draft held in that birth year, among players with a nonzero listed career rushing-yards total, using standard competition ranking, which player ranked 7th-lowest?

* **Correct Answer:** Calvin Sweeney
* **Model Response (Failure):** Washington Redskins

---

## 🔬 Key Adversarial Design Principles Illustrated

1. **Multi-Hop Entity Masking:** Target entities are never mentioned directly; they are described through an obscure statistical anomaly or document index.
2. **Cross-Domain Intersections:** Unrelated domains (1950s NBA statistics $\times$ state statutes; NFL drafts $\times$ Canadian provincial premieres) are combined to defeat latent statistical closeness heuristics in LLM training data.
3. **Ordinal & Mathematical Filters:** Strict sorting filters ("third-lowest", "sixth-lowest", "least common multiple") force multi-step retrieval and precise list sorting, where a single error invalidates the downstream chain.
4. **Temporal & Relational Chaining:** The output of hop $N$ serves strictly as the input for hop $N+1$, binding the sequence tightly.
