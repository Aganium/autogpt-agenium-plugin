"""Type definitions for AutoGPT Agenium plugin."""

from __future__ import annotations

from typing import Any, List, Optional
from pydantic import BaseModel, Field


class AgentInfo(BaseModel):
    """Resolved agent information."""
    name: str
    endpoint: str
    description: Optional[str] = None
    capabilities: List[str] = Field(default_factory=list)


class AgentMessage(BaseModel):
    """A message to/from an agent."""
    version: str = "1.0"
    message_id: str
    type: str = "REQUEST"
    session_id: str = ""
    timestamp: int = 0
    method: str = "message"
    params: dict = Field(default_factory=dict)


class AgentResponse(BaseModel):
    """Response from an agent."""
    success: bool = True
    result: Any = None
    error: Optional[str] = None
