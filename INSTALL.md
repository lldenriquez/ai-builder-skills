# Install AI Builder Skills

Choose your product. You only need the five folders inside `skills/`, and each folder must keep its own `SKILL.md` file.

Before installing any downloaded skills, review their contents. These five skills are instruction-only. Do not overwrite an existing skill with the same name unless you deliberately choose to replace it.

## Claude (web or desktop)

1. Download the individual skill ZIPs from the pack's release.
2. Open your Claude customization settings. Depending on the interface, look for **Plugins → Add → Upload plugin** or **Customize → Skills → Add/Create → Upload a skill**.
3. Upload each skill ZIP and enable it if needed.
4. Ask Claude to use the skill by name and test its behavior.

[Official Claude skill setup guide](https://support.claude.com/en/articles/12512180-use-skills-in-claude)

## Claude Code

Copy the five folders from `skills/` into your user-specific `~/.claude/skills/` directory for all projects, or into `.claude/skills/` inside a specific project. Start a new session if the existing one does not discover the skills. Invoke a skill with its name (for example, `/recap`).

[Official Claude Code skill documentation](https://code.claude.com/docs/en/skills)

## Codex

Copy the five folders into `~/.agents/skills/` for all projects, or `.agents/skills/` in a specific project. Start a fresh session if required. Use the skill picker or explicitly ask Codex to use a named skill (for example, `$recap`).

Paths may differ in older or customized installations; consult the documentation for your installed version.

[OpenAI agent skill installation guidance](https://developers.openai.com/api/reference/cli#use-the-cli-from-a-coding-agent)

## Hermes Agent

For a user-local installation, place the five folders under `~/.hermes/skills/` or your configured profile's skill location. Start a new session to confirm they are discoverable. If you have a profile-specific or hosted deployment, ask your agent to identify its active skills directory first.

[Hermes official skill authoring documentation](https://hermes-agent.nousresearch.com/docs/user-guide/skills/bundled/software-development/software-development-hermes-agent-skill-authoring)

## ChatGPT

If your account offers a **Skills** section in the Plugins directory, use **Add → Upload from your computer** to upload an individual skill. If native skills are not available on your plan or workspace, use the universal prompts instead.

[Official ChatGPT Skills guide](https://help.openai.com/en/articles/20001066-skills-in-chatgpt)

## Agent-assisted installation

If your agent can access local files and install skills, give it the extracted pack (or a trusted public repository URL) and this instruction:

> Inspect the five instruction-only skills in this pack. Determine the supported user-level skills location for your current harness/version. Install the five skill folders there, without overwriting existing skills or modifying unrelated configuration. Ask me before replacing an existing skill. Confirm each installed path and test that the skills are discoverable. If you do not have installation access, explain the manual steps.

An ordinary chat attachment does not guarantee account-wide installation. The agent must have the relevant capability and permissions.

## Other assistants or restricted accounts

Open [PROMPTS.md](PROMPTS.md), copy the relevant prompt into your conversation, and provide the project context if necessary. It works as a one-off prompt; do not assume that the assistant will remember it in another conversation.

If you cannot install a skill, you can still use its `SKILL.md` instructions as a reference. Native slash commands are not the same in every product.
