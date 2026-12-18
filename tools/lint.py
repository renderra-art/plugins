"""Checks every release must pass before it goes to a plugin directory. Each rule is a rejection another vendor has
already hit in directory review; failing here costs seconds, failing there costs a review cycle.

    python3 tools/lint.py        # exits 1 and lists every finding

Rules
  files      Claude's directory accepts, from unverified organizations, only Markdown, text, JSON, YAML and images.
  listing    Descriptions fit in 500 characters (the Claude directory cuts them there).
  scanner    No wording the Claude policy scan reads as a credential read ("pass `x`" is read as the `pass`
             password manager), and no mention of passwords, tokens or secrets in skills.
  openai     The OpenAI package's listing has no credit, charge or price wording and names no third-party model
             or vendor. Skills must disclose pricing and processing.
  names      Folder, manifests, marketplace entries and skill all use one plugin name; versions agree everywhere.
  servers    Each plugin declares exactly its pinned MCP server (tools/pinned.json). OpenAI's portal refuses an
             update that adds, removes or replaces a server, so a change must be deliberate: edit the pin too.
  skills     Each skill has a "Use when" description, bundles instructions locally, and has the "Not connected yet?" steps.
  private    No tracked file contains a word from tools/private-words.txt (one per line, never committed): the
             owner's name, usernames and personal addresses. This repository is meant to be published.
"""
import json
import re
import sys
from pathlib import Path

from build_skills import render
from checks import REMOTE, workflow_errors

ROOT = Path(__file__).resolve().parent.parent
ALLOWED = {".md", ".txt", ".json", ".yaml", ".yml", ".png", ".jpg", ".jpeg", ".gif", ".webp", ".svg"}
MAX_DESCRIPTION = 500
SCANNER = [(r"\bpass(?:es|ing|ed)?\s+`", 'reword "pass `x`" as "set `x` to" or "send `x`"'),
           (r"\b(password|passphrase|credentials?|secret|access token|private key|\.ssh|\.env\b)", "credential wording")]
BILLING = r"\b(credits?|charges?|charged|billing|billed|invoice|subscription|pric(?:e|es|ing)|costs?|free|refund(?:ed|s)?|cents?)\b|[$¢€£]"
VENDORS = r"\b(elevenlabs|eleven labs|scribe|chirp|gemini|google|openai|gpt|sora|veo|heygen|anthropic|whisper|polar)\b"
findings: list[str] = []


def bad(where, what) -> None:
    findings.append(f"{where}: {what}")


def load(path: Path):
    try:
        return json.loads(path.read_text(encoding="utf-8"))
    except (OSError, ValueError) as e:
        bad(path.relative_to(ROOT), f"not readable JSON ({e})")
        return None


def frontmatter(text: str) -> dict:
    m = re.match(r"---\n(.*?)\n---\n", text, re.S)
    out = {}
    for line in (m.group(1) if m else "").splitlines():
        k, _, v = line.partition(":")
        out[k.strip()] = v.strip().strip('"')
    return out


def servers(obj) -> dict:
    """name -> url from any of the manifest shapes."""
    if not isinstance(obj, dict):
        return {}
    obj = obj.get("mcpServers", obj)
    return {n: s.get("url") for n, s in obj.items() if isinstance(s, dict)}


def main() -> int:
    pinned = load(ROOT / "tools" / "pinned.json") or {}
    markets = {p: load(ROOT / p / "marketplace.json") for p in (".claude-plugin", ".agents/plugins", ".cursor-plugin")}
    releases = {}
    plugins = sorted(p for p in ROOT.iterdir() if p.is_dir() and (p / ".claude-plugin" / "plugin.json").exists())
    for plugin in plugins:
        name = plugin.name
        rel = lambda p: str(p.relative_to(ROOT))                                       # noqa: E731
        # files
        for f in plugin.rglob("*"):
            if f.is_file() and f.suffix.lower() not in ALLOWED and f.name not in ("LICENSE",):
                bad(rel(f), f"file type {f.suffix or '(none)'} is not on the Claude directory allow-list")
        versions = set()
        # manifests: names, versions, listing length
        manifests = {d: load(plugin / d / "plugin.json") for d in (".", ".claude-plugin", ".codex-plugin", ".cursor-plugin")}
        for d, m in manifests.items():
            if m is None:
                continue
            if m.get("name") != name:
                bad(f"{name}/{d}/plugin.json", f'name is "{m.get("name")}", the folder is "{name}"')
            versions.add(m.get("version"))
            for field in ("description",):
                if len(m.get(field, "")) > MAX_DESCRIPTION:
                    bad(f"{name}/{d}/plugin.json", f"{field} is {len(m[field])} characters (limit {MAX_DESCRIPTION})")
        for client, manifest in manifests.items():
            if manifest and manifest.get("description") != (manifests[".claude-plugin"] or {}).get("description"):
                bad(name, f"{client} description differs from Claude")
        # openai listing
        codex = manifests.get(".codex-plugin") or {}
        listing = {"description": codex.get("description", ""), **{k: v for k, v in (codex.get("interface") or {}).items()
                                                                  if k in ("shortDescription", "longDescription")}}
        for field, text in listing.items():
            for rx, label in ((BILLING, "credit, charge or price wording"), (VENDORS, "a third-party model or vendor name")):
                m = re.search(rx, text, re.I)
                if m:
                    bad(f"{name}/.codex-plugin/plugin.json", f'{field} has {label}: "{m.group(0)}"')
            if len(text) > MAX_DESCRIPTION:
                bad(f"{name}/.codex-plugin/plugin.json", f"{field} is {len(text)} characters (limit {MAX_DESCRIPTION})")
        # servers
        want = pinned.get(name)
        for f in (".mcp.json", "mcp.json", ".codex-plugin/mcp.json"):
            if (plugin / f).exists():
                got = servers(load(plugin / f))
                if got != want:
                    bad(f"{name}/{f}", f"declares {got}, pinned is {want} (tools/pinned.json)")
        # skills
        skills = sorted((plugin / "skills").glob("*/SKILL.md"))
        if not skills:
            bad(name, "has no skill")
        for sk in skills:
            text, fm = sk.read_text(encoding="utf-8"), frontmatter(sk.read_text(encoding="utf-8"))
            if fm.get("name") != sk.parent.name or not sk.parent.name.startswith(name):
                bad(rel(sk), f'skill name "{fm.get("name")}" must match its folder and start with "{name}"')
            desc = fm.get("description", "")
            if not desc or "Use when" not in desc:
                bad(rel(sk), 'description must say what it does and "Use when ..."')
            if len(desc) > MAX_DESCRIPTION:
                bad(rel(sk), f"description is {len(desc)} characters (limit {MAX_DESCRIPTION})")
            if text != render(name):
                bad(rel(sk), "stale generated skill: run python3 tools/build_skills.py")
            for error in workflow_errors(name, text):
                bad(rel(sk), error)
            if "Not connected yet?" not in text:
                bad(rel(sk), 'must have the "Not connected yet?" steps')
            for rx, label in SCANNER:
                for m in re.finditer(rx, text, re.I):
                    bad(rel(sk), f'{label}: "{m.group(0)}"')
        for md in [*plugin.rglob("*.md"), ROOT / "README.md", ROOT / "llms.txt"]:
            if md.name != "SKILL.md":
                if REMOTE.search(" ".join(md.read_text(encoding="utf-8").split())):
                    bad(rel(md), "remote instruction retrieval")
                for rx, label in SCANNER[:1]:
                    for m in re.finditer(rx, md.read_text(encoding="utf-8"), re.I):
                        bad(rel(md), f'{label}: "{m.group(0)}"')
        # marketplaces
        for p, market in markets.items():
            if market is None:
                continue
            entry = next((e for e in market.get("plugins", []) if e.get("name") == name), None)
            if entry is None:
                bad(f"{p}/marketplace.json", f'has no entry named "{name}"')
                continue
            if entry.get("description") != (manifests[".claude-plugin"] or {}).get("description"):
                bad(p, f"{name} marketplace description differs")
            versions.add(entry.get("version"))
            if len(entry.get("description", "")) > MAX_DESCRIPTION:
                bad(f"{p}/marketplace.json", f"{name}: description over {MAX_DESCRIPTION} characters")
            if Path(entry.get("source", "")).name != name:
                bad(f"{p}/marketplace.json", f'{name}: source is "{entry.get("source")}"')
        if len(versions - {None}) != 1 or any(not (m or {}).get("version") for m in manifests.values()):
            bad(name, "missing or inconsistent release version")
        releases[name] = codex.get("version")
        if name == "renderra-subtitles":
            config = codex.get("mcpServers")
            if config != "./.codex-plugin/mcp.json" or load(plugin / config) != load(plugin / ".mcp.json"):
                bad(name, "Codex and Claude server configurations must match")
            for path in plugin.rglob("*.md"):
                if re.search(r"\binstall(?:ation)?\b|codex mcp login|\.mcp\.json|^```(?:sh|bash)", path.read_text(), re.I | re.M):
                    bad(rel(path), "keep client setup commands in the repository README")
    catalog_versions = set()
    for p, market in markets.items():
        if market:
            catalog_versions.add(market.get("version"))
            extra = {e.get("name") for e in market.get("plugins", [])} - {p.name for p in plugins}
            if extra:
                bad(f"{p}/marketplace.json", f"lists plugins with no folder: {sorted(extra)}")
    catalog_versions.discard(None)
    if len(catalog_versions) != 1:
        bad("versions", f"marketplace versions disagree: {sorted(catalog_versions)}")
    if set(pinned) != {p.name for p in plugins}:
        bad("tools/pinned.json", f"pins {sorted(pinned)}, plugins are {sorted(p.name for p in plugins)}")
    words_file = ROOT / "tools" / "private-words.txt"
    words = [w.strip().lower() for w in words_file.read_text().splitlines() if w.strip()] if words_file.exists() else []
    if words:
        import subprocess
        tracked = subprocess.run(["git", "ls-files", "-co", "--exclude-standard"], cwd=ROOT, capture_output=True, text=True).stdout.split("\n")
        for rel_path in filter(None, tracked):
            f = ROOT / rel_path
            if f.is_file() and f.suffix.lower() in ALLOWED | {".py", ".yml", ""}:
                low = f.read_text(encoding="utf-8", errors="ignore").lower()
                for w in words:
                    if w in low:
                        bad(rel_path, "contains a private word (see tools/private-words.txt)")
                        break
    else:
        print("note: tools/private-words.txt not found, the private-word check did not run")
    for f in findings:
        print("FAIL", f)
    print(f"{len(findings)} finding(s) in {len(plugins)} plugins" if findings else f"ok: {len(plugins)} plugins, {releases}")
    return 1 if findings else 0


if __name__ == "__main__":
    sys.exit(main())
