# MailBrief AI

A Python email automation agent built by **Hasitha** that reads Gmail messages, filters them by sender and keywords, summarizes selected emails, and sends a clean digest back to your Gmail account.

---

## Features

- Fetches recent emails from your Gmail inbox
- Filters messages by `watched_senders`, `keywords`, and `skip_subjects`
- Summarizes each email with customizable styles (`bullet`, `short`, `tldr`, or `full`)
- Compiles a plain-text digest with summaries and extracted action items
- Sends the digest directly to your configured Gmail address

---

## Prerequisites

- Python 3.10+ installed
- A Gmail API OAuth client credentials file (`credentials.json`)
- A local Ollama server running the `llama3.2` model

---

## Setup

1. Create and activate a virtual environment:

   ```bash
   python3 -m venv .venv
   source .venv/bin/activate        # On Windows: .venv\Scripts\activate
   ```

2. Install the dependencies:

   ```bash
   pip install -r requirements.txt
   ```

3. Download Gmail OAuth credentials:

   - Open the [Google Cloud Console](https://google.com)
   - Create or select a project and enable the **Gmail API**
   - Create **OAuth client ID** credentials for a **Desktop app**
   - Download the JSON file and save it as `credentials.json` in this folder

4. Start Ollama locally with `llama3.2`:

   ```bash
   ollama run llama3.2
   ```

---

## Configuration

Edit `config.json` to customize your filters and digest preferences:

```json
{
  "my_email": "hasithasweetu@gmail.com",
  "watched_senders": [
    "boss@company.com",
    "alerts@github.com",
    "support@bank.com"
  ],
  "skip_subjects": [
    "Your MailBrief AI Digest",
    "Your Daily Gmail Digest"
  ],
  "keywords": [
    "urgent",
    "invoice",
    "meeting",
    "security",
    "deadline"
  ],
  "summarization_style": "short",
  "max_emails": 50,
  "digest_email": "hasithasweetu@gmail.com"
}
```

### Config Fields

- `my_email`: The Gmail address to send the digest to
- `watched_senders`: Email addresses or domains to include
- `skip_subjects`: Subjects to ignore when building the digest
- `keywords`: Keywords to match inside the subject or body
- `summarization_style`: One of `bullet`, `short`, `tldr`, or `full`
- `max_emails`: Maximum number of inbox messages to fetch
- `digest_email`: Recipient email for the digest

---

## Run

```bash
python agent.py
```

The first run opens a browser for Gmail OAuth consent and generates `token.json`.

---

## Project Files

- `agent.py` — main application script
- `config.json` — user configuration and filters
- `requirements.txt` — Python dependencies
- `SETUP.md` — setup instructions
- `README.md` — project documentation

---

## Author

**Hasitha**  
GitHub: `SaiHasitha07`  
Email: `hasithasweetu@gmail.com`
