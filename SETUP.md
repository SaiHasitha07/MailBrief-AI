# Set up MailBrief-AI

**Just exploring?** Complete step 1 to see a sample digest. Steps 2–6 connect your own Gmail inbox and run a local model.

## 1. Run the offline demo

Install [Python 3.10 or later](https://www.python.org/downloads/). On GitHub, choose **Code → Download ZIP** and extract the archive. Open the folder containing `agent.py` in VS Code and choose **Terminal → New Terminal**.

**Windows PowerShell**

```powershell
py --version
py agent.py --demo
```

**macOS or Linux**

```bash
python3 --version
python3 agent.py --demo
```

Look for **Interview invitation** and **Confirm by Monday.** The demo uses sample messages and a simulated summary. It runs without Gmail, Ollama or extra Python packages.

## 2. Install the live app dependencies

Run the commands for your system from the same folder.

**Windows PowerShell**

```powershell
py -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

If PowerShell blocks activation, use `.\.venv\Scripts\python.exe` in place of `python` for the installation and all subsequent Python commands.

**macOS or Linux**

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
```

When you reopen your terminal, repeat the activation command for your system.

## 3. Start the local model

Install [Ollama](https://ollama.com/download) and open the app. If the service is not already running, run `ollama serve` in a separate terminal and leave it open.

In the project terminal, download and check the default model.

```bash
ollama pull llama3.2
ollama list
```

Check that the list includes `llama3.2`. MailBrief-AI sends matching messages to the Ollama API at `http://127.0.0.1:11434`.

## 4. Configure the digest locally

Copy `config.example.json` to `config.json` beside `agent.py`. If you already have a private configuration, keep it. Edit only your local copy.

For a small first run, replace the example address below with your own Gmail address.

```json
{
  "my_email": "your.email@gmail.com",
  "watched_senders": [],
  "skip_subjects": ["MailBrief-AI Digest", "Your Gmail AI Digest"],
  "keywords": ["interview", "deadline"],
  "summarization_style": "short",
  "max_emails": 5
}
```

This checks up to five inbox messages before filtering. A watched sender or keyword match qualifies a message. Emptying both lists includes all messages except excluded subjects. See the [README](README.md#choose-which-messages-appear) for the remaining options.

## 5. Connect Gmail

1. Create or select a project in [Google Cloud Console](https://console.cloud.google.com/).
2. Under **APIs & Services → Library**, find **Gmail API** and enable it.
3. Open **Google Auth Platform** and configure the app name and contact details. For personal Gmail, choose **External**. If the app is in testing, add your Gmail account under **Audience → Test users**.
4. Under **Clients**, create an OAuth client with the **Desktop app** type. Download the JSON file and save it beside `agent.py` as `credentials.json`.
5. Run the preview command below. In the browser, select the inbox you want to read and review the requested permissions. The app requests Gmail read and send access even in preview mode.

```bash
python agent.py
```

After authorization, the app stores `token.json` locally. The signed-in account determines the inbox. The `my_email` setting determines the digest recipient.

**Keep private files off GitHub.** Never upload `credentials.json`, `token.json`, `config.json` or `.env`. When editing on GitHub, publish only the example configuration. See [Google’s Gmail quickstart](https://developers.google.com/workspace/gmail/api/quickstart/python) for OAuth setup details.

## 6. Send a digest if you choose

The preview command above sends nothing. To generate a fresh digest and review it before delivery, run

```bash
python agent.py --send
```

Check the recipient and verify deadlines against the original emails. Enter `y` to send or press Enter to cancel. If no messages match, the app exits without a prompt.

## Troubleshooting

| Symptom | What to check |
| --- | --- |
| Python cannot find agent.py | Open the terminal in the extracted folder containing the script. |
| Missing dotenv or Google module | Activate the virtual environment and repeat the dependency installation. |
| Missing credentials.json | Check the filename, including hidden extensions, and confirm the OAuth client type is Desktop app. |
| Google denies access | Confirm the Gmail API is enabled and the signed-in account is a test user for the same project. |
| No matching messages | Check the latest inbox subjects against the keywords or increase max_emails up to 500. |
| Summary unavailable | Confirm Ollama is running and the selected model appears in `ollama list`. Retry the preview. |
