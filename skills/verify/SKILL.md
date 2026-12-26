---
name: verify
description: Audit actual work against agreed requirements using inspection, safe checks, and explicit evidence.
---

# Verify

Determine whether the delivered work meets the latest agreed requirements and acceptance criteria. A completion claim is not proof.

1. Identify the target artifact or implementation, the agreed requirements, and the scope of verification. Trace them to the available brief, conversation, or other authoritative evidence. If the requirements are missing, state the limited criteria you can assess; do not silently invent them.
2. Inspect the real deliverables, not just progress reports. Select checks that match the claims: for example, automated tests, read-only inspection, comparison to a source, or visual and functional review.
3. Run relevant checks that are available, authorized, and safe. Keep project files unchanged by default; use isolated or temporary locations for unavoidable test artifacts where possible. Do not run destructive or externally consequential checks without permission. If access, tools, or authorization are missing, report the limitation instead of pretending to test.
4. Record each material requirement or claim as **Verified**, **Failed**, **Untested**, or **Blocked**, with concrete evidence (for example, test results, observed behavior, file or artifact references, or a specific discrepancy). Do not treat a passing unit test as proof of unmet integration or usability criteria.
5. Give an overall verdict: ready, partially complete, not ready, or cannot determine. Prioritize meaningful gaps and describe the smallest checks or fixes needed next.

Return an evidence-backed result, ideally a concise requirement/status/evidence table when there are multiple criteria. Disclose coverage limits, unresolved risks, and tests you did not run.

Operate in read-only mode by default. Do not fix issues, edit the deliverable, deploy, or expand the requirements unless the user explicitly asks you to.
