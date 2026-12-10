import os

# Call for Friday Dec 11, 2026: SOL breaks below $60 as the twice-failed
# $62 reclaim unwinds overleveraged longs; forced perp selling into thin
# bids carries it to $58.90. One sentence, 113 chars, inside the 160 cap.
SENTENCE = "SOL hits $58.90 Friday, Dec 11, as overleveraged longs get liquidated, forcing perp desks to sell into thin bids."

out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "output")
os.makedirs(out_dir, exist_ok=True)
with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
    f.write(SENTENCE)
