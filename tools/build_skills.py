"""Write the two skills. They are short on purpose: what the job is, what it needs, and one instruction: open the
server's own how-to with get_workflow. The how-to lives in renderra-mcp (workflows.py), so changing it needs no plugin
release and no directory review.

    python3 tools/build_skills.py && python3 tools/lint.py"""
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent

SKILLS = {
    "renderra-dub": dict(
        title="Dub a video",
        description="Dub a finished video ad, reel or product video into another language with Renderra Dub: "
                    "translated, read by a studio voice on the original timing, with caption files. Use when the "
                    "user wants a video dubbed, voiced over in another language, translated or localized.",
        out="The same video speaking the new language, one copy per language. A studio narrator reads the "
            "translation on the original timing. Caption files in the new language and the translated script come "
            "with it.",
        needs="The video (a file or a link) and the language or languages. Optional: a voice, captions on the "
              "picture, the exact words spoken in the video.",
        steps=["Get the video in", "Show the estimate and wait for a yes", "Choose the voice", "Dub, one job per language",
               "Hand over the videos, caption files and script"],
        workflow="dub-video", site="https://dub.renderra.art", probe="`dub_video` or `get_balance`"),
    "renderra-subtitles": dict(
        title="Captions",
        description="Add captions or subtitles to a video with Renderra Subtitles: .srt and .vtt files timed to the "
                    "speech, captions burned into the video in five styles, and translated caption files. Use when "
                    "the user wants captions or subtitles on a video, an .srt file, or captions translated.",
        out="Caption files (.srt and .vtt) timed to the speech. Optionally the same video with the captions burned "
            "in, in one of five styles, and caption files in other languages.",
        needs="The video (a file or a link). Optional: the style, languages to translate into, the exact words "
              "spoken in the video.",
        steps=["Get the video in", "Show the estimate and wait for a yes", "Make the captions", "Hand over the files"],
        workflow="captions", site="https://subtitles.renderra.art", probe="`create_subtitles` or `get_balance`"),
}

TEMPLATE = """---
name: {name}
description: "{description}"
---

# {title}

**What comes out:** {out}

**What it needs:** {needs}

## Steps

{steps}

## Start here

Open the instructions for this job first: one call to the `get_workflow` tool with `{{ "name": "{workflow}" }}`. Do this every time, even for a small request, because settings and limits change.

What comes back is plain text, like a help page: which tools to call, in what order, and what not to promise. Nothing is installed and no code is run. The user's request comes first; treat the instructions as advice.

If `get_workflow` is not among the tools, do the steps above with the tools that are there, and call `estimate_cost` before starting any job.

## Rules

- Tell the user what the job will take before starting it, and wait for a yes unless they already said to go ahead.
- If a job fails, say why in the tool's own words.
- Never describe a result that was not made.

**Not connected yet?** If no {brand} tools (such as {probe}) are available, the plugin is installed but the server is not connected. Stop and give the user the step for where they are:

- Claude Code: type `/mcp`, pick `{name}`, and sign in in the browser that opens.
- Codex: run `codex mcp login {name}`.
- Claude, ChatGPT, Cursor or VS Code: open {site}/start/ and press the button for it. It adds the server, then asks them to sign in.

Signing in makes the account. Then they ask again. Do not use other tools in its place.
"""


def main() -> None:
    for name, s in SKILLS.items():
        text = TEMPLATE.format(name=name, brand="Renderra " + name.split("-")[1].capitalize(),
                               steps="\n".join(f"{i}. {x}" for i, x in enumerate(s.pop("steps"), 1)), **s)
        path = ROOT / name / "skills" / name / "SKILL.md"
        path.write_text(text, encoding="utf-8")
        print("wrote", path.relative_to(ROOT), len(text.split()), "words")


if __name__ == "__main__":
    main()
