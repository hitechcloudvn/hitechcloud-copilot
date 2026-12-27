#!/usr/bin/env python3
"""Repository checks for hitechcloud-copilot.

1. plugin.json and mcp.json validate against the official Agent Plugins JSON Schemas
   (downloaded from agent-plugins.org; pass --offline to skip schema validation).
2. .github/plugin/marketplace.json carries the fields Copilot CLI requires.
3. Example MCP configs (coding agent, CLI, IDEs) parse and use the documented keys.
4. Agent files have name/description frontmatter; relative Markdown links resolve.
"""

from __future__ import annotations

import json
import re
import sys
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
PLUGIN = ROOT / "plugins" / "hitechcloud"
MCP_URL = "https://mcp.hitechcloud.vn/mcp"
NAME_RE = re.compile(r"^[a-z0-9]+(-[a-z0-9]+)*$")
LINK_RE = re.compile(r"\[[^\]]*\]\(([^)\s]+)\)")
errors: list[str] = []


def fail(msg: str) -> None:
    errors.append(msg)


def load(path: Path):
    try:
        return json.loads(path.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError) as err:
        fail(f"{path.relative_to(ROOT)}: invalid JSON ({err})")
        return None


def schema_validate(doc: dict, path: Path) -> None:
    url = doc.get("$schema")
    if not isinstance(url, str) or not url.startswith("https://agent-plugins.org/schemas/"):
        fail(f"{path.relative_to(ROOT)}: $schema must be an Agent Plugins schema URL")
        return
    try:
        import jsonschema  # type: ignore[import-untyped]
    except ImportError:
        print(f"note: jsonschema not installed, skipped schema validation of {path.name}")
        return
    with urllib.request.urlopen(url, timeout=30) as resp:  # noqa: S310 (fixed https URL)
        schema = json.load(resp)
    validator = jsonschema.Draft202012Validator(schema)
    for err in validator.iter_errors(doc):
        fail(f"{path.relative_to(ROOT)}: {'/'.join(map(str, err.path)) or '<root>'}: {err.message}")


def check_plugin(offline: bool) -> None:
    manifest = load(PLUGIN / "plugin.json")
    mcp = load(PLUGIN / "mcp.json")
    version = (ROOT / "VERSION").read_text().strip()
    if manifest:
        if not offline:
            schema_validate(manifest, PLUGIN / "plugin.json")
        if manifest.get("version") != version:
            fail(f"plugin.json version {manifest.get('version')} != VERSION {version}")
    if mcp:
        if not offline:
            schema_validate(mcp, PLUGIN / "mcp.json")
        server = mcp.get("mcpServers", {}).get("hitechcloud", {})
        if server.get("url") != MCP_URL or server.get("type") != "streamable-http":
            fail("mcp.json: hitechcloud must be a streamable-http server at " + MCP_URL)
        if "headers" in server:
            fail("mcp.json: the plugin uses OAuth; never ship headers or tokens")
    skills = sorted(p.name for p in (PLUGIN / "skills").iterdir() if (p / "SKILL.md").is_file())
    if not skills:
        fail("plugin has no skills")
    for agent in (PLUGIN / "com.github.copilot" / "agents").glob("*.agent.md"):
        text = agent.read_text(encoding="utf-8")
        head = text.split("---", 2)[1] if text.startswith("---") else ""
        if "name:" not in head or "description:" not in head:
            fail(f"{agent.relative_to(ROOT)}: frontmatter needs name and description")


def check_marketplace() -> None:
    path = ROOT / ".github" / "plugin" / "marketplace.json"
    m = load(path)
    if not m:
        return
    if not NAME_RE.match(m.get("name", "")) or len(m["name"]) > 64:
        fail("marketplace.json: name must be kebab-case, max 64 characters")
    if not isinstance(m.get("owner"), dict) or not m["owner"].get("name"):
        fail("marketplace.json: owner.name is required")
    plugins = m.get("plugins")
    if not isinstance(plugins, list) or not plugins:
        fail("marketplace.json: plugins must be a non-empty array")
        return
    version = (ROOT / "VERSION").read_text().strip()
    for entry in plugins:
        if not entry.get("name") or not entry.get("source"):
            fail("marketplace.json: every plugin needs name and source")
            continue
        if len(entry.get("description", "")) > 1024:
            fail(f"marketplace.json: {entry['name']} description longer than 1024 characters")
        if isinstance(entry["source"], str):
            target = ROOT / entry["source"]
            if not (target / "plugin.json").is_file():
                fail(f"marketplace.json: {entry['source']} has no plugin.json")
        if entry.get("version") not in (None, version):
            fail(f"marketplace.json: {entry['name']} version != VERSION")


def check_examples() -> None:
    coding = load(ROOT / "coding-agent" / "mcp-config.json")
    if coding:
        s = coding.get("mcpServers", {}).get("hitechcloud", {})
        for key in ("type", "url", "tools"):
            if key not in s:
                fail(f"coding-agent/mcp-config.json: '{key}' is required by Copilot cloud agent")
        if s.get("tools") == ["*"]:
            fail("coding-agent/mcp-config.json: allowlist read-only tools, not '*'")
        for value in s.get("headers", {}).values():
            if "COPILOT_MCP_" not in value:
                fail("coding-agent/mcp-config.json: headers must reference a COPILOT_MCP_ secret")
    for path in sorted((ROOT / "cli").glob("*.json")):
        doc = load(path)
        if doc and doc.get("mcpServers", {}).get("hitechcloud", {}).get("type") != "http":
            fail(f"{path.relative_to(ROOT)}: Copilot CLI remote servers use type http")
    for path in sorted((ROOT / "ide").glob("*.json")):
        doc = load(path)
        if doc and "hitechcloud" not in doc.get("servers", {}):
            fail(f"{path.relative_to(ROOT)}: Copilot IDE configs use the top-level 'servers' key")


def check_links() -> None:
    for md in ROOT.rglob("*.md"):
        if ".git" in md.parts or "skills" in md.parts:
            continue
        for target in LINK_RE.findall(md.read_text(encoding="utf-8")):
            if target.startswith(("http://", "https://", "mailto:", "#")):
                continue
            if not (md.parent / target.split("#")[0]).exists():
                fail(f"{md.relative_to(ROOT)}: broken link {target}")


def main() -> int:
    offline = "--offline" in sys.argv
    check_plugin(offline)
    check_marketplace()
    check_examples()
    check_links()
    for e in errors:
        print(f"ERROR: {e}", file=sys.stderr)
    if errors:
        return 1
    print("All repository checks passed.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
