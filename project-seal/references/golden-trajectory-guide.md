# Golden Trajectory Guide — Project Seal

This reference contains the full step format, worked examples, URL rules, and rejection criteria for golden trajectories. This is the standard every GT is graded against.

## Step Format

Every golden trajectory follows this repeating pattern:

```
Step 1: Search: "<exact query>" and <how you ended up at the URL you actually used: clicked which result, opened which link, applied which filter, navigated where, etc.>

Step 2: Fetch: <URL> to find <answer>. <answer> is found at <specific location on the final URL — e.g. PDF page number, paragraph number, row and column labels, section anchor, etc.>

Step 3: Verify: This <answer> confirms <specific constraint from the prompt>

Step 4: This helps filter the prompt because <reason — how it narrows the field of possible final answers>

Step 5: Search: "<exact query>" and <how you ended up at the URL you actually used: clicked which result, opened which link, applied which filter, navigated where, etc.>

repeat until the final answer is reached
```

## Rules for the Search Query and Final URL

- The search query may only contain information that exists in the prompt, or intermediate information already surfaced in a previous step.
- No limit on the number of actions taken within the URL — just give the reviewer enough context to retrace the path without guessing.
- The final URL does NOT need to surface directly from the search query.
- The final URL cited must be openable in an incognito tab and be the most authoritative source available — with no contradicting information in another comparable source.

## Why the Detail Matters

- Reviewers trace each fact + URL one by one — every step needs to hold up on its own.
- Intermediate steps can be ambiguous too. Combined, all constraints must lead to one unambiguous answer.
- Always explain your reasoning — don't just state the fact.
- Clear step-by-step instructions = fewer reviewer questions = faster approval.

## What Gets a Trajectory Rejected

- **Any step missing its URL or exact location.** Every step needs a direct deep link and the exact spot the fact appears. This is the #1 GT rejection.
- **Reverse-engineering the GT from the answer** instead of deriving it forward from the clues.
- **Templated / LLM-written trajectories** — write it in your own words; do not use an LLM to write your GT.
- **Arithmetic used to construct the final answer** — it must be read from a source.
- **URLs or figures that don't match your source list and answer.** One mismatched number is a send-back.

## Investigate the Model Failure

Now that all steps are written down, dig into the model's response and figure out where it diverted from the trajectory. Determine whether that was a failure in the prompt (ambiguous, under-constrained, misleading) or a valid model failure where the model was genuinely stumped despite a sound prompt.

---

## Worked Example 1

### Prompt

A Volume 2 installment of Statutes of California corresponds to the same two calendar years as the Boston Celtics regular season between 1950–51 and 1960–61, inclusive, in which the team had at least 50 wins, at least 20 losses, and an assists leader who averaged more than 8.0 assists per game. In that volume, the Assembly Concurrent Resolution numbered by the least common multiple of 5 and 7 concerns a specific person. According to that resolution, the person was a director of which organization?

### Golden Trajectory

Step 1: Search: "Boston Celtics regular season records" and clicked the top result to https://www.basketball-reference.com/teams/BOS/, then scanned the franchise table to find the season matching the criteria and clicked the "1958-59" link in the season column to open https://www.basketball-reference.com/teams/BOS/1959.html.

Step 2: Fetch: https://www.basketball-reference.com/teams/BOS/1959.html to find the 1958-59 season stats. The season is found in the franchise table row labeled "1958-59" on the BOS team page, and Bob Cousy as assists leader averaging >8.0 APG is found in the "Team Leaders" panel on the 1958-59 season page.

Step 3: Verify: This confirms the Celtics season constraint (≥50 wins, ≥20 losses, assists leader >8.0 APG, within 1950–51 through 1960–61).

Step 4: This helps filter the prompt because only 1958-59 satisfies all three criteria in that window, which locks the "two calendar years" to 1958 and 1959.

Step 5: Search: "least common multiple of 5 and 7" and clicked the top result to https://byjus.com/maths/lcm-of-5-and-7/.

Step 6: Fetch: https://byjus.com/maths/lcm-of-5-and-7/ to find LCM(5, 7) = 35. The answer is found in the first paragraph under the 'LCM of 5 and 7 Using Prime Factorisation Method' heading.

Step 7: Verify: This 35 confirms the resolution-number constraint ("numbered by the least common multiple of 5 and 7").

Step 8: This helps filter the prompt because it pins the target Assembly Concurrent Resolution to ACR No. 35.

Step 9: Search: "Statutes of California, 1958 and 1959, Volume 2" and clicked the top result to https://clerk.assembly.ca.gov/historical-information/archive-list/statutes-and-amendments-codes-1959, then clicked "Regular Session" in the Volume 2 column to open https://clerk.assembly.ca.gov/sites/clerk.assembly.ca.gov/files/archive/Statutes/1959/59Vol2_Chapters.pdf.

Step 10: Fetch: https://clerk.assembly.ca.gov/sites/clerk.assembly.ca.gov/files/archive/Statutes/1959/59Vol2_Chapters.pdf to find that ACR No. 35 concerns Edgar A. Luce and names the San Diego Padres Baseball Club as the organization he directed. This is found in the 5th paragraph under the Chapter 50 heading in the "Resolutions" section on printed page 5485 (PDF page 2463).

Step 11: Verify: This confirms the "director of which organization?" constraint for ACR No. 35 in the 1958–1959 Volume 2 installment.

Step 12: This helps filter the prompt because Steps 1–8 already narrowed the volume to the 1958–1959 Volume 2 installment and the resolution to No. 35. Opening exactly that resolution in that exact volume identifies the person (Edgar A. Luce) and the single organization he was a director of, resolving the final "director of which organization?" question.

### Correct Answer

San Diego Padres Baseball Club

---

## Worked Example 2

### Prompt

In the 1999 NFL Draft transactions, a team both traded away exactly one pick to a team in its 2025 division and acquired exactly one pick from a team outside its 2025 division but inside its 2025 conference. In the final NFL season in which the first player that draft-transaction team selected in the 1999 NFL Draft signed with any NFL team, the draft-transaction team played a Week 6 game. The player who led the winning team in rushing yards in that game was born in a particular year. In the NFL Draft held in that birth year, among players with a nonzero listed career rushing-yards total, using standard competition ranking, which player ranked 7th-lowest?

### Golden Trajectory

1. Search "2025 nfl divisions"

Fetch https://www.nfl.com/standings/
Confirm which teams are division rivals and which are conference rivals. Teams in the "American Football Conference" section are AFC members; teams in the "National Football Conference" section are NFC members. Sub-categories (AFC East, AFC North, etc.) are divisions.

2. Search "1999 NFL draft transactions"

Fetch https://www.prosportstransactions.com/football/DraftTrades/Years/1999.htm
Identify teams that both traded away exactly one pick to a 2025 division rival and acquired exactly one pick from a 2025 conference (non-division) rival. The Jets traded 1999 first-round pick #28 to the Patriots (AFC East) and acquired 1999 sixth-round pick #183 from the Steelers (AFC North). The Bears and Packers also traded a pick to a division rival, but neither acquired a pick from exactly one conference rival. The first player the Jets selected in the 1999 draft was Randy Thomas.

3. Search "Randy Thomas"

Fetch https://en.wikipedia.org/wiki/Randy_Thomas_(American_football)
In the "Professional career" section, verify Thomas was drafted by the Jets in 1999. In the last line, verify the final year Thomas signed with an NFL team was 2010.

4. Search "new york jets week 6 2010"
Fetch https://www.pro-football-reference.com/teams/nyj/2010/gamelog
Verify the Jets played the Broncos in Week 6.
Fetch https://www.pro-football-reference.com/boxscores/201010170den.htm
Verify the Jets defeated the Broncos 24-20. In the "Passing, Rushing & Receiving" table for the Jets, verify LaDainian Tomlinson led the winning team with 55 rushing yards.

5. Search "LaDainian Tomlinson birthday"

Fetch https://www.famousbirthdays.com/people/ladainian-tomlinson.html
Verify Tomlinson's birthday is June 23, 1979. Birth year = 1979.

6. Search "1979 NFL Draft"

Fetch https://www.pro-football-reference.com/years/1979/draft.htm
Sort by the "Yds" column under rushing. Exclude players with 0 listed career rushing yards, but keep negative nonzero totals. Using standard competition ranking: Rickey Watts 1st (-23), Matt Bahr 2nd (-8), Rod Kush 3rd (-6), Stan Rome and Tony Franklin tie for 4th (-5), Frank Manumaleuga 6th (-3), Calvin Sweeney 7th (-2).

### Correct Answer

Calvin Sweeney
