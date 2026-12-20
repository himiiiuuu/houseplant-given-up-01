import os

LINE = "My soil got so dry your water runs straight through to the floor. You walk away proud. I stopped trying to catch it."

assert 1 <= len(LINE) <= 160
os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE)
