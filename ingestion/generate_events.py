
import json
import random
import sqlite3
from datetime import datetime, timedelta
from pathlib import Path

# Project folders
BASE_DIR = Path(__file__).resolve().parent.parent
DB_PATH = BASE_DIR / "data" / "database" / "students.db"
EVENTS_DIR = BASE_DIR / "data" / "events"

EVENTS_DIR.mkdir(parents=True, exist_ok=True)

# Make generated data reproducible
random.seed(42)

# Read record IDs from SQLite
with sqlite3.connect(DB_PATH) as conn:
    records = conn.execute(
        "SELECT record_id FROM mathematics"
    ).fetchall()

record_ids = [row[0] for row in records]

if not record_ids:
    raise ValueError("No records found in the database.")

# Simulated learning platform activities
event_types = [
    "login",
    "view_lesson",
    "submit_assignment",
    "watch_video",
    "logout"
]

events = []

# Generate 1000 simulated events
for i in range(1000):
    event_time = datetime(2026, 1, 1) + timedelta(
        days=random.randint(0, 89),
        hours=random.randint(0, 23),
        minutes=random.randint(0, 59)
    )

    event = {
        "event_id": f"EVT_{i+1}",
        "record_id": random.choice(record_ids),
        "event_type": random.choice(event_types),
        "timestamp": event_time.isoformat(),
        "duration_minutes": random.randint(1, 60),
        "data_origin": "simulated"
    }

    events.append(event)

# Save events as JSON
output_path = EVENTS_DIR / "student_events.json"

with open(output_path, "w", encoding="utf-8") as file:
    json.dump(events, file, indent=4)

print("JSON events generated successfully!")
print("Total events:", len(events))
print("Saved to:", output_path)
