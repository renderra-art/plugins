# AGENTS.md

Renderra's plugins for AI coding agents. Each top-level folder is one plugin; both connect to a hosted MCP server and
carry one skill that tells the agent how to do the job.

| Plugin | What it does | MCP server |
|---|---|---|
| `renderra-dub/` | Dubs a finished video into another language with a premade narrator | `https://dub.renderra.art/mcp` |
| `renderra-subtitles/` | Adds captions to a video, burned in or as caption files | `https://subtitles.renderra.art/mcp` |

## Using a plugin

- Sign-in is OAuth with Google, started by the client the first time a tool is called. No key goes in any file here.
- Read the plugin's `skills/<name>/SKILL.md` before the first job. The short version: upload or import the video, call
  `estimate_cost` with the same options as the job, show the price and wait for a yes, start the job, poll `check_job`.
- Obtain consent before transfer and explicit approval after quoting each job. Use only a selected catalog narrator for existing video. Never clone or generate standalone speech.
- Prices, limits and the REST API: https://dub.renderra.art/developers.md and https://subtitles.renderra.art/developers.md

## Layout

- `<plugin>/plugin.json`, `<plugin>/mcp.json`: Agent Plugins manifest and its MCP server.
- `<plugin>/.claude-plugin/`, `.codex-plugin/`, `.cursor-plugin/`, `.mcp.json`: the same plugin for Claude Code, Codex and Cursor.
- `<plugin>/skills/<plugin>/SKILL.md`: the skill. It is generated: do not edit it by hand.
- `.claude-plugin/`, `.agents/plugins/`, `.cursor-plugin/` at the root: the marketplace listings.
- `tools/`: the skill builder and the lint.

## Changing things

- Edit the skill text in `tools/build_skills.py`, then run `python3 tools/build_skills.py`.
- Run `python3 tools/lint.py` before every commit. It must print `ok`.
- Keep every manifest of a plugin on the same version, description and server address; the lint checks this.
- A new plugin gets its own top-level folder with the same files, and an entry in each marketplace listing.
- No secrets, keys or personal details in this repository.

## Testing

- `claude plugin validate .` checks the marketplace and both plugins.
- To try one locally: `claude --plugin-dir renderra-dub`, then ask it to dub a short video and show the price first.
