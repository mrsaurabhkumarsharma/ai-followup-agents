"""Rule-based follow-up agent demo.

Reads leads from a CSV, decides who needs a follow-up today, picks a message
template per channel, and "sends" it through a stub. Real channels (email,
WhatsApp, CRM) plug in by replacing `send`.
"""
import csv
from datetime import date, datetime
from pathlib import Path

WAIT_DAYS = {"new": 1, "quoted": 3}
MAX_FOLLOWUPS = 3
TEMPLATES = {
    "new": "Hi {name}, thanks for your interest. Can we schedule a quick call?",
    "quoted": "Hi {name}, just checking if you had a chance to review our quote.",
}

def load_leads(path):
    with open(path, newline="") as f:
        return list(csv.DictReader(f))

def due(lead, today):
    if lead["status"] not in WAIT_DAYS or int(lead["followups_sent"]) >= MAX_FOLLOWUPS:
        return False
    last = datetime.strptime(lead["last_contact"], "%Y-%m-%d").date()
    return (today - last).days >= WAIT_DAYS[lead["status"]]

def send(channel, lead, text):
    # Stub: nothing is actually sent in this demo.
    print(f"[{channel}] to {lead['name']}: {text}")

def run(path, today=None):
    today = today or date.today()
    sent = []
    for lead in load_leads(path):
        if due(lead, today):
            send(lead["channel"], lead, TEMPLATES[lead["status"]].format(name=lead["name"]))
            sent.append(lead["name"])
    return sent

if __name__ == "__main__":
    run(Path(__file__).parent / "data" / "leads.csv", date(2026, 1, 10))
