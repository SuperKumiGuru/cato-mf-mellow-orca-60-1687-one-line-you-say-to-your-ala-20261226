
"""One Line You Say to Your Alarm Clock."""
# Entry written to /output/entry.txt: a line spoken to an alarm clock by someone who does not want to get up.
import os

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write("I'll get up when tomorrow-you texts me the details.\n")
