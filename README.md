# Inbox Assistant

A command-line support assistant that triages customer messages with a local AI decision model. It picks a team, estimates whether the customer wants a refund, rates urgency and suggests what to do next.

The model runs on your machine through [Ollama](https://ollama.com), so messages aren't sent to a cloud AI service.

## How it works

Each message is sent to the model with three typed questions:

| Question | Type | Result |
| --- | --- | --- |
| Which team should handle this? | `choice` | `billing`, `tech`, `shipping` or `sales`, with a confidence |
| Does the customer want their money back? | `noul` (yes/no) | Probability of "yes" from 0 to 1 |
| How urgent is it? | `score` | 0 (not urgent) to 2 (urgent) |

The answers are then routed by these rules, checked in order. The first match wins.

1. Team confidence below 60%: send to a human worker
2. Urgency above 1.75: page the team's on-call
3. Refund probability above 50%: add to the refund queue
4. Otherwise: normal queue for the team

The actions are only printed. No ticket is sent or queued anywhere.

## Requirements

- Python 3.14 or later
- [uv](https://docs.astral.sh/uv/)
- [Ollama](https://ollama.com) 0.35.0 or later

## Setup

```bash
git clone https://github.com/YOUR_USERNAME/inbox_assistant.git
cd inbox_assistant
uv sync
ollama pull nemotron-3.5-decision:8b
```

The model download is several gigabytes.

## Usage

Make sure Ollama is running, then start the assistant:

```bash
uv run inbox_assistant.py
```

Type a customer message at the `>` prompt, for example:

```text
> Why was I charged 49€ when my plan is 29€?
```

Press `Ctrl+C` to quit. Each message is judged on its own, with no memory of earlier ones.

## Examples

Three small scripts show one question type each:

| Script | Shows |
| --- | --- |
| `uv run 01_noul.py` | Yes/no: is this a refund request? |
| `uv run 02_choice.py` | Choice: which team should handle it? |
| `uv run 03_score.py` | Score: how urgent is it? |

## Project structure

```text
decision.py          Client for the Ollama decision endpoint
inbox_assistant.py   Interactive assistant and routing rules
01_noul.py           Yes/no example
02_choice.py         Choice example
03_score.py          Score example
```