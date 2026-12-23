# Daily journal utilities

The `Testify_Journal/` directory contains local-development helpers that summarize Gemini chat logs and optionally email the resulting journal.

These utilities are not run by the Playwright workflows and are not required to test or contribute to the Playwright suite.

## Generate a journal

`generate_daily_journal.sh`:

- Uses the current local date.
- Searches `~/.gemini/tmp/testify-journal/chats` for JSON chat files modified in the last 24 hours.
- Sends those files to the `gemini` CLI with a summarization prompt.
- Writes `Testify_Journal/journal_YYYY-MM-DD.txt`.

Run it manually:

```bash
./Testify_Journal/generate_daily_journal.sh
```

Requirements:

- macOS or another Bash environment
- `gemini` available in `PATH`
- Session logs under `~/.gemini/tmp/testify-journal/chats`

The script currently contains machine-specific PATH and chat-directory assumptions. Review those values before using it on another workstation.

## Email a journal

There are two delivery implementations:

### Python and SMTP

Copy the template and set local credentials:

```bash
cp Testify_Journal/.env.example Testify_Journal/.env
python3 Testify_Journal/send_daily_journal.py
```

For Gmail, use an app password rather than the account password. `.env` is ignored by Git.

### macOS mail command

`send_daily_journal.sh` uses the local `mail` command and a hard-coded recipient:

```bash
./Testify_Journal/send_daily_journal.sh
```

Review the recipient and mail configuration before running it.

## Generated files

Journal text files are project records. `email.log` and journal entries may contain sensitive development details; review repository policy before adding or sharing them. `.env` credentials must never be committed.
