# One sentence idea: make daily check-ins visible as a 7-day streak level on each badge.
import os

sentence = "Give every AgentQuest badge a visible 7-day streak level that evolves with each daily check-in, and let holders mint a dated Streak Keeper badge only after seven straight check-ins, so skipping a day visibly costs progress."

os.makedirs("/output", exist_ok=True)

with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(sentence)
