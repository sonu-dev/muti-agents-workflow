# Multi-Agent Workflow

A Python demonstration of a sequential AI agent workflow built with
[LangGraph](https://langchain-ai.github.io/langgraph/) and local
[Ollama](https://ollama.com/) models. The application accepts a project
request, creates implementation requirements, produces code, and then performs
a bug-focused review.

All agent calls run locally through Ollama. The project does not require an
API key or a cloud-hosted LLM service.

## Agent Workflow

The workflow is a linear LangGraph pipeline:

```text
User project request
        |
        v
  Researcher Agent
  (qwen2.5:7b)
  - Converts the request into requirements
  - Writes requirements to researcher-output.md
        |
        v
    Coding Agent
    (qwen2.5:7b)
  - Generates code from the requirements
  - Writes generated code to coder-output.md
        |
        v
    Review Agent
    (llama3:latest)
  - Reviews the generated code for bugs
  - Writes findings to reviewer-output.md
        |
        v
       END
```

The shared `AgentState` carries the following values through the graph:

| State field | Description |
| --- | --- |
| `query` | Original project request entered by the user |
| `research` | Requirements produced by the researcher |
| `code` | Code or implementation response produced by the coder |
| `review` | Bug and quality findings produced by the reviewer |

## Project Structure

```text
.
|-- app.py                  # CLI entry point and LangGraph pipeline
|-- agents/
|   |-- agent_state.py      # Typed shared state for the workflow
|   |-- llm.py              # Ollama model definitions
|   |-- researcher_agent.py # Requirement-generation agent
|   |-- coding_agent.py     # Code-generation agent
|   |-- review_agent.py     # Code-review agent
|   `-- test_llm.py         # Small Ollama connection test script
|-- output/
|   |-- researcher-output.md # Researcher run history
|   |-- coder-output.md      # Coder run history
|   `-- reviewer-output.md   # Reviewer run history
`-- venv/                   # Optional local Python virtual environment
```

The agent output files use append-only run history. Each completed run is
separated with a heading and horizontal rule.

## Requirements

- Python 3.10 or newer
- [Ollama](https://ollama.com/) running on the local machine
- The `qwen2.5:7b` and `llama3:latest` Ollama models
- Python packages:
  - `langgraph`
  - `langchain-ollama`

The project currently does not include a dependency lock file or
`requirements.txt`.

## Installation

From the project root:

```powershell
python -m venv venv
.\venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
python -m pip install langgraph langchain-ollama
```

Install Ollama separately, start the Ollama service, and download the models:

```powershell
ollama pull qwen2.5:7b
ollama pull llama3:latest
```

Verify that Ollama is running before starting the application.

## Running the Workflow

Run the CLI from the project root:

```powershell
python app.py
```

Enter a project request when prompted, for example:

```text
Create a REST API for managing tasks with title, status, and due date.
```

The process will:

1. Send the request to the researcher agent.
2. Pass the generated requirements to the coding agent.
3. Pass the generated code to the review agent.
4. Print the complete final graph state to the terminal.

Example output includes `query`, `research`, `code`, and `review`.

## Generated Outputs

Each agent appends its response to the corresponding Markdown file:

- `output/researcher-output.md`
- `output/coder-output.md`
- `output/reviewer-output.md`

These files provide a readable audit trail of prompts and model responses.
They are useful for comparing runs, but they may grow over time because
new runs are appended rather than replacing previous content.

## Model Configuration

Model definitions are located in `agents/llm.py`. To change a model, update
the `model` value passed to `ChatOllama` for the appropriate agent.

For example, the researcher and coder currently use `qwen2.5:7b`, while the
reviewer uses `llama3:latest`. The same model may be used for all agents, or
different Ollama models may be assigned based on available hardware and
desired output quality.

## Limitations

- The workflow is sequential and does not loop between reviewer and coder.
- Generated code is not automatically written as source files.
- Ollama performance depends on the local machine and installed models.
- Output quality depends on the selected models and prompt design.
- Each agent stores only its own response plus the shared workflow state.
- There is currently no retry, timeout, streaming, or human-review step.

## Troubleshooting

### Ollama connection error

Confirm that Ollama is running and that the configured models are installed:

```powershell
ollama list
```

### Empty project request

The application raises `ValueError` when the user submits an empty request.
Enter a meaningful project description at the prompt.

### Model not found

Pull the model referenced in `agents/llm.py`:

```powershell
ollama pull qwen2.5:7b
ollama pull llama3:latest
```
