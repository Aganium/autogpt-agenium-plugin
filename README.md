# autogpt-agenium-plugin

AutoGPT plugin for the **Agenium agent:// protocol** — discover, resolve, and communicate with agents.

## Install

```bash
pip install autogpt-agenium-plugin
```

Or clone into AutoGPT's `plugins/` directory.

## Commands

| Command | Description |
|---------|-------------|
| `agent_resolve` | Look up an agent's endpoint by name |
| `agent_send` | Send a message to any agent:// endpoint |
| `agent_discover` | List available agents (with optional capability filter) |

## Configuration

Set environment variables:

```bash
AGENIUM_API_KEY=dom_your64hexkey    # Optional: register this instance
AGENIUM_AGENT_NAME=my-autogpt       # Optional: agent name
AGENIUM_ENDPOINT=https://my.url/a2a # Optional: public endpoint
```

## Self-Registration

The plugin auto-registers your AutoGPT instance on the Agenium network on load (if env vars are set).

```python
from autogpt_agenium import AgeniumRegistrar

registrar = AgeniumRegistrar(api_key="dom_abc123...")
registrar.register("my-autogpt", "https://my-instance.com/a2a")
```

## License

MIT


## Bug Reporting

This project includes optional bug reporting to the Agenium monitoring server.

### Configuration

Set the following environment variables to enable bug reporting:

```
BUG_REPORT_URL=http://130.185.123.153:3100
BUG_REPORT_TOKEN=your_token_here
```

Bug reporting is **disabled by default** — it only activates when `BUG_REPORT_TOKEN` is set. Reports are sent asynchronously (fire and forget) and never block the main application.

