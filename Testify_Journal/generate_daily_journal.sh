#!/bin/bash

# Setup Paths
export PATH=$PATH:/usr/local/bin:/opt/homebrew/bin:/Users/tesitfylabs/.npm-global/bin
TMP_DIR="/Users/tesitfylabs/.gemini/tmp/testify-journal/chats"
JOURNAL_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"

# Calculate today's date (since it runs at 23:55, today is the target day)
TODAY=$(date +"%Y-%m-%d")
OUTPUT_FILE="$JOURNAL_DIR/journal_$TODAY.txt"

# Find chat logs modified in the last 24 hours (covers today's work)
FILES=$(find "$TMP_DIR" -type f -name "*.json" -mmin -1440)

if [ -z "$FILES" ]; then
  echo "No development sessions recorded for $TODAY." > "$OUTPUT_FILE"
  exit 0
fi

# Build prompt
PROMPT="Analyze the following session logs from today ($TODAY). Create a detailed journal entry that contains all the major developments made today, including issues, solutions, goals, progress, key takeaways, and any other information that would be valuable to a human developer. Format it nicely."

# We pass the files via @ to gemini, appending them to the prompt
for f in $FILES; do
  PROMPT="$PROMPT @$f"
done

# Run gemini and output to the file
gemini "$PROMPT" > "$OUTPUT_FILE"
