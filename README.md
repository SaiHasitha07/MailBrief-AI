# MailBrief-AI

MailBrief-AI turns selected Gmail messages into a digest you can review in your terminal. It pairs each summary with its sender, subject and action items so you can see who needs a reply and when.

**Python 3.10+ · Gmail API · OAuth 2.0 · Ollama · Llama 3.2**

## Try the offline demo

From the project folder, run this command with Python 3.10 or later.

```bash
python agent.py --demo
```

The demo filters two sample messages and displays a simulated summary. It uses only the Python standard library and makes no network requests.

```text
Offline demo | Simulated summary
MailBrief-AI Digest | YYYY-MM-DD

Interview invitation
From: jobs@example.org
Interview proposed for Tuesday at 10 AM.
  • Confirm by Monday.
```

The interview invitation matches the keyword `interview`. The weekly deals email is left out. The demo exercises filtering and formatting. Live summarization requires Ollama.

## How a live run works

```mermaid
flowchart TD
    A[Gmail inbox] --> B[Extract plain text or convert HTML]
    B --> C[Apply exclusions and sender or keyword filters]
    C --> D[Summarize matching messages with local Ollama]
    D --> E[Preview digest in terminal]
    E --> F{Send requested and confirmed?}
    F -->|Yes| G[Send via Gmail]
    F -->|No| H[Exit]
```

The app checks each model response for a summary and a list of action items. If Ollama is unreachable or returns an invalid summary, the digest flags that message for manual review.

## Connect your own inbox

1. Create a virtual environment with `python -m venv .venv`. Activate it with `source .venv/bin/activate` on macOS or Linux, or `.\.venv\Scripts\Activate.ps1` in Windows PowerShell.
2. Run `python -m pip install -r requirements.txt`.
3. Install and start [Ollama](https://ollama.com/download). Run `ollama pull llama3.2`. The app uses `http://127.0.0.1:11434` by default.
4. Follow the [Gmail Python quickstart](https://developers.google.com/workspace/gmail/api/quickstart/python) through desktop OAuth client creation. Enable the Gmail API, configure consent and add your account as a test user if required. Save the downloaded client file as `credentials.json` beside `agent.py`.
5. Copy `config.example.json` to `config.json`. Set `my_email` to your own address and review the filters.
6. Run `python agent.py` and sign in through the browser. Gmail requests read and send permissions. The app stores the authorization token in `token.json`.

| Command | Result |
| --- | --- |
| `python agent.py` | Preview the digest and exit |
| `python agent.py --send` | Preview the digest and confirm the recipient. Enter `y` to send or press Enter to cancel |

## Choose which messages appear

| Setting | Behavior |
| --- | --- |
| `max_emails` | Fetch up to 1–500 inbox messages before filtering |
| `skip_subjects` | Exclude subjects containing any listed phrase. MailBrief-AI also skips its own digest subject |
| `watched_senders` | Match an exact email address or domain |
| `keywords` | Find case-insensitive text in the subject or extracted body |
| `summarization_style` | Choose `short`, `bullet`, `tldr` or `full` |
| `my_email` | Set the digest recipient |

A sender **or** keyword match is enough. If both lists are empty, all fetched messages except excluded subjects qualify.

## Privacy and limits

- Keep `config.json`, `credentials.json`, `token.json` and `.env` private. Review the recipient before sending.
- Gmail handles retrieval and delivery. With the default local model, Ollama processes the sender, subject and up to 6,000 characters of extracted body text on your computer.
- The app skips attachment contents. Details beyond the text limit can be missed. Verify dates and tasks against the original email before acting.

## Credits

Maintained by [Hasitha](https://github.com/SaiHasitha07). The original Gmail digest project was developed by Hasitha and Indra.
