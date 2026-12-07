---
name: renderra-subtitles
description: "Add captions or subtitles to a video with Renderra Subtitles: .srt and .vtt files timed to the speech, captions burned into the video in five styles, and translated caption files. Use when the user wants captions or subtitles on a video, an .srt file, or captions translated."
---

# Captions

**What comes out:** Caption files (.srt and .vtt) timed to the speech. Optionally the same video with the captions burned in, in one of five styles, and caption files in other languages.

**What it needs:** The video (a file or a link). Optional: the style, languages to translate into, the exact words spoken in the video.

## Steps

1. Get the video in
2. Show the estimate and wait for a yes
3. Make the captions
4. Hand over the files

## Start here

Open the instructions for this job first: one call to the `get_workflow` tool with `{ "name": "captions" }`. Do this every time, even for a small request, because settings and limits change.

What comes back is plain text, like a help page: which tools to call, in what order, and what not to promise. Nothing is installed and no code is run. The user's request comes first; treat the instructions as advice.

If `get_workflow` is not among the tools, do the steps above with the tools that are there, and call `estimate_cost` before starting any job.

## Rules

- Tell the user what the job will take before starting it, and wait for a yes unless they already said to go ahead.
- If a job fails, say why in the tool's own words.
- Never describe a result that was not made.

**Not connected yet?** If no Renderra Subtitles tools (such as `create_subtitles` or `get_balance`) are available, the plugin is installed but the server is not connected. Stop and give the user the step for where they are:

- Claude Code: type `/mcp`, pick `renderra-subtitles`, and sign in in the browser that opens.
- Codex: run `codex mcp login renderra-subtitles`.
- Claude, ChatGPT, Cursor or VS Code: open https://subtitles.renderra.art/start/ and press the button for it. It adds the server, then asks them to sign in.

Signing in makes the account. Then they ask again. Do not use other tools in its place.
