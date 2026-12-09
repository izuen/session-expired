import os

# One-line expired-session notice, written to /output/entry.txt (max 199 chars).
LINE = "Your session expired, so the form you spent an hour perfecting has been returned to the void \u2014 log in again and retype your masterpiece from memory, hero."

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE)
