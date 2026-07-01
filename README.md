# Weather x Claude

A minimal example of a Claude tool-use (function-calling) agent, exposed both as a CLI script and a FastAPI server. The agent can check the weather, tell the time, and do math by calling tools in a loop until Claude produces a final answer.

## Features

- **Tool-call loop** — repeatedly sends messages to Claude and executes any requested tools until `stop_reason == "end_turn"`.
- **Parallel tool calls** — the model is instructed to call multiple independent tools in the same turn when possible.
- Built-in tools:
  - `get_current_time` — returns the current local date/time.
  - `calculate` — safely evaluates a math expression using an AST-based evaluator (no `eval`).
  - `get_weather` — fetches current weather for a city from [wttr.in](https://wttr.in).

## Requirements

- Python >= 3.13
- [uv](https://docs.astral.sh/uv/) (recommended) or pip
- An Anthropic API key

## Setup

```bash
git clone https://github.com/Ethan-OwO/Weather-x-claude.git
cd Weather-x-claude
uv sync
```

Create a `.env` file in the project root with your API key:

```
ANTHROPIC_API_KEY=your-api-key-here
```

## Usage

### CLI

Run a single hard-coded prompt through the tool-call loop:

```bash
uv run main.py
```

### API server

```bash
uv run uvicorn app.server:app --reload
```

Then send a chat request:

```bash
curl -X POST http://127.0.0.1:8000/chat \
  -H "Content-Type: application/json" \
  -d '{"message": "台北現在天氣如何？"}'
```

Endpoints:
- `GET /health` — health check.
- `POST /chat` — send `{"message": "..."}`, receive `{"reply": "..."}`.

## Project structure

```
app/
  server.py                 # FastAPI app and /chat, /health routes
  services/
    tool_agent.py           # Tool definitions, execution, and the tool-call loop
main.py                     # CLI entry point
TEST_LOG.md                 # Manual test log of example prompts and tool calls
```

## License

MIT — see [LICENSE](LICENSE).
