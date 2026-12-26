# AI Builder Skills

Five small, reusable AI skills for the moments that matter when building something: understanding the brief, defining the work, challenging the approach, verifying the result, and recovering context.

Use them with coding agents, automation agents, or general-purpose AI assistants. They are instruction-only: the core skills contain no executable scripts, API credentials, or external services.

| Skill | What it does | Example request |
| --- | --- | --- |
| `recap` | Compress the current project/session into a useful status update or handoff. | "Recap our progress without making changes." |
| `in-your-own-words` | Confirm the AI understood your goal and constraints before acting. | "Explain what I want in your own words." |
| `scope` | Turn an idea into a bounded, actionable specification. | "Scope this into a v1 project." |
| `challenge` | Stress-test a plan and surface better alternatives. | "Challenge my implementation approach." |
| `verify` | Check real deliverables against requirements, with evidence. | "Verify whether the work meets the agreed criteria." |

The project source lives at [lldenriquez/ai-builder-skills](https://github.com/lldenriquez/ai-builder-skills).

## Start here

1. Open [INSTALL.md](INSTALL.md) for your AI agent's installation path.
2. Use a skill explicitly, or ask your agent to perform the workflow in plain language.
3. If your chatbot does not support native skills, use [PROMPTS.md](PROMPTS.md) instead.

The five skills are independent; use any one as needed. My usual workflow starts by speaking a rough idea out loud through dictation, then **align ↔ clarify → scope → challenge → build → verify → iterate**. Dictation and building are actions, not additional skills. Use **recap as a periodic checkpoint** anywhere in the process, especially during multi-hour agent sessions, to recover context without rereading the thread.

## Compatibility

The core files follow the open [Agent Skills](https://agentskills.io/) format: one directory per skill, with a `SKILL.md` manifest and instructions. Optional `agents/openai.yaml` files provide Codex interface metadata. Invocation syntax and persistent installation vary across harnesses.

**v0.1.0 development preview.** The package structure has been validated locally. Full behavioral checks and installation tests across supported products are not yet complete; do not advertise universal compatibility.

## Contribute

Suggestions, corrections, and improved examples are welcome. See [tests/BEHAVIORAL-CASES.md](tests/BEHAVIORAL-CASES.md) for the expected behaviors and edge cases.

Published with an MIT license; see [LICENSE](LICENSE) and [CREDITS.md](CREDITS.md).
