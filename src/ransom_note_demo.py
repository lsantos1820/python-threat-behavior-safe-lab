from pathlib import Path
from logger import write_log

NOTE_FILE = Path("samples") / "SIMULATED_NOTE.txt"


def create_demo_note():
    content = """
=== SECURITY INCIDENT SIMULATION ===

This is a safe simulation.

In real attacks, users may receive intimidating messages.
This is only for educational purposes.

Recommended actions:
- isolate system
- notify security team
- analyze logs
"""

    NOTE_FILE.parent.mkdir(exist_ok=True)

    with open(NOTE_FILE, "w", encoding="utf-8") as f:
        f.write(content.strip())

    write_log("Simulation note created")
    print("Incident note created.")