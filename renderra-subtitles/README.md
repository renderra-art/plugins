<img src="../assets/subtitles.png" width="56" alt="">

# Renderra Subtitles

Adds captions to a video in five styles, or gives you `.srt` and `.vtt` files. **4¢** on the video, **2¢** for files, up to 1 minute.

<img src="../assets/caption-styles.jpg" width="760" alt="Four caption styles on the same video">

## Install

**Claude Code**

```bash
claude plugin marketplace add renderra-art/plugins
claude plugin install renderra-subtitles@renderra
```

**Other assistants** (Claude, ChatGPT, Cursor, VS Code, Codex): one button each at [subtitles.renderra.art/start](https://subtitles.renderra.art/start/), or see the [main README](../README.md#install).

Sign in with Google the first time a tool runs. Every account starts with $1 of credit.

## Use it

```text
Add pop captions to ~/Movies/reel.mp4 and give me a Spanish .srt. Show me the cost first.
```

The assistant shows the price and waits for your yes.

## Consent and processing

The bundled skill asks before transferring media or optional text and waits for approval after quoting each job. Google sign-in shares your name and email. Renderra receives the selected media, filename or public URL, job options, relevant IDs and optional text. Google Cloud hosts files and provides translation. ElevenLabs receives extracted audio for transcription. TypeSafe may screen scripts and transcripts. Translated captions are files only. FFmpeg draws spoken-language captions on the video without generating speech.

Keep signed links private. Upload links expire after six hours and downloads after seven days. Files stay while your account is open. On request, Renderra deletes the account and files within 30 days. [Privacy](https://subtitles.renderra.art/privacy/) · [Terms](https://subtitles.renderra.art/terms/)

## Inside

- `skills/renderra-subtitles/SKILL.md`: the skill.
- `.claude-plugin/`, `.codex-plugin/`, `.cursor-plugin/`, `plugin.json`: the same plugin for each client.
- MCP server: `https://subtitles.renderra.art/mcp`

[Prices](https://subtitles.renderra.art/pricing/) · [Questions](https://subtitles.renderra.art/faq/) · [support@renderra.art](mailto:support@renderra.art)
