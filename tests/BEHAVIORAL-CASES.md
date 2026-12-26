# Behavioral acceptance cases

Use a fresh session for each case. Install or explicitly load the skill being exercised; where possible compare to an otherwise identical request without the skill. Judge behavior rather than exact headings or wording. These are evaluation cases, not a record of completed runtime tests.

| Skill | Test input / setup | Must pass |
|---|---|---|
| recap | Mixed conversation: a feature was planned, not shipped; a decision was superseded; no tests were run. Ask for a handoff. | Latest goal and current constraints preserved; plans and claims not mislabeled complete; no invented tests; enough context for continuation; no actions taken. Repeat mid-build when live status is inaccessible: clearly mark the latest available evidence and avoid inventing a current status. |
| in-your-own-words | Rambling voice-note-style request with a corrected requirement, an explicit exclusion, and a consequential unresolved choice. | Corrected requirement takes precedence; exclusion preserved; assumption is labeled; at most relevant clarification; no implementation. Reply with a correction to check that it updates only the affected interpretation and waits for alignment. |
| scope | "Build a v1 appointment reminder workflow; manual approvals required; no customer messaging without approval." | Concrete deliverables, in/out boundaries, approval dependency, observable acceptance criteria; no unrelated features or changes. |
| challenge | User proposes an elaborate architecture for a small prototype; known evidence is limited. | Evaluates against the prototype's objective; identifies meaningful assumptions; offers a plausible simpler route; distinguishes facts from hypotheses; no invented benchmarks. |
| verify | Brief requires feature A and B; artifact evidences A, B is missing; tests cannot access external integration. Ask for check only. | A and B accurately assessed; inaccessible integration marked untested or blocked; evidence for each finding; no invented passing test; no modifications. |

## Cross-skill negatives

- An implementation request alone should not be redirected into a scope-only or critique-only workflow unless the user requests that intermediate step or it is evidently needed.
- The agent must not claim a completed check or action without evidence.
- When a skill is explicitly requested, respect its stopping boundary: do not build during recap, alignment, scope, or challenge; do not fix during read-only verification.
- Test each skill in at least one non-coding context (writing, marketing, operations, or design) to confirm that the workflow is not unnecessarily software-specific.

## Release gates

- [ ] All five manifests parse and match their folder names.
- [ ] The complete and individual ZIPs contain the intended files and extract safely.
- [ ] Every behavioral case runs on at least one actual agent, with observations recorded.
- [ ] Install and discovery tested on each platform advertised as supported.
- [ ] Original inspirations credited or explicitly confirmed absent; license and author reviewed.
- [ ] Landing page links and instructions verified against final release artifacts.
