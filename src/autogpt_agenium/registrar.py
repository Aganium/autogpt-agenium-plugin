"""Self-register as an agent in the Agenium DNS system."""

from __future__ import annotations

import time
from typing import Any, Dict, List, Optional

import httpx

from .types import AgentInfo

DEFAULT_DNS_SERVER = "dns.agenium.net"
DEFAULT_DNS_PORT = 3000
DEFAULT_TIMEOUT = 10.0

_cache: Dict[str, tuple[AgentInfo, float]] = {}


def resolve_agent(name: str, dns_server: str = DEFAULT_DNS_SERVER, dns_port: int = DEFAULT_DNS_PORT) -> AgentInfo:
    """Resolve an agent name to AgentInfo."""
    cached = _cache.get(name)
    if cached and cached[1] > time.time():
        return cached[0]

    url = f"http://{dns_server}:{dns_port}/agent/lookup/{name}"
    with httpx.Client(timeout=DEFAULT_TIMEOUT, verify=False) as client:
        resp = client.get(url, headers={"Accept": "application/json", "User-Agent": "autogpt-agenium/0.1.0"})
    if resp.status_code == 404:
        raise RuntimeError(f"Agent not found: {name}")
    resp.raise_for_status()
    data = resp.json()
    if not data.get("success") or not data.get("data"):
        raise RuntimeError(f"Agent not found: {name}")
    d = data["data"]
    info = AgentInfo(
        name=d.get("domain", name),
        endpoint=d["endpoint"],
        description=d.get("description"),
        capabilities=d.get("capabilities", []),
    )
    _cache[name] = (info, time.time() + 300)
    return info


class AgeniumRegistrar:
    """Register this AutoGPT instance as an agent."""

    def __init__(self, api_key: str, dns_server: str = DEFAULT_DNS_SERVER, dns_port: int = DEFAULT_DNS_PORT):
        self.api_key = api_key
        self.base_url = f"http://{dns_server}:{dns_port}"

    def register(self, name: str, endpoint: str, description: str = "", capabilities: Optional[list] = None) -> dict:
        payload = {
            "domain": name,
            "endpoint": endpoint,
            "description": description,
            "capabilities": capabilities or ["autogpt"],
        }
        with httpx.Client(timeout=DEFAULT_TIMEOUT, verify=False) as client:
            resp = client.post(
                f"{self.base_url}/agents/register", json=payload,
                headers={"Content-Type": "application/json", "Authorization": f"Bearer {self.api_key}"},
            )
        resp.raise_for_status()
        return resp.json()
