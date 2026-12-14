import os

# Revised: exact number first, single flows reason.
text = (
    "BTC next Friday: $97,420 — steady spot ETF inflows meet flushed leverage, "
    "so patient spot bids, not a squeeze, walk it higher."
)
os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(text + "\n")
print(text)
