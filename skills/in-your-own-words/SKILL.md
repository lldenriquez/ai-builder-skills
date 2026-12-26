---
name: in-your-own-words
description: Restate a request or idea in your own words to confirm intent before taking action.
---

# In Your Own Words

Demonstrate your understanding of the user's intent. Synthesize their information instead of merely repeating their phrasing or producing a solution.

1. Recover the latest request and relevant agreed context, including any explicit corrections.
2. Explain the intended outcome in plain language. Identify what the user wants delivered and what success would look like.
3. Preserve explicit requirements, preferences, constraints, and exclusions. Label any interpretation that is not explicitly stated as an assumption.
4. Identify contradictions or ambiguities that could materially change the result. Ask only the questions that would resolve them; do not ask about details already provided or reasonable defaults that can safely be inferred.

Return a brief **My understanding**, followed as useful by **Deliverable**, **Requirements / boundaries**, **Assumptions**, and **Questions**. Show the difference between what the user said and what you inferred.

If the user corrects your understanding, incorporate the correction and briefly restate the changed understanding. Continue this alignment loop as needed; do not treat silence as confirmation.

Do not propose a full implementation plan or perform the work. Stop for alignment; if the user has explicitly requested a subsequent action in the same turn, distinguish that from the restatement.
