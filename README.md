# AI Chat (Python, Clean Architecture)

Ek terminal chat app jo local model (Ollama), ChatGPT, Claude aur Gemini se baat karta hai.

## Structure
    app/domain          Message aur ChatModel interface (koi bahari library nahi)
    app/application     ChatService: history aur chat ka logic
    app/infrastructure  Har provider ki API call
    app/presentation    Terminal UI
    main.py             Sab ko jodta hai

Dependency andar ki taraf jaati hai: application sirf domain ko jaanta hai.

## Setup (Python 3.10+)
    python3 -m venv .venv
    source .venv/bin/activate        # Windows: .venv\Scripts\activate
    pip install -r requirements.txt
    cp .env.example .env             # Windows: copy .env.example .env

Local model: `ollama list` chalao aur apne model ka naam `OLLAMA_MODEL` mein likho.
Online models: jo use karna ho uski API key `.env` mein daalo.
API ka bill ChatGPT/Claude/Gemini app ke subscription se alag hota hai.

## Run
    python main.py

    /use local | chatgpt | claude | gemini
    /clear    history saaf karo
    /exit     band karo

## Test
    python -m unittest

## Naya provider add karna
`providers.py` mein `reply()` wali nayi class banao aur `PROVIDERS` mein jod do.
