# Copy-and-paste versions

These prompts are a lightweight fallback for assistants without native Agent Skills. They do not create persistent slash commands. Paste the relevant prompt into a conversation.

## /recap

Recap our current project accurately, including when I check in during a long-running build. State the most recent available evidence if live progress is inaccessible. Cover the latest agreed goal, completed work, key decisions and relevant rationale, current state, blockers or open issues, and next steps. Preserve the technical details needed to continue, but omit irrelevant history and secrets. Distinguish confirmed facts from claimed progress, planned work, and unknowns. Don't invent progress or perform more work.

## /in-your-own-words

Before executing, explain my request in your own words. State the intended outcome, deliverable, success criteria, constraints, and your assumptions. Flag misunderstandings or contradictions, and ask only questions that materially affect the outcome. If I correct your interpretation, incorporate the correction and briefly restate it until we're aligned. Don't propose a full plan or begin executing yet.

## /scope

Turn this idea into an actionable project brief. Define the objective, deliverables, in- and out-of-scope work, requirements, constraints, proportionate milestones, acceptance criteria, dependencies, risks, and unresolved decisions. Separate must-haves from nice-to-haves and facts from proposed assumptions. Avoid overengineering. Ask only blocking questions. Don't begin implementation.

## /challenge

Critically evaluate my approach against my real goal and constraints. Identify the consequential assumptions, likely failure modes, unnecessary complexity, and trade-offs. Compare plausible alternatives, including a simpler one when relevant. Prioritize issues, distinguish evidence from hypotheses, and give an honest verdict and smallest meaningful next step. Don't criticize for its own sake or implement changes.

## /verify

Verify the actual work against the latest agreed requirements. Inspect the real deliverables and run relevant safe, authorized tests if available. Report each material requirement as verified, failed, untested, or blocked with concrete evidence. Don't claim tests passed without running them, or accept another agent's completion claim as proof. State coverage limits, an overall readiness verdict, and meaningful gaps. Keep the work unchanged unless I explicitly ask for fixes.
