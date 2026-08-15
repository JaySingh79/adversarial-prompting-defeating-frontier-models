# CORE Framework Reference Guide

This reference details the mechanics, logic, and worked examples of the Compounding Orthogonal Retrieval (CORE) Framework.

## The 5 Phases of CORE

### 1. Unstructured Data Masking (Tool Evasion)
To prevent the model from using code interpreters (like Python) or simple database queries to quickly sort and filter structured data:
*   Identify sources of **qualitative text** (plaque inscriptions, legislative resolutions, non-standardized archives).
*   Combine numeric stats with qualitative requirements (e.g., "a player whose first name starts with a vowel and whose college mascot was a bird").

### 2. Orthogonal Domain Hopping
To prevent models from using statistical associations (latent semantic clusters) in their training data:
*   Jump between domains with **no semantic overlap**.
*   Example: Chess grandmasters ➡️ agricultural patents ➡️ space exploration missions ➡️ Nobel prize histories.

### 3. The "House of Cards" Dependency Chain
A strict serial dependency where a single wrong fact propagates and corrupts the entire result:
*   `Entity A` (Patent Inventor) ➡️ `Date B` (Patent Date) ➡️ `Entity C` (Spacecraft launched 100 years later) ➡️ `Month D` (Commander's birth month) ➡️ `Entity E` (Nobel Laureate).

### 4. Unique and Rigorous Mathematical Anchoring
To ensure that only one unique entity satisfies the criteria:
*   Use prime factorization, modular arithmetic, or sum/difference calculations on historical IDs or dates to target a specific item.

### 5. Recency Bias and Salience Traps
LLMs pay disproportionate attention to the last few sentences of a prompt (recency bias).
*   Describe an adjacent entity in detail at the end of the prompt to distract the model from the actual question.
