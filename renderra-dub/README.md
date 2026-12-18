<img src="../assets/dub.png" width="56" alt="">

# Renderra Dub

Dub media into 20 languages with studio text-to-speech or original speaker cloning with permission. Includes custom voice previews and optional translated captions for studio dubs.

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

## Consent and processing

The bundled skill asks before transferring media or optional text and waits for approval after quoting each job. Google sign-in shares your name and email. Renderra receives the selected media, filename or public URL, job options, relevant IDs and optional text. Google Cloud hosts files and provides translation. ElevenLabs receives extracted audio for transcription. TypeSafe may screen scripts and transcripts. Google also generates studio speech, and ElevenLabs receives source media for original-voice cloning. Custom previews cost $0.01 each. Original-voice dubbing costs $0.90 per started minute per language and requires permission from every speaker. Studio dubbing costs $0.15 per started minute per language, plus $0.02 for burned captions.

Keep signed links private. Upload links expire after six hours and downloads after seven days. Files stay while your account is open. On request, Renderra deletes the account and files within 30 days. [Privacy](https://dub.renderra.art/privacy/) · [Terms](https://dub.renderra.art/terms/)

## Inside

- `skills/renderra-dub/SKILL.md`: the skill.
- `.claude-plugin/`, `.codex-plugin/`, `.cursor-plugin/`, `plugin.json`: the same plugin for each client.
- MCP server: `https://dub.renderra.art/mcp`

[Prices](https://dub.renderra.art/pricing/) · [Questions](https://dub.renderra.art/faq/) · [support@renderra.art](mailto:support@renderra.art)
