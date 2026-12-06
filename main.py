import os

LINE = "Six people said \"no, you take it\" until the lid closed. I'm not leftovers. I'm a standoff that politeness won."

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
    f.write(LINE)
