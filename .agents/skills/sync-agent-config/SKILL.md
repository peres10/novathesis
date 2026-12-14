---
name: sync-agent-config
description: Copy changes between the Claude Code, Gemini CLI and Antigravity instruction folders (.claude/, .gemini/, .agents/ and CLAUDE.md, GEMINI.md, AGENTS.md) so all three tools read the same rules, skills and docs. Use after editing any of them.
user-invocable: true
allowed-tools: Bash, Read
---

Synchronize the three AI tool folders. The rule behind this is `.claude/rules/agent-config-sync.md`.

## Steps

1. Run a dry check first:

   ```bash
   python tools/sync_agent_config.py --check
   ```

2. If it reports differences, run the sync:

   ```bash
   python tools/sync_agent_config.py
   ```

3. If it reports a **conflict** (the same file edited differently in two folders), do not pick one
   yourself. Show the author both versions (`diff .claude/<path> .gemini/<path>`), merge into one
   copy as they decide, then run `python tools/sync_agent_config.py --from <claude|gemini|agents>`.

4. Report what was copied, created or removed, and confirm `--check` now exits clean.

To delete a file everywhere: `python tools/sync_agent_config.py --remove <relative path>`, for
example `--remove skills/old-skill/SKILL.md`.
