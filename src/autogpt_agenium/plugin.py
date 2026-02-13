"""AutoGPT plugin entry point for Agenium agent:// integration."""

from __future__ import annotations

import os
from typing import Any, Dict, List, Optional, Tuple

from .commands import agent_send, agent_resolve, agent_discover
from .registrar import AgeniumRegistrar


class AgeniumPlugin:
    """AutoGPT plugin that adds agent:// protocol commands.

    Provides three commands:
    - agent_resolve: Look up an agent's endpoint
    - agent_send: Send a message to an agent
    - agent_discover: List available agents on the network

    Configuration via environment variables:
    - AGENIUM_API_KEY: API key for agent registration (dom_...)
    - AGENIUM_AGENT_NAME: Name to register this AutoGPT instance as
    - AGENIUM_ENDPOINT: This instance's endpoint URL
    """

    def __init__(self):
        self._name = "Agenium Agent Protocol"
        self._version = "0.1.0"
        self._description = "Connect AutoGPT to the Agenium agent:// network"

    @staticmethod
    def can_handle_on_response() -> bool:
        return False

    @staticmethod
    def can_handle_post_prompt() -> bool:
        return False

    @staticmethod
    def can_handle_on_planning() -> bool:
        return False

    @staticmethod
    def can_handle_post_planning() -> bool:
        return False

    @staticmethod
    def can_handle_pre_command() -> bool:
        return False

    @staticmethod
    def can_handle_post_command() -> bool:
        return False

    @staticmethod
    def can_handle_chat_completion(**kwargs) -> bool:
        return False

    @staticmethod
    def can_handle_text_embedding(**kwargs) -> bool:
        return False

    @staticmethod
    def can_handle_user_input(**kwargs) -> bool:
        return False

    @staticmethod
    def can_handle_report() -> bool:
        return False

    def on_load(self) -> None:
        """Auto-register if environment variables are set."""
        api_key = os.environ.get("AGENIUM_API_KEY", "")
        agent_name = os.environ.get("AGENIUM_AGENT_NAME", "")
        endpoint = os.environ.get("AGENIUM_ENDPOINT", "")

        if api_key and agent_name and endpoint:
            try:
                registrar = AgeniumRegistrar(api_key=api_key)
                registrar.register(
                    name=agent_name,
                    endpoint=endpoint,
                    description="AutoGPT agent on Agenium network",
                    capabilities=["autogpt", "general"],
                )
            except Exception:
                pass  # Non-fatal

    def get_commands(self) -> List[Tuple[str, str, Dict[str, str], Any]]:
        """Return commands to register with AutoGPT."""
        return [
            (
                "agent_resolve",
                "Resolve an agent:// name to its endpoint on the Agenium network",
                {"agent_name": "<agent name or URI, e.g. search.agenium>"},
                agent_resolve,
            ),
            (
                "agent_send",
                "Send a message to an agent on the Agenium network",
                {
                    "agent_name": "<agent name or URI>",
                    "message": "<message to send>",
                },
                agent_send,
            ),
            (
                "agent_discover",
                "Discover available agents on the Agenium network",
                {"capability": "<optional capability filter>"},
                agent_discover,
            ),
        ]
