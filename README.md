# Mail Brief AI

A simple Python agent that reads Gmail messages, filters them by sender and keywords, summarizes the selected emails using a local Ollama AI instance, and sends a brief digest back to your Gmail account.

## Features

- Fetches emails from your Gmail inbox
- Filters by `watched_senders`, `keywords`, and `skip_subjects`
- Summarizes each email using Ollama (`llama3.2`)
- Builds a plain-text digest with summaries and action items
- Sends the digest to your configured Gmail address

## Prerequisites

- Python 3.10+ installed
- A Gmail API OAuth client credentials file (`credentials.json`)
- A local Ollama server running at `http://localhost:11434`

## Setup

1. Create and activate a virtual environment:

   ```bash
   python3 -m venv .venv
   source .venv/bin/activate
