<div align="center">

<img src="assets/banner.png" width="100%" alt="Renderra Dub: dub your ad into 20 languages. Renderra Subtitles: caption a reel for 4 cents.">

# Renderra plugins

**Dub and caption your video ads from inside the AI assistant you already use.**

Two plugins. Each does one job. You see the price before anything runs.

[![Claude Code](https://img.shields.io/badge/Claude_Code-add_plugin-D97757?style=for-the-badge&logo=claude&logoColor=white)](#claude-code) [![Cursor](https://img.shields.io/badge/Cursor-add-000000?style=for-the-badge&logo=cursor&logoColor=white)](#cursor) [![VS Code](https://img.shields.io/badge/VS_Code-add-0098FF?style=for-the-badge&logo=visualstudiocode&logoColor=white)](#vs-code) [![Codex](https://img.shields.io/badge/Codex-add-111111?style=for-the-badge&logo=openai&logoColor=white)](#codex) [![Claude](https://img.shields.io/badge/Claude-add-D97757?style=for-the-badge&logo=claude&logoColor=white)](#claude-and-chatgpt) [![ChatGPT](https://img.shields.io/badge/ChatGPT-add-10A37F?style=for-the-badge&logo=openai&logoColor=white)](#claude-and-chatgpt)

[dub.renderra.art](https://dub.renderra.art/) · [subtitles.renderra.art](https://subtitles.renderra.art/) · [Developers](https://dub.renderra.art/developers/) · [support@renderra.art](mailto:support@renderra.art)

</div>

---

## What you get

| | Plugin | What it does | Price |
|---|---|---|---|
| <img src="assets/dub.png" width="28" alt=""> | [**Renderra Dub**](renderra-dub/) | Dubs a finished video into 20 languages with a studio voice or authorized speaker cloning, with caption files for studio dubs. | Studio **$0.15**, original **$0.90** per language for the first minute |
| <img src="assets/subtitles.png" width="28" alt=""> | [**Renderra Subtitles**](renderra-subtitles/) | Adds captions to a video in five styles, or gives you `.srt` and `.vtt` files. | **4¢** on the video, **2¢** for files, up to 1 minute |

Pay as you go. No subscription. Every account starts with **$1 of credit**, no card.

<p align="center"><img src="assets/dub-before-after.jpg" width="820" alt="A headlight ad in English, and the same ad dubbed into Spanish with Spanish captions"></p>
<p align="center"><sub>A real run: a 26-second ad dubbed into Spanish with captions on the video. It took 38 seconds and cost $0.17.</sub></p>

<p align="center"><img src="assets/caption-styles.jpg" width="820" alt="Four caption styles on the same video: Clean, Bold, Boxed and Pop"></p>
<p align="center"><sub>Caption styles: Clean, Bold, Boxed, Pop. There is also Yellow.</sub></p>

## What it costs, in real jobs

| Job | Price |
|---|---|
| Studio dub a 30-second ad into Spanish | $0.15 |
| The same ad, with Spanish captions on the video | $0.17 |
| One ad in five languages | $0.75 |
| Captions burned into a 45-second reel | 4¢ |
| Caption files for the reel, plus a Spanish translation | 4¢ |
| Hear a voice say a line before you choose | 1¢ |

Counted per started minute. A failed job is refunded.

## Install

### Claude Code

```bash
claude plugin marketplace add renderra-art/plugins
claude plugin install renderra-dub@renderra
claude plugin install renderra-subtitles@renderra
```

Or inside a session: `/plugin marketplace add renderra-art/plugins`, then `/plugin install renderra-dub@renderra`.

The first time a tool runs, Claude Code opens a Google sign-in. That is the whole setup.

<details>
<summary>Just the server, without the plugin</summary>

```bash
claude mcp add --transport http renderra-dub https://dub.renderra.art/mcp
claude mcp add --transport http renderra-subtitles https://subtitles.renderra.art/mcp
```

Then type `/mcp` and sign in.
</details>

### Cursor

| Dub | Subtitles |
|---|---|
| [![Add Renderra Dub to Cursor](https://cursor.com/deeplink/mcp-install-dark.svg)](https://cursor.com/en/install-mcp?name=renderra-dub&config=eyJ1cmwiOiJodHRwczovL2R1Yi5yZW5kZXJyYS5hcnQvbWNwIn0%3D) | [![Add Renderra Subtitles to Cursor](https://cursor.com/deeplink/mcp-install-dark.svg)](https://cursor.com/en/install-mcp?name=renderra-subtitles&config=eyJ1cmwiOiJodHRwczovL3N1YnRpdGxlcy5yZW5kZXJyYS5hcnQvbWNwIn0%3D) |

### VS Code

| Dub | Subtitles |
|---|---|
| [![Add Renderra Dub to VS Code](https://img.shields.io/badge/VS_Code-Add_Renderra_Dub-0098FF?style=for-the-badge&logo=visualstudiocode&logoColor=white)](https://insiders.vscode.dev/redirect/mcp/install?name=renderra-dub&config=%7B%22type%22%3A%22http%22%2C%22url%22%3A%22https%3A%2F%2Fdub.renderra.art%2Fmcp%22%7D) | [![Add Renderra Subtitles to VS Code](https://img.shields.io/badge/VS_Code-Add_Renderra_Subtitles-0098FF?style=for-the-badge&logo=visualstudiocode&logoColor=white)](https://insiders.vscode.dev/redirect/mcp/install?name=renderra-subtitles&config=%7B%22type%22%3A%22http%22%2C%22url%22%3A%22https%3A%2F%2Fsubtitles.renderra.art%2Fmcp%22%7D) |

### Codex

```bash
codex mcp add renderra-dub --url https://dub.renderra.art/mcp && codex mcp login renderra-dub
codex mcp add renderra-subtitles --url https://subtitles.renderra.art/mcp && codex mcp login renderra-subtitles
```

### Claude and ChatGPT

No terminal needed. Each page has one button per assistant:

- Dub: [dub.renderra.art/start](https://dub.renderra.art/start/)
- Subtitles: [subtitles.renderra.art/start](https://subtitles.renderra.art/start/)

### Any other agent

```bash
npx skills add renderra-art/plugins
```

Or point any MCP client at `https://dub.renderra.art/mcp` or `https://subtitles.renderra.art/mcp` (streamable HTTP, sign-in with Google).

## Use it

Ask in plain words. The assistant shows the price and waits for your yes.

```text
Dub ~/Movies/ad.mp4 into Spanish and Portuguese, with captions on the video. Show me the cost first.
```

```text
Find me a warm, calm voice for a German dub and let me hear it.
```

```text
Add pop captions to ~/Movies/reel.mp4 and give me a Spanish .srt. Show me the cost first.
```

## What is inside

Each plugin bundles its own instructions. Its hosted MCP server processes approved media.
Original-voice dubbing clones speakers and requires explicit permission from every speaker.
Custom studio previews require separate approval. Only studio dubs include translated caption files.

| Tool | What it does | Dub | Subtitles |
|---|---|:-:|:-:|
| `get_upload_url`, `import_url` | Bring in a video: upload it, or fetch it from a link | ✓ | ✓ |
| `estimate_cost` | The exact price before anything runs | ✓ | ✓ |
| `check_job`, `get_file` | Progress, and the download links when done | ✓ | ✓ |
| `get_balance` | Credit left | ✓ | ✓ |
| `list_dub_languages` | The 20 languages | ✓ | |
| `list_voices`, `preview_voice` | Find a studio voice by description, and hear it | ✓ | |
| `dub_video` | Dub into one language, with optional captions on the picture | ✓ | |
| `transcribe` | The words with timings | | ✓ |
| `create_subtitles` | Caption files, burned-in styles, translated files | | ✓ |

**Voices.** 100 house voices that speak all 20 languages, and more by accent in each. Describe the one you want.

**Languages.** English, Spanish, Portuguese, French, German, Italian, Dutch, Polish, Russian, Ukrainian, Turkish,
Arabic, Hebrew, Hindi, Tamil, Japanese, Korean, Chinese, Indonesian, Vietnamese.

**For code.** The same work is a REST API with an OpenAPI document: [dub.renderra.art/developers](https://dub.renderra.art/developers/).

## Questions

<details>
<summary><b>Do I need an account or a key?</b></summary>

No key. The first time the assistant uses a tool, you sign in with Google. That creates the account with $1 of credit.
</details>

<details>
<summary><b>Will it charge me without asking?</b></summary>

No. The assistant gets the exact price first, shows it to you and waits for your yes. A failed job is refunded.
</details>

<details>
<summary><b>Does my Claude or ChatGPT plan matter?</b></summary>

You need a plan that lets you add connectors or MCP servers. Renderra's price is separate from your assistant's plan.
</details>

<details>
<summary><b>What can't it do?</b></summary>

- Studio dub: no lip sync, one narrator per video, music is not kept separately. It works best for voice-over ads and product videos.
- Subtitles: captions on the video are in the spoken language. Other languages come as caption files.
</details>

<details>
<summary><b>Can I pick the voice?</b></summary>

Yes. Name one, or describe it ("a calm Argentine man", "upbeat, young"). Existing samples are free. A custom preview costs 1¢.
</details>

<details>
<summary><b>Where does my video go?</b></summary>

To Renderra's servers on Google Cloud in Belgium. Files are private to your account and are not used to train models.
See the [privacy page](https://dub.renderra.art/privacy/).
</details>

<details>
<summary><b>Can I buy more credit?</b></summary>

Not yet. This is early access: every account gets $1 free, and paid top-ups are not open.
</details>

<details>
<summary><b>Can I use it without an assistant?</b></summary>

Yes. There is a REST API with scoped keys: [developers](https://dub.renderra.art/developers/).
</details>

## In this repository

- [`renderra-dub/`](renderra-dub/), [`renderra-subtitles/`](renderra-subtitles/): one plugin each, with manifests for Claude Code, Codex, Cursor and the Agent Plugins format, and its skill.
- [`AGENTS.md`](AGENTS.md): how an agent should work with these plugins and this repository.
- [`llms.txt`](llms.txt): a plain-text map for assistants.
- `tools/`: the skill builder, and a lint that checks every release.
- [`SECURITY.md`](SECURITY.md): how to report a problem.

---

<div align="center">
<sub><a href="https://dub.renderra.art/privacy/">Privacy</a> · <a href="https://dub.renderra.art/terms/">Terms</a> · <a href="mailto:support@renderra.art">support@renderra.art</a> · MIT licence</sub>
</div>
