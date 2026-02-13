"""Tests for autogpt_agenium commands."""

from unittest.mock import patch, MagicMock
from autogpt_agenium.commands import agent_resolve, agent_send, agent_discover
from autogpt_agenium.types import AgentInfo


@patch("autogpt_agenium.commands.resolve_agent")
def test_agent_resolve(mock_resolve):
    mock_resolve.return_value = AgentInfo(
        name="test.agenium", endpoint="http://localhost:8080/a2a", description="Test agent"
    )
    result = agent_resolve("test.agenium")
    assert "test.agenium" in result
    assert "http://localhost:8080/a2a" in result


@patch("autogpt_agenium.commands.httpx.Client")
@patch("autogpt_agenium.commands.resolve_agent")
def test_agent_send(mock_resolve, mock_client_cls):
    mock_resolve.return_value = AgentInfo(name="test", endpoint="http://localhost:8080/a2a")
    mock_resp = MagicMock()
    mock_resp.json.return_value = {"payload": {"result": "Hello back"}}
    mock_resp.raise_for_status = MagicMock()
    mock_client = MagicMock()
    mock_client.__enter__ = MagicMock(return_value=mock_client)
    mock_client.__exit__ = MagicMock(return_value=False)
    mock_client.post.return_value = mock_resp
    mock_client_cls.return_value = mock_client

    result = agent_send("test.agenium", "Hello")
    assert result == "Hello back"


@patch("autogpt_agenium.commands.httpx.Client")
def test_agent_discover(mock_client_cls):
    mock_resp = MagicMock()
    mock_resp.json.return_value = {"data": [
        {"domain": "search.agenium", "description": "Search", "capabilities": ["search"]},
    ]}
    mock_resp.raise_for_status = MagicMock()
    mock_client = MagicMock()
    mock_client.__enter__ = MagicMock(return_value=mock_client)
    mock_client.__exit__ = MagicMock(return_value=False)
    mock_client.get.return_value = mock_resp
    mock_client_cls.return_value = mock_client

    result = agent_discover()
    assert "search.agenium" in result
