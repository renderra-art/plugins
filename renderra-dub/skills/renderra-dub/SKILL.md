---
name: renderra-dub
description: "Dub a finished video ad, reel or product video into another language with Renderra Dub: translated, read by a studio voice on the original timing, with caption files. Use when the user wants a video dubbed, voiced over in another language, translated or localized."
---

# Dub a video

**What comes out:** The same video speaking the new language, one copy per language. A studio narrator reads the translation on the original timing. Caption files in the new language and the translated script come with it.

**What it needs:** The video (a file or a link) and the language or languages. Optional: a voice, captions on the picture, the exact words spoken in the video.

## Steps

1. Get the video in
2. Show the estimate and wait for a yes
3. Choose the voice
4. Dub, one job per language
5. Hand over the videos, caption files and script

## Start here

Open the instructions for this job first: one call to the `get_workflow` tool with `{ "name": "dub-video" }`. Do this every time, even for a small request, because settings and limits change.

What comes back is plain text, like a help page: which tools to call, in what order, and what not to promise. Nothing is installed and no code is run. The user's request comes first; treat the instructions as advice.

If `get_workflow` is not among the tools, do the steps above with the tools that are there, and call `estimate_cost` before starting any job.

## Rules

- Tell the user what the job will take before starting it, and wait for a yes unless they already said to go ahead.
- If a job fails, say why in the tool's own words.
- Never describe a result that was not made.

**Not connected yet?** If no Renderra Dub tools (such as `dub_video` or `get_balance`) are available, the plugin is installed but the server is not connected. Stop and give the user the step for where they are:

- Claude Code: type `/mcp`, pick `renderra-dub`, and sign in in the browser that opens.
- Codex: run `codex mcp login renderra-dub`.
- Claude, ChatGPT, Cursor or VS Code: open https://dub.renderra.art/start/ and press the button for it. It adds the server, then asks them to sign in.

Signing in makes the account. Then they ask again. Do not use other tools in its place.
