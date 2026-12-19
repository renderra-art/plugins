<img src="../assets/dub.png" width="56" alt="">

# Renderra Dub

Translate an existing video into 20 languages with a premade synthetic narrator. Keep the footage and get timed translated captions as files or on the video.

This skill accepts existing videos only. It uses catalog voices and existing samples.
It prohibits voice cloning, custom speech previews and rewriting a speaker’s message.
The public Dub service requires a premade voice ID. It separately supports audio inputs
and paid custom previews outside this skill. The plugin uses neither.

## Supported languages (20)

| Language | Native name | Code | Language | Native name | Code |
| --- | --- | --- | --- | --- | --- |
| English | English | `en` | Korean | 한국어 | `ko` |
| Spanish | Español | `es` | Chinese | 中文 | `zh` |
| Portuguese | Português | `pt` | Indonesian | Bahasa Indonesia | `id` |
| French | Français | `fr` | Turkish | Türkçe | `tr` |
| German | Deutsch | `de` | Polish | Polski | `pl` |
| Italian | Italiano | `it` | Dutch | Nederlands | `nl` |
| Hindi | हिन्दी | `hi` | Russian | Русский | `ru` |
| Arabic | العربية | `ar` | Ukrainian | Українська | `uk` |
| Hebrew | עברית | `he` | Vietnamese | Tiếng Việt | `vi` |
| Japanese | 日本語 | `ja` | Tamil | தமிழ் | `ta` |

## Use it

```text
Dub ~/Movies/ad.mp4 into Spanish, with captions on the video. Show me the cost first.
```

The assistant shows the price and waits for your yes.

## Consent and processing

The bundled skill asks before transferring media or optional text and waits for approval after quoting each job. Google sign-in shares your name and email. Renderra receives the selected media, filename or public URL, job options, relevant IDs and optional text. Google Cloud hosts files and provides translation. ElevenLabs receives extracted audio for transcription. TypeSafe may screen scripts and transcripts. Google also generates the translated narration. Studio dubbing costs $0.15 per started minute per language, plus $0.02 for burned captions.

Keep signed links private. Upload links expire after six hours and downloads after seven days. Files stay while your account is open. On request, Renderra deletes the account and files within 30 days. [Privacy](https://dub.renderra.art/privacy/) · [Terms](https://dub.renderra.art/terms/)

## Inside

- `skills/renderra-dub/SKILL.md`: the skill.
- `.claude-plugin/`, `.codex-plugin/`, `.cursor-plugin/`, `plugin.json`: the same plugin for each client.
- MCP server: `https://dub.renderra.art/mcp`

[Prices](https://dub.renderra.art/pricing/) · [Questions](https://dub.renderra.art/faq/) · [support@renderra.art](mailto:support@renderra.art)
