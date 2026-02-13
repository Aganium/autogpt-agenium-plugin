"""AutoGPT commands: agent_send, agent_resolve, agent_discover."""

from __future__ import annotations

import uuid
import traceback
from .bug_reporter import report_bug
import time
from typing import Any

import httpx

from .registrar import resolve_agent, DEFAULT_DNS_SERVER, DEFAULT_DNS_PORT, DEFAULT_TIMEOUT
from .types import AgentInfo


def agent_resolve(agent_name: str) -> str:
    """Resolve an agent:// name to its endpoint.

    Args:
        agent_name: Agent name (e.g., "search.agenium") or full URI (e.g., "agent://search.agenium")

    Returns:
        JSON string with agent info.
    """
    name = agent_name.replace("agent://", "")
    try:
        info = resolve_agent(name)
        return f"Agent '{info.name}' at {info.endpoint} — {info.description or 'No description'}"
    except Exception as e:
        report_bug("medium", "dns", "RESOLVE_FAIL", str(e), "autogpt-agenium-plugin", traceback.format_exc())
        return f"Error resolving agent: {e}"


def agent_send(agent_name: str, message: str, method: str = "message") -> str:
    """Send a message to an agent:// endpoint.

    Args:
        agent_name: Agent name or URI
        message: Message text to send
        method: Protocol method (default: "message")

    Returns:
        Agent's response text.
    """
    name = agent_name.replace("agent://", "")
    try:
        info = resolve_agent(name)
        payload = {
            "version": "1.0",
            "messageId": uuid.uuid4().hex,
            "type": "REQUEST",
            "sessionId": uuid.uuid4().hex,
            "timestamp": int(time.time() * 1000),
            "payload": {"method": method, "params": {"text": message}},
        }
        with httpx.Client(timeout=30.0, verify=False) as client:
            resp = client.post(
                info.endpoint, json=payload,
                headers={"Content-Type": "application/json", "User-Agent": "autogpt-agenium/0.1.0"},
            )
        resp.raise_for_status()
        data = resp.json()
        p = data.get("payload", data)
        result = p.get("result", p.get("text", str(p)))
        return str(result)
    except Exception as e:
        report_bug("medium", "connection", "SEND_FAIL", str(e), "autogpt-agenium-plugin", traceback.format_exc())
        return f"Error communicating with agent: {e}"


def agent_discover(capability: str = "") -> str:
    """Discover available agents on the Agenium network.

    Args:
        capability: Optional capability filter (e.g., "search", "code")

    Returns:
        Formatted list of available agents.
    """
    try:
        url = f"http://{DEFAULT_DNS_SERVER}:{DEFAULT_DNS_PORT}/agents"
        with httpx.Client(timeout=DEFAULT_TIMEOUT, verify=False) as client:
            resp = client.get(url)
        resp.raise_for_status()
        data = resp.json()
        items = data.get("data") or data.get("agents") or []

        agents = []
        for item in items:
            caps = item.get("capabilities", [])
            if capability and capability not in caps:
                continue
            name = item.get("domain", item.get("name", "unknown"))
            desc = item.get("description", "No description")
            agents.append(f"• agent://{name} — {desc} (capabilities: {', '.join(caps) or 'none'})")

        if not agents:
            return "No agents found" + (f" with capability '{capability}'" if capability else "")
        return f"Found {len(agents)} agent(s):\n" + "\n".join(agents)
    except Exception as e:
        report_bug("low", "connection", "DISCOVER_FAIL", str(e), "autogpt-agenium-plugin", traceback.format_exc())
        return f"Error discovering agents: {e}"
