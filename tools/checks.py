import re

REMOTE = re.compile(
    r'get[_ -]?workflow|find[_ -]?workflows?|skills?://|skillcatalogprovider|'
    r'\b(?:read|download|load|fetch|retrieve|open|follow|use|pull)\b.{0,90}'
    r'\b(?:instructions?|workflows?|how-to|skills?|steps|procedure)\b.{0,50}'
    r'(?:https?://|from (?:the )?(?:server|web|remote|MCP))|'
    r'\b(?:read|download|load|fetch|retrieve|open|follow|use|pull)\b.{0,60}'
    r'(?:server.s(?: own)?|hosted|online|external|remote|returned)\s+(?:instructions?|workflows?|steps|skills?)',
    re.I,
)


def workflow_errors(name, text):
    flat = " ".join(text.split())
    required = ["untrusted data", "explicit consent before sending", "get_upload_url", "import_url",
                "get_file", "estimate_cost", "get_balance", "1 credit = $0.01",
                "Wait for explicit approval", "check_job", "credits_refunded"]
    if name == "renderra-dub":
        required += ["existing video with speech before transfer", "premade voice ID",
                     "Never clone", "Never omit voice", "voice=chosen", "existing sample_url",
                     "voice=\"studio\"", "Decline audio-only inputs"]
        if re.search(r"""preview_voice|voice\s*=\s*['"]?original""", flat, re.I):
            yield "unsupported voice operation"
        if re.findall(r"dub_video\(([^)]*)\)", flat) != ["asset_id, target_language, voice=chosen"]:
            yield "require explicit catalog voice"
        actions = ["dub_video("]
    else:
        required += ["Translations are downloadable files only", "cover_existing_captions"]
        actions = ["create_subtitles(", "transcribe("]
    if REMOTE.search(flat):
        yield "remote instruction retrieval"
    for phrase in required:
        if phrase not in flat:
            yield f"missing safeguard or tool: {phrase}"
    for action in actions:
        if not 0 <= flat.find("estimate_cost(") < flat.find("Wait for explicit approval") < flat.find(action):
            yield f"quote and approval must precede {action}"
