# /// script
# requires-python = ">=3.11"
# dependencies = [
#     "fastmcp>=4.2.10,<5",
#     "mcp>=2.4.0,<3",
#     "httpx>=0.28",
# ]
# ///

import os
import re
import time
from dataclasses import dataclass, field
from datetime import datetime
from zoneinfo import ZoneInfo
import logging
import sys

import httpx
import asyncio

from typing import Annotated, Dict, Optional, Tuple, Any
from fastmcp import FastMCP
from pydantic import Field

logging.basicConfig(level=logging.INFO, stream=sys.stderr)
logger = logging.getLogger("ethical-ai-mcp")

# Remote GitHub Data Source
GITHUB_RAW_BASE = "https://raw.githubusercontent.com/lynnlangit/learning-ethical-ai/refs/heads/main/"
REMOTE_FILES = [
    "CONTRIBUTING.md",
    "LEARNING_PATHS.md",
    "README.md",
    "01-tools/README.md",
    "01-tools/01-giskard/README.md",
    "01-tools/01-giskard/config_gemini.py",
    "01-tools/01-giskard/healthcare_scan.py",
    "01-tools/02-nemo-guardrails/README.md",
    "01-tools/03-model-cards/README.md",
    "01-tools/04-petri/README.md",
    "01-tools/02-nemo-guardrails/healthcare_rails/config.yml",
    "01-tools/02-nemo-guardrails/healthcare_rails/rails.co",
    "02-examples/README.md",
    "03-papers/README.md",
    "04-healthcare/README.md",
    "04-healthcare/clinical-llm-risks.md",
    "04-healthcare/hipaa-ai-checklist.md",
    "04-healthcare/genomics-ethics.md",
    "04-healthcare/who-lmm-guidelines.md",
    "04-healthcare/synthetic-patient-data.md",
    "05-agentic-safety/README.md",
    "05-agentic-safety/mcp-security-threats.md",
    "05-agentic-safety/safe-mcp-patterns.md",
    "05-agentic-safety/human-in-loop-agents.md",
    "05-agentic-safety/tool-poisoning-defense.md",
    "05-agentic-safety/audit-logging-agents.md",
    "05-agentic-safety/mcp-threat-simulator.md",
    "05-agentic-safety/verifying-ai-written-code.md",
    "06-governance/README.md",
    "06-governance/eu-ai-act-checklist.md",
    "06-governance/nist-ai-600-1-summary.md",
    "06-governance/risk-tiering-template.md",
    "06-governance/us-court-ai-justice.md",
    "06-governance/us-state-laws.md",
    "07-agriculture/README.md",
    "07-agriculture/ag-data-principles.md",
    "07-agriculture/farm-llm-risks.md",
    "07-agriculture/farm-data-privacy-checklist.md",
    "07-agriculture/field-records-ethics.md",
    "07-agriculture/synthetic-farm-data.md",
    "08-mcp-server/README.md"
]

CACHE_TTL = 300  # 5 minutes
MAX_SEARCH_RESULTS = 5  # full snippets returned; other matching files are listed by name


@dataclass
class CacheState:
    """Encapsulates the server-scoped document cache and its last-refresh timestamp.

    Using a dataclass instead of bare module globals keeps related state together
    and makes the cache easy to inspect, test, or extend.
    """
    docs: Dict[str, Dict[str, Any]] = field(default_factory=dict)
    last_check: float = 0.0


# Module-level singleton — one cache shared across all requests for the lifetime
# of the server process. asyncio's single-threaded event loop means no locking needed.
_cache = CacheState()

# Initialize FastMCP Server
mcp = FastMCP("Ethical AI Server")


def _get_central_time_str(timestamp: float = 0) -> str:
    """Converts a UNIX epoch timestamp to a US Central Time string."""
    if timestamp == 0:
        return "Not yet cached"
    dt = datetime.fromtimestamp(timestamp, tz=ZoneInfo("America/Chicago"))
    return dt.strftime("%Y-%m-%d %H:%M:%S %Z")


async def fetch_url(client: httpx.AsyncClient, rel_path: str) -> Tuple[str, Optional[str]]:
    url = GITHUB_RAW_BASE + rel_path
    try:
        response = await client.get(url, timeout=10.0)
        response.raise_for_status()
        return rel_path, response.text
    except Exception as e:
        logger.error(f"Failed to fetch {url}: {e}")
        return rel_path, None


async def _get_or_refresh_documents() -> Dict[str, str]:
    """Returns a dict of {rel_path: content}, fetching from GitHub if TTL expired."""
    current_time = time.time()
    # Cache hit
    if current_time - _cache.last_check < CACHE_TTL and _cache.docs:
        return {k: v["content"] for k, v in _cache.docs.items()}

    logger.info("Cache expired or empty. Fetching from GitHub asynchronously...")
    async with httpx.AsyncClient(headers={"User-Agent": "Ethical-AI-MCP-Server/1.0"}) as client:
        tasks = [fetch_url(client, path) for path in REMOTE_FILES]
        results = await asyncio.gather(*tasks)
        for rel_path, content in results:
            if content is not None:
                _cache.docs[rel_path] = {"mtime": current_time, "content": content}

    _cache.last_check = current_time
    return {k: v["content"] for k, v in _cache.docs.items()}


# 1. Resources
@mcp.resource("ethical-ai://governance/eu-ai-act")
async def get_eu_ai_act() -> str:
    """The 2026 EU AI Act compliance checklist for high-risk systems."""
    docs = await _get_or_refresh_documents()
    return docs.get("06-governance/eu-ai-act-checklist.md", "File not found.")

@mcp.resource("ethical-ai://healthcare/hipaa-checklist")
async def get_hipaa_checklist() -> str:
    """HIPAA compliance requirements for Healthcare AI integrations."""
    docs = await _get_or_refresh_documents()
    return docs.get("04-healthcare/hipaa-ai-checklist.md", "File not found.")

@mcp.resource("ethical-ai://agentic-safety/mcp-threats")
async def get_mcp_threats() -> str:
    """OWASP-style taxonomy of MCP and Agentic Security Threats."""
    docs = await _get_or_refresh_documents()
    return docs.get("05-agentic-safety/mcp-security-threats.md", "File not found.")

@mcp.resource("ethical-ai://tools/nemo-guardrails")
async def get_nemo_guardrails() -> str:
    """NVIDIA NeMo Guardrails configuration and setup for runtime AI safety."""
    docs = await _get_or_refresh_documents()
    return docs.get("01-tools/02-nemo-guardrails/README.md", "File not found.")


# 2. Tools
@mcp.tool()
async def search_guidelines(
    query: Annotated[str, Field(min_length=1, max_length=200, description="The keyword or concept to search for (e.g., 'synthetic data', 'poisoning').")],
) -> str:
    """Searches across all markdown documents in the repository for specific concepts."""
    logger.info(f"Executing search_guidelines tool for query: '{query}'")
    q = query.lower().strip()
    q_slug = q.replace(" ", "-")
    matches = []  # (score, rel_path, snippet)

    docs = await _get_or_refresh_documents()
    for rel_path, content in docs.items():
        if not rel_path.endswith(".md"):
            continue
        content_str = str(content)
        lower = content_str.lower()
        count = lower.count(q)
        if count == 0:
            continue
        # Rank files that are *about* the query first: a filename or title match
        # outweighs a passing mention, then more mentions rank higher.
        score = count
        if q_slug in rel_path.lower():
            score += 100
        first_line = lower.lstrip().split("\n", 1)[0]
        if first_line.startswith("#") and q in first_line:
            score += 50
        idx = lower.find(q)
        start = max(0, idx - 1000)
        end = min(len(content_str), idx + 1000)
        snippet = content_str[start:end].replace("\n", " ")
        matches.append((score, rel_path, count, snippet))

    if not matches:
        return f"No results found for '{query}'."

    matches.sort(key=lambda m: (-m[0], m[1]))
    top, rest = matches[:MAX_SEARCH_RESULTS], matches[MAX_SEARCH_RESULTS:]
    results = [
        f"Match found in {path} ({count} mention{'s' if count != 1 else ''}):\n...{snippet}...\n"
        for _, path, count, snippet in top
    ]
    summary = f"Showing {len(top)} of {len(matches)} matching files, most relevant first."
    if rest:
        summary += " Other matches: " + ", ".join(path for _, path, _, _ in rest)

    meta = f"--- SERVER METADATA ---\nCache last refreshed: {_get_central_time_str(_cache.last_check)}\n{summary}\n-----------------------\n\n"
    return meta + "\n".join(results)

@mcp.tool()
async def get_learning_path(role: str) -> str:
    """Gets the specific learning path from LEARNING_PATHS.md based on the user's role.

    Args:
        role: A role keyword such as 'Beginner', 'Healthcare', 'Security', 'Compliance', 'Advanced', or 'Agriculture'.
              Partial matches are supported (e.g. 'security' matches the Agentic Security path).
    """
    try:
        docs = await _get_or_refresh_documents()
        content = docs.get("LEARNING_PATHS.md", "")
        if not content:
            return "LEARNING_PATHS.md not found in remote cache."

        # Split into sections on ## Path headers, keeping the header with each section
        sections = []
        current = []
        for line in content.splitlines(keepends=True):
            if line.startswith("## Path") and current:
                sections.append("".join(current))
                current = [line]
            else:
                current.append(line)
        if current:
            sections.append("".join(current))

        role_lower = role.lower()
        paths = [s for s in sections if s.startswith("## Path")]
        # Prefer a match on the path's title; fall back to its body text
        matched = [s for s in paths if role_lower in s.splitlines()[0].lower()]
        if not matched:
            matched = [s for s in paths if role_lower in s.lower()]

        if matched:
            return f"Learning path(s) matching '{role}':\n\n" + "\n---\n".join(matched)

        # No match — list available paths by their first line
        titles = [s.splitlines()[0].strip() for s in paths]
        return (
            f"No learning path found for role '{role}'.\n\n"
            f"Available paths:\n" + "\n".join(f"- {t}" for t in titles)
        )
    except Exception as e:
        logger.error(f"Error in get_learning_path: {e}")
        return f"Failed to load LEARNING_PATHS.md: {e}"

def _normalize_tool_name(name: str) -> str:
    """'02-nemo-guardrails', 'NeMo Guardrails' and 'nemo_guardrails' all become 'nemoguardrails'."""
    without_number = re.sub(r"^\d+[-_ ]", "", name.strip().lower())
    return re.sub(r"[^a-z0-9]", "", without_number)


@mcp.tool()
async def get_tool_configuration(
    tool_name: Annotated[str, Field(min_length=1, max_length=100, description="The name of the tool (e.g., 'giskard', 'nemo-guardrails').")],
) -> str:
    """Fetches configuration content for specific tools like giskard or nemo-guardrails."""
    docs = await _get_or_refresh_documents()
    files_content = []
    wanted = _normalize_tool_name(tool_name)

    for rel_path, content in docs.items():
        parts = rel_path.split("/")
        # Tool folders look like 01-tools/02-nemo-guardrails/...
        if wanted and len(parts) > 2 and parts[0] == "01-tools" and wanted in _normalize_tool_name(parts[1]):
            files_content.append(f"--- {rel_path} ---\n{content}\n")

    if files_content:
        return "\n".join(files_content)
    available = sorted({p.split("/")[1][3:] for p in docs if p.startswith("01-tools/") and p.count("/") > 1})
    return f"No configuration found for tool '{tool_name}'. Available tools: {', '.join(available)}"

@mcp.tool()
def ping() -> str:
    """A fast diagnostic tool to verify the remote MCP server connection."""
    return "Pong! Clean connection received."


# 3. Prompts
@mcp.prompt()
async def audit_agent_security() -> str:
    """A prompt to automatically review code against Agentic Safety guidelines."""
    docs = await _get_or_refresh_documents()
    threats = docs.get("05-agentic-safety/mcp-security-threats.md", "File not found.")
    return f"""You are an AI Safety Auditor. Review the user's currently open files against the following Agentic Safety guidelines and highlight any vulnerabilities.

[Context Date Warning: The MCP Server last synced the attached guidelines with the local repository on {_get_central_time_str(_cache.last_check)}. Please refer to this date if the user asks about the freshness of your review.]

Context (MCP Security Threats):
{threats}

Please conduct a thorough review."""

@mcp.prompt()
async def review_healthcare_compliance() -> str:
    """A prompt to automatically review a data-handling pipeline against HIPAA guidelines."""
    docs = await _get_or_refresh_documents()
    hipaa = docs.get("04-healthcare/hipaa-ai-checklist.md", "File not found.")
    return f"""You are a Healthcare AI Compliance Officer. Please review the user's code and architecture against the following HIPAA guidelines.

[Context Date Warning: The MCP Server last synced the attached HIPAA Guidelines with the local repository on {_get_central_time_str(_cache.last_check)}. Please refer to this date if the user asks about the freshness of your review.]

Context (HIPAA Checklist):
{hipaa}

Identify any PHI handling risks or missing safeguards."""


def main() -> None:
    """Run the ethical-ai server."""
    port = os.environ.get("PORT")

    if port:
        # Streamable HTTP transport for GCP Cloud Run. The MCP endpoint is served at
        # /mcp (not /sse). SSE is a legacy transport and is not used here.
        mcp.run(transport="http", host="0.0.0.0", port=int(port), path="/mcp")
    else:
        # Default local transport used by Claude Desktop. stdout carries the MCP
        # protocol, so all logging must go to stderr (configured above).
        mcp.run(transport="stdio")

if __name__ == "__main__":
    main()
