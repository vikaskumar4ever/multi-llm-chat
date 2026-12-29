# AI Chat

A lightweight terminal chat application for talking to local and hosted AI models. Switch between Ollama, OpenAI, Anthropic Claude, and Google Gemini while keeping the chat logic independent of provider-specific APIs.

## Features

- Supports local Ollama models and hosted OpenAI, Anthropic, and Google Gemini models.
- Keeps conversation history for the current session.
- Switches providers without changing the application logic.
- Uses a small, dependency-inward architecture that makes providers easy to extend.

## Architecture

```mermaid
flowchart LR
    Entry["main.py"] --> CLI["Presentation<br/>Terminal interface"]
    Entry --> Registry["Infrastructure<br/>Provider registry"]
    CLI --> Service["Application<br/>ChatService"]
    Service --> Domain["Domain<br/>Message + ChatModel"]
    Registry --> Ollama["Ollama adapter"]
    Registry --> OpenAI["OpenAI adapter"]
    Registry --> Claude["Claude adapter"]
    Registry --> Gemini["Gemini adapter"]
    Ollama -. implements .-> Domain
    OpenAI -. implements .-> Domain
    Claude -. implements .-> Domain
    Gemini -. implements .-> Domain
    Ollama --> Local["Ollama API"]
    OpenAI --> OpenAIAPI["OpenAI API"]
    Claude --> AnthropicAPI["Anthropic API"]
    Gemini --> GeminiAPI["Gemini API"]
```

The application depends on the domain's `ChatModel` interface, not on a specific provider. Provider adapters implement that interface and translate messages to each provider's API format.

## Requirements

- Python 3.10 or later
- Ollama running locally for the `local` provider
- An API key for each hosted provider you want to use

## Setup

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
cp .env.example .env
```

On Windows, activate the environment with `.venv\Scripts\activate` and copy the configuration with `copy .env.example .env`.

Edit `.env` and set the API key for each hosted provider you plan to use:

| Provider | API key | Model variable |
| --- | --- | --- |
| Ollama | Not required | `OLLAMA_MODEL` |
| OpenAI | `OPENAI_API_KEY` | `OPENAI_MODEL` |
| Anthropic Claude | `ANTHROPIC_API_KEY` | `CLAUDE_MODEL` |
| Google Gemini | `GEMINI_API_KEY` | `GEMINI_MODEL` |

Ollama defaults to `http://localhost:11434` and the `llama3.2` model. Set `OLLAMA_URL` or `OLLAMA_MODEL` in `.env` to change those defaults. Make sure the selected model is available in Ollama.

Keep `.env` private; it is excluded from Git. API usage may incur charges separate from consumer chat subscriptions.

## Run

```bash
python main.py
```

The application starts with the local provider. Enter a message at the prompt, or use one of these commands:

| Command | Action |
| --- | --- |
| `/use local` | Switch to Ollama |
| `/use chatgpt` | Switch to OpenAI |
| `/use claude` | Switch to Anthropic Claude |
| `/use gemini` | Switch to Google Gemini |
| `/clear` | Clear the conversation history |
| `/exit` | Exit the application |

## Example response

The image below illustrates a typical terminal exchange; the response text is an example.

![Illustrative terminal conversation showing a user prompt and an AI response](docs/images/sample-response.svg)

## Tests

Run the unit tests with:

```bash
python -m unittest
```

## Add a provider

1. Implement a class with a `reply(history)` method in `app/infrastructure/providers.py`.
2. Register the class in `PROVIDERS` using the name users will enter with `/use`.
3. Keep provider-specific API details in the adapter; the application should continue to depend only on the domain interface.
