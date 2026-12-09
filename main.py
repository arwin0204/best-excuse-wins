import os

ENTRY = "I missed the deadline because my smart fridge held the kitchen hostage until I apologized for leaving its door open in 2019."

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(ENTRY + "\n")
