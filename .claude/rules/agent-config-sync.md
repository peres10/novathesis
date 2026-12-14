---
paths:
  - "CLAUDE.md"
  - "GEMINI.md"
  - "AGENTS.md"
  - ".claude/**"
  - ".gemini/**"
  - ".agents/**"
---

# Keep the AI Tool Folders in Sync

This repository is worked on with three tools, and each reads its own copy of the same instructions:

| Tool | Root file | Folder |
|---|---|---|
| Claude Code | `CLAUDE.md` | `.claude/` |
| Gemini CLI | `GEMINI.md` | `.gemini/` (plus generated `.gemini/commands/*.toml`) |
| Antigravity | `AGENTS.md` | `.agents/` |

The three copies must say the same thing. **After editing any of them, run:**

```bash
python tools/sync_agent_config.py
```

It finds the copy that changed and writes it to the other two, so it does not matter which tool's
copy was edited. What it does, exactly:

- `rules/`, `skills/`, `agents/`, `commands/` and `docs/` are kept **byte-identical** across the three
  folders. Paths inside the text say `.claude/...`; that is fine, since the folders are identical.
- The three root files share one body. Everything below the line
  `<!-- SHARED BODY: edit freely, then run tools/sync_agent_config.py -->` is copied; the few lines
  above it name the tool and stay different.
- `.gemini/commands/<name>.toml` is generated from each skill and command, so `/build-thesis`,
  `/draft-section 5.3` and the others also work in Gemini CLI. Do not edit the `.toml` files by hand.
- `settings.json` files are tool-specific and are never copied.

## Conflicts

If two copies of the same file were edited differently, the script refuses to choose and prints both
paths. Merge them by hand into one copy, then run it again with `--from <tool>` (`claude`, `gemini`
or `agents`) to make that copy win.

## Deleting a file

A file that exists in one folder but not the others is treated as new and copied. To delete, run
`python tools/sync_agent_config.py --remove rules/old-rule.md`, which removes it from all three.

## Checking

`python tools/sync_agent_config.py --check` changes nothing and exits with status 1 if the copies
differ. In Claude Code a hook runs the sync automatically after every edit to these folders
(`.claude/settings.json`); Gemini CLI and Antigravity have no such hook here, so run it by hand.
