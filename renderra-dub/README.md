<img src="../assets/dub.png" width="56" alt="">

# Renderra Dub

Dubs a finished video into 20 languages with a studio voice, on the original timing. Caption files come with it. **$0.15** per language, up to 1 minute.

<img src="../assets/dub-before-after.jpg" width="760" alt="The same ad in English and dubbed into Spanish">

## Install

**Claude Code**

```bash
claude plugin marketplace add renderra-art/plugins
claude plugin install renderra-dub@renderra
```

**Other assistants** (Claude, ChatGPT, Cursor, VS Code, Codex): one button each at [dub.renderra.art/start](https://dub.renderra.art/start/), or see the [main README](../README.md#install).

Sign in with Google the first time a tool runs. Every account starts with $1 of credit.

## Use it

```text
Dub ~/Movies/ad.mp4 into Spanish, with captions on the video. Show me the cost first.
```

The assistant shows the price and waits for your yes.

## Inside

- `skills/renderra-dub/SKILL.md`: the skill.
- `.claude-plugin/`, `.codex-plugin/`, `.cursor-plugin/`, `plugin.json`: the same plugin for each client.
- MCP server: `https://dub.renderra.art/mcp`

[Prices](https://dub.renderra.art/pricing/) · [Questions](https://dub.renderra.art/faq/) · [support@renderra.art](mailto:support@renderra.art)
