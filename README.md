# AI Agent Engineering

A collection of Python experiments exploring the journey from a simple local
AI assistant to tool-using agents and multi-agent workflows. The examples use
Ollama, the OpenAI Python client, MCP, LangGraph and CrewAI.

These are learning projects, not production-ready applications.

## Projects

| Folder | What it explores |
| --- | --- |
| [ollama_basics](ollama_basics/) | A first model request and a basic interactive assistant. |
| [chat_history_experiment](chat_history_experiment/) | An early experiment with conversation history. |
| [conversational_assistant](conversational_assistant/) | A chat assistant that keeps conversation history. |
| [mcp_agent_loop](mcp_agent_loop/) | An agent loop that plans actions and calls MCP tools. |
| [multi_agent_workflow](multi_agent_workflow/) | A manager coordinating research, coding and review agents. |
| [managed_multi_agent](managed_multi_agent/) | A managed workflow with validation, logging, revision feedback and a permissions demonstration. |
| [langgrpah_mcp_agent](langgrpah_mcp_agent/) | A LangGraph agent with MCP tools and human approval. |
| [crewai_mcp_workflow](crewai_mcp_workflow/) | A CrewAI research, coding and review workflow. Despite the folder name, this example does not currently configure MCP tools. |

## Prerequisites

- Python 3.12.
- [Ollama](https://ollama.com/) installed and running locally.
- A local model. The CrewAI example is configured for `qwen3:1.7b`:

  ```bash
  ollama pull qwen3:1.7b
  ```

The examples do not yet have a dependency lock file. Use a separate virtual
environment for each project to reduce dependency conflicts, especially between
CrewAI and the MCP examples.

## Quick start: basic assistant

From the repository root:

```bash
cd ollama_basics
python3.12 -m venv .venv
source .venv/bin/activate
python -m pip install openai python-dotenv
```

Create a file named `.env` inside `ollama_basics`:

```dotenv
BASE_URL=http://localhost:11434/v1
API_KEY=ollama
MODEL=qwen3:1.7b
```

`API_KEY=ollama` is a placeholder for a local Ollama server, not a real API
key. Never commit real credentials. Make sure Ollama is running, then try:

```bash
python hello_ai.py
python assistant.py
```

Type `quit` to exit the interactive assistant. Run `deactivate` when finished.

## Other examples

Create and activate a separate `.venv` inside the project folder before
installing its dependencies. The assistants and agent examples using the
OpenAI client read `BASE_URL`, `API_KEY` and `MODEL` from a `.env` file.
Use the local Ollama settings above, or configure another compatible endpoint.

| Project | Install in its environment | Run from its folder |
| --- | --- | --- |
| `conversational_assistant` | `python -m pip install openai python-dotenv` | `python assistant.py` |
| `mcp_agent_loop` | `python -m pip install openai python-dotenv fastmcp` | `cd agent` then `python runner.py` |
| `multi_agent_workflow` | `python -m pip install openai python-dotenv` | `python main.py` |
| `langgrpah_mcp_agent` | `python -m pip install openai python-dotenv fastmcp langgraph` | `python main.py` |
| `crewai_mcp_workflow` | `python -m pip install "crewai[litellm]"` | `python main.py` |

The MCP commands depend on the indicated working directories to locate their
local server scripts. The CrewAI example uses the model configured in its
`llm.py` rather than the `.env` model setting.

If installing CrewAI spends a long time building dependencies from source, you
can try `python -m pip install --only-binary=:all: "crewai[litellm]"`.
This may select different dependency versions or fail if compatible wheels are
unavailable. Run `python -m pip check` to check for dependency conflicts.

## Known limitations

- `chat_history_experiment` is an unfinished experiment; its history update
  currently raises an error after the first response.
- After the folders were renamed, `managed_multi_agent` still imports `Day15`
  and the MCP state examples still import `Day09`. Those imports need updating
  before the affected code can run as intended.
- Local model output can vary, and generated code should be reviewed before
  running it.

## Keeping credentials private

The repository's `.gitignore` excludes `.env` files, virtual environments and
Python caches. Check `git status` and review staged changes before committing;
ignore rules do not remove secrets that have already been committed.
