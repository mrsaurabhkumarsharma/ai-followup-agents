# AI Follow-up Agents

Agents that run follow-ups and routine workflows on a schedule across Email, WhatsApp, Google Sheets and a CRM, so no lead is forgotten.

> **Demo project.** `data/leads.csv` is made-up sample data and messages are only printed, never sent. This is a small rule-based demo of the idea, not production code. An LLM can be added to personalise the message text.

## Rules (in `agent.py`)
- Only `new` and `quoted` leads are followed up; `won` leads are skipped.
- Wait 1 day (new) or 3 days (quoted) after the last contact.
- Stop after 3 follow-ups.

## Run

```
python agent.py
python -m unittest discover -s tests
```

Run it from cron or a scheduler for daily operation, and replace `send` with real channel integrations.
