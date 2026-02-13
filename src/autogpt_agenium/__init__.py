"""AutoGPT plugin for the Agenium agent:// protocol."""

from .plugin import AgeniumPlugin
from .commands import agent_send, agent_resolve, agent_discover
from .registrar import AgeniumRegistrar

__all__ = [
    "AgeniumPlugin",
    "agent_send",
    "agent_resolve",
    "agent_discover",
    "AgeniumRegistrar",
]
